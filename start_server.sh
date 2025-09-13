#!/bin/bash
echo "Starting Whisper Transcription Server..."
echo
echo "Installing Python dependencies if needed..."
pip install -r requirements.txt
echo
echo "Starting Whisper WebSocket server..."
echo "Server will be available at http://localhost:9090"
echo
python server.py