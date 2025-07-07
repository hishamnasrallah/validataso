#!/bin/bash
set -e

echo "Starting Reflex application in DEVELOPMENT mode..."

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

# Ensure Alembic is set up and apply DB migrations
if [ ! -f "alembic.ini" ]; then
  echo "Initializing Alembic..."
  alembic init alembic
fi

echo "Running Alembic migrations..."
alembic upgrade head

# Check if we have the proper app structure
if [ ! -f "rxconfig.py" ]; then
    echo "Error: rxconfig.py not found. This should be in the reflex directory."
    exit 1
fi

# All dependencies verified. Starting Reflex server in DEVELOPMENT mode...
echo "Starting Reflex server in DEVELOPMENT mode (faster startup, no production optimizations)..."
exec reflex run --env dev --frontend-port 3000 --backend-port 8000 --backend-host 0.0.0.0 --loglevel info 