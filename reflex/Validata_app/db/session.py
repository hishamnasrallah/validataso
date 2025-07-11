import logging
import os
import time
from typing import Generator

from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import declarative_base, sessionmaker

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logging.getLogger("sqlalchemy.engine").setLevel(logging.INFO)

# Database configuration from environment variables
POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")
POSTGRES_DB = os.getenv("POSTGRES_DB", "Validata")
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "db")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")

# Try container host first, then localhost for local development
if POSTGRES_HOST == "db":
    try:
        # Test if we can resolve the container hostname
        import socket

        socket.gethostbyname("db")
        database_host = "db"
    except (socket.gaierror, Exception):
        # Fall back to localhost for local development
        database_host = "localhost"
        logger.info("Container hostname 'db' not available, using localhost")
else:
    database_host = POSTGRES_HOST

# Use the resolved database_host in the default URL
POSTGRES_DB_URL = os.getenv(
    "POSTGRES_DB_URL",
    f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{database_host}:{POSTGRES_PORT}/{POSTGRES_DB}",
)

# Use in-memory SQLite for testing
if os.getenv("TESTING", "false").lower() == "true":
    DATABASE_URL = "sqlite:///:memory:"
    logger.info("Using in-memory SQLite database for testing")
else:
    DATABASE_URL = POSTGRES_DB_URL
    logger.info(f"Using database URL: {DATABASE_URL}")

# Create engine with timeout protection
engine = create_engine(
    DATABASE_URL,
    connect_args=(
        {"connect_timeout": 10, "application_name": "Validata_app"}
        if "postgresql" in DATABASE_URL
        else {"check_same_thread": False}
    ),
)

# Create session maker
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create declarative base
Base = declarative_base()

# Global flag to prevent multiple initialization attempts
_db_initialized = False
_db_init_lock = False


def get_db() -> Generator:
    """Database session dependency with error handling and retry logic."""
    db = None
    try:
        db = SessionLocal()
        yield db
    except SQLAlchemyError as e:
        msg = f"Database error: {e | str}"
        logger.exception(msg)
        if db:
            db.rollback()
        raise
    finally:
        if db:
            db.close()


def init_db() -> None:
    """Initialize database with timeout protection and prevent multiple initializations."""
    global _db_initialized, _db_init_lock

    # If already initialized, return immediately
    if _db_initialized:
        logger.info("Database already initialized, skipping")
        return

    # If another initialization is in progress, wait briefly then return
    if _db_init_lock:
        logger.info("Database initialization in progress, waiting...")
        time.sleep(2)
        return

    _db_init_lock = True

    try:
        max_retries = 3  # Reduced retries
        retry_delay = 2  # Reduced delay

        for attempt in range(max_retries):
            try:
                # Test the connection with timeout
                logger.info(f"Database connection attempt {attempt + 1}/{max_retries}")
                with engine.connect() as conn:
                    conn.execute(text("SELECT 1"))
                logger.info("Database connection successful")

                # Import all models to ensure they're registered with Base
                try:
                    from ..models import (
                        User,
                        OAuthAccount,
                        Subscription,
                        Invoice,
                        Survey,
                        SurveyQuestion,
                        SurveyResponse,
                        ChatSession,
                        ChatMessage,
                        EventLog,
                    )
                except ImportError as ie:
                    logger.warning(f"Could not import some models: {ie}")

                # Run Alembic migrations instead of create_all()
                try:
                    import subprocess
                    import sys
                    import os

                    # Get the alembic directory path
                    current_dir = os.path.dirname(os.path.abspath(__file__))
                    alembic_dir = os.path.join(current_dir, "..", "..", "alembic")

                    logger.info(f"Running Alembic migrations from {alembic_dir}")

                    # Run alembic upgrade head
                    result = subprocess.run(
                        [sys.executable, "-m", "alembic", "upgrade", "head"],
                        cwd=alembic_dir,
                        capture_output=True,
                        text=True,
                        env=os.environ.copy(),
                    )

                    if result.returncode == 0:
                        logger.info("Alembic migrations completed successfully")
                        if result.stdout:
                            logger.info(f"Alembic output: {result.stdout}")
                    else:
                        logger.warning(f"Alembic migration failed: {result.stderr}")
                        logger.info("Falling back to create_all()")
                        # Fall back to create_all if migrations fail
                        Base.metadata.create_all(bind=engine)
                        logger.info("Database tables created using create_all()")

                except Exception as migration_error:
                    logger.warning(f"Failed to run Alembic migrations: {str(migration_error)}")
                    logger.info("Falling back to create_all()")
                    # Fall back to create_all if migrations fail
                    Base.metadata.create_all(bind=engine)
                    logger.info("Database tables created using create_all()")

                _db_initialized = True
                return

            except SQLAlchemyError as e:
                if attempt < max_retries - 1:
                    logger.warning(f"Database connection attempt {attempt + 1} failed: {str(e)}")
                    logger.info(f"Retrying in {retry_delay} seconds...")
                    time.sleep(retry_delay)
                else:
                    logger.error("Failed to connect to database after retries")
                    raise RuntimeError(f"Database connection failed: {str(e)}")
            except Exception as e:
                logger.error(f"Failed to create database tables: {str(e)}")
                break
    finally:
        _db_init_lock = False


def check_db_health() -> bool:
    """
    Check if database is healthy.
    Returns True if healthy, False otherwise.
    """
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            # Explicitly fetch results to ensure query execution
            result.fetchone()
        return True
    except Exception as e:  # Catch broader exception
        # Log directly to stdout since logging might not be configured
        print(f"CRITICAL DATABASE ERROR: {str(e)}")
        import traceback

        traceback.print_exc()
        return False
