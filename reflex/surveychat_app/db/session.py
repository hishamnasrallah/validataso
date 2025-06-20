from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import SQLAlchemyError
import time
from typing import Generator
import logging
from ..core.config import settings
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create engine with connection pool settings
import logging
logging.getLogger('sqlalchemy.engine').setLevel(logging.INFO)

# Database configuration from environment variables
POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")
POSTGRES_DB = os.getenv("POSTGRES_DB", "surveychat")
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
POSTGRES_DB_URL = os.getenv("POSTGRES_DB_URL", f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{database_host}:{POSTGRES_PORT}/{POSTGRES_DB}")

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
    connect_args={
        "connect_timeout": 10,
        "application_name": "surveychat_app"
    } if "postgresql" in DATABASE_URL else {"check_same_thread": False}
)

# Create session maker
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create declarative base
Base = declarative_base()

# Global flag to prevent multiple initialization attempts
_db_initialized = False
_db_init_lock = False

def get_db() -> Generator:
    """
    Database session dependency with error handling and retry logic.
    """
    db = None
    try:
        db = SessionLocal()
        yield db
    except SQLAlchemyError as e:
        logger.error(f"Database error: {str(e)}")
        if db:
            db.rollback()
        raise
    finally:
        if db:
            db.close()

def init_db() -> None:
    """
    Initialize database with timeout protection and prevent multiple initializations.
    """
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
                        DBSurvey, 
                        SurveyQuestion, 
                        SurveyResponse, 
                        ChatSession, 
                        ChatMessage, 
                        EventLog
                    )
                except ImportError as ie:
                    logger.warning(f"Could not import some models: {ie}")
                
                # Create all tables
                Base.metadata.create_all(bind=engine)
                logger.info("Database tables created successfully")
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
