#!/bin/bash
set -e

echo "Starting Reflex application (optimized)..."

# Activate virtual environment
source /app/.venv/bin/activate

# Handle database migrations if not skipped
if [ "${SKIP_MIGRATIONS}" != "true" ] && [ "${SKIP_DB_INIT}" != "true" ]; then
    echo "Running database migrations..."
    alembic upgrade head || echo "Migration failed, continuing..."
fi

# For test environment with HTTPS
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

# Start Reflex in development mode for faster startup
REFLEX_ENV=${REFLEX_ENV:-dev}
echo "Starting Reflex in $REFLEX_ENV mode..."

# Use dev mode by default for faster startup - production builds take 2-5 minutes
exec reflex run --env $REFLEX_ENV --frontend-port 3000 --backend-port 8000 --backend-host 0.0.0.0 --loglevel info 