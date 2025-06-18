#!/bin/bash
set -e

echo "Starting Reflex application with UV..."

# Activate virtual environment
source /app/.venv/bin/activate

# If running in test mode, skip heavy dependency checks and start FastAPI immediately.
if [ "${TESTING}" = "true" ]; then
  echo "TESTING=true detected: generating self-signed TLS cert for HTTPS..."
  CERT_FILE=/tmp/selfsigned.crt
  KEY_FILE=/tmp/selfsigned.key
  if [ ! -f "$CERT_FILE" ]; then
    openssl req -x509 -nodes -days 1 -newkey rsa:2048 -keyout "$KEY_FILE" -out "$CERT_FILE" -subj "/CN=localhost" >/dev/null 2>&1
  fi
  echo "Starting FastAPI app with HTTPS..."
  exec uvicorn surveychat_app.main:api --host 0.0.0.0 --port 8000 --log-level info --ssl-keyfile "$KEY_FILE" --ssl-certfile "$CERT_FILE"
fi

# Check if reflex is available
which reflex || {
    echo "Installing reflex..."
    uv pip install reflex
}

# Check for required dependencies and install them if missing
echo "Checking and installing required dependencies..."

python -c "import itsdangerous" 2>/dev/null || {
    echo "Installing itsdangerous..."
    uv pip install itsdangerous==2.2.0
}

python -c "import email_validator" 2>/dev/null || {
    echo "Installing email_validator..."
    uv pip install email-validator
}

python -c "import pydantic_settings" 2>/dev/null || {
    echo "Installing pydantic_settings..."
    uv pip install pydantic-settings==2.9.1
}

python -c "import psycopg2" 2>/dev/null || {
    echo "Installing psycopg2-binary..."
    uv pip install psycopg2-binary==2.9.10
}

python -c "import sqlalchemy" 2>/dev/null || {
    echo "Installing sqlalchemy..."
    uv pip install sqlalchemy==2.0.41
}

python -c "import openai" 2>/dev/null || {
    echo "Installing openai..."
    uv pip install openai==1.12.0
}

python -c "from passlib.hash import argon2" 2>/dev/null || {
    echo "Installing passlib with argon2..."
    uv pip install 'passlib[argon2]'
}

python -c "import jose" 2>/dev/null || {
    echo "Installing python-jose with cryptography..."
    uv pip install 'python-jose[cryptography]'
}

python -c "import authlib" 2>/dev/null || {
    echo "Installing authlib..."
    uv pip install Authlib
}

python -c "import requests" 2>/dev/null || {
    echo "Installing requests..."
    uv pip install requests
}

python -c "import httpx" 2>/dev/null || {
    echo "Installing httpx..."
    uv pip install httpx
}

python -c "import fastapi" 2>/dev/null || {
    echo "Installing fastapi..."
    uv pip install fastapi
}

python -c "import uvicorn" 2>/dev/null || {
    echo "Installing uvicorn..."
    uv pip install uvicorn
}

python -c "import granian" 2>/dev/null || {
    echo "Installing granian..."
    uv pip install granian
}

python -c "import alembic" 2>/dev/null || {
    echo "Installing alembic..."
    uv pip install alembic
}

python -c "import multipart" 2>/dev/null || {
    echo "Installing python-multipart..."
    uv pip install python-multipart
}

python -c "import dotenv" 2>/dev/null || {
    echo "Installing python-dotenv..."
    uv pip install python-dotenv
}

# Ensure Alembic is set up and apply DB migrations
if [ ! -f "alembic.ini" ]; then
  echo "Initializing Alembic..."
  alembic init alembic
fi

echo "Running Alembic migrations..."
alembic upgrade head

# Verify reflex installation
reflex --version

# Check if we have the proper app structure
if [ ! -f "rxconfig.py" ]; then
    echo "Error: rxconfig.py not found. This should be in the reflex directory."
    exit 1
fi

# All dependencies verified. Starting Reflex server...
# For test environment, run FastAPI directly to speed startup
if [ "${TESTING}" = "true" ]; then
  echo "Running FastAPI app directly for test environment..."
  exec uvicorn surveychat_app.main:api --host 0.0.0.0 --port 8000 --log-level info
else
  echo "All dependencies verified. Starting Reflex server..."
  exec reflex run --env prod --frontend-port 3000 --backend-port 8000 --backend-host 0.0.0.0 --loglevel info
fi 
