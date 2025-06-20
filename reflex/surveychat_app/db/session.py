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

DATABASE_URL = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{database_host}:{POSTGRES_PORT}/{POSTGRES_DB}"

logger.info(f"Using database URL: postgresql://{POSTGRES_USER}:***@{database_host}:{POSTGRES_PORT}/{POSTGRES_DB}")

# Create engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {}
)

# Create session maker
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create declarative base
Base = declarative_base()

def get_db() -> Generator:
    """
    Database session dependency with error handling and retry logic.
    """
    db = SessionLocal()
    try:
        yield db
    except SQLAlchemyError as e:
        logger.error(f"Database error: {str(e)}")
        db.rollback()
        raise
    finally:
        db.close()

def init_db() -> None:
    """
    Initialize database with retry logic and create tables.
    """
    max_retries = 5
    retry_delay = 5  # seconds

    for attempt in range(max_retries):
        try:
            # Test the connection
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            logger.info("Database connection successful")
            
            # Import all models to ensure they're registered with Base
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
            
            # Create all tables
            Base.metadata.create_all(bind=engine)
            logger.info("Database tables created successfully")
            return
        except SQLAlchemyError as e:
            if attempt < max_retries - 1:
                logger.warning(
                    f"Database connection attempt {attempt + 1} failed: {str(e)}"
                )
                logger.info(f"Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
            else:
                logger.error("Failed to connect to database after multiple attempts")
                raise RuntimeError(f"Database connection failed: {str(e)}")
        except Exception as e:
            logger.error(f"Failed to create database tables: {str(e)}")
            raise RuntimeError(f"Database initialization failed: {str(e)}")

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
