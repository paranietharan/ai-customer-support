#!/bin/bash
set -e

if [ "$1" = "poller" ]; then
    echo "Starting poller..."
    exec python -m app.poller
elif [ "$1" = "api" ]; then
    echo "Starting API server..."
    exec uvicorn app.main:app --host 0.0.0.0 --port 8080
elif [ "$1" = "all" ] || [ -z "$1" ]; then
    echo "Starting both poller and API server..."
    python -m app.poller &
    POLLER_PID=$!

    uvicorn app.main:app --host 0.0.0.0 --port 8080 &
    API_PID=$!

    trap "kill -TERM $POLLER_PID $API_PID 2>/dev/null || true" SIGTERM SIGINT

    # Wait for any process to exit
    wait -n $POLLER_PID $API_PID
    EXIT_CODE=$?
    kill -TERM $POLLER_PID $API_PID 2>/dev/null || true
    exit $EXIT_CODE
else
    exec "$@"
fi
