#!/usr/bin/env python3
"""
Database initialization script for Validata application.
This script ensures the database schema is correct by running Alembic migrations.
"""

import os
import sys
import subprocess
import time
import psycopg2
from pathlib import Path


def wait_for_database():
    """Wait for database to be ready."""
    print("Waiting for database to be ready...")

    max_retries = 30
    retry_delay = 2

    for attempt in range(max_retries):
        try:
            conn = psycopg2.connect(
                host=os.getenv("POSTGRES_HOST", "db"),
                port=os.getenv("POSTGRES_PORT", "5432"),
                database=os.getenv("POSTGRES_DB", "Validata"),
                user=os.getenv("POSTGRES_USER", "postgres"),
                password=os.getenv("POSTGRES_PASSWORD", "postgres"),
            )
            conn.close()
            print("Database is ready!")
            return True
        except Exception as e:
            if attempt < max_retries - 1:
                print(f"Database not ready (attempt {attempt + 1}/{max_retries}): {e}")
                time.sleep(retry_delay)
            else:
                print(f"Database failed to become ready after {max_retries} attempts")
                return False


def run_migrations():
    """Run Alembic migrations."""
    print("Running database migrations...")

    try:
        # Get the alembic directory path
        current_dir = Path(__file__).parent
        alembic_dir = current_dir / "alembic"

        print(f"Running Alembic migrations from {alembic_dir}")

        # Run alembic upgrade head
        result = subprocess.run(
            [sys.executable, "-m", "alembic", "upgrade", "head"],
            cwd=alembic_dir,
            capture_output=True,
            text=True,
            env=os.environ.copy(),
        )

        if result.returncode == 0:
            print("Alembic migrations completed successfully")
            if result.stdout:
                print(f"Alembic output: {result.stdout}")
            return True
        else:
            print(f"Alembic migration failed: {result.stderr}")
            return False

    except Exception as e:
        print(f"Failed to run Alembic migrations: {str(e)}")
        return False


def main():
    """Main function."""
    print("Starting database initialization...")

    # Wait for database
    if not wait_for_database():
        print("Failed to connect to database")
        sys.exit(1)

    # Run migrations
    if not run_migrations():
        print("Failed to run migrations")
        sys.exit(1)

    print("Database initialization completed successfully!")


if __name__ == "__main__":
    main()
