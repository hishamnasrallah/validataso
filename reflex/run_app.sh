#!/bin/bash

# Run reflex in the background
reflex run --env prod --backend-only --loglevel debug &

# Wait for reflex to start the Granian server
sleep 5

# Get the PID of the Granian server
GRANIAN_PID=$(ps aux | grep 'granian' | grep -v grep | awk '{print $2}')

# If we found a PID, kill it and restart with desired log level
if [ -n "$GRANIAN_PID" ]; then
    kill $GRANIAN_PID
    sleep 2
    granian --workers 1 --log-level info --host 0.0.0.0 --port 8000 --interface asgi --factory /app/app/app.py:app
else
    echo "Granian process not found."
    exit 1
fi
