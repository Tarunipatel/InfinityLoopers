#!/bin/bash
echo "Starting Whisper Transcription Dashboard..."
echo
echo "This will start both frontend and backend servers."
echo

# Make scripts executable
chmod +x start_server.sh
chmod +x start_frontend.sh

echo "Starting backend server in background..."
gnome-terminal -- bash -c "./start_server.sh; exec bash" 2>/dev/null || \
xterm -e "./start_server.sh" 2>/dev/null || \
./start_server.sh &

echo
echo "Waiting 5 seconds for server to start..."
sleep 5
echo
echo "Starting frontend..."
./start_frontend.sh