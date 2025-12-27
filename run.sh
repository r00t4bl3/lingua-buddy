#!/usr/bin/env bash

# Launcher script for the AI Language Buddy MVP

echo "Starting AI Language Buddy..."

# Activate venv if exists, else assume packages installed
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Start the web UI in background
python3 src/web.py &
WEB_PID=$!

echo "Web UI started on http://localhost:5000 (PID: $WEB_PID)"

# Note: For full MVP, integrate FSM with wake word/STT loop
# For now, web UI handles config, FSM can be tested separately

echo "Press Ctrl+C to stop."
trap "kill $WEB_PID; exit" INT
wait