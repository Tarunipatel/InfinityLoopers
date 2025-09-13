@echo off
title Whisper Transcription Dashboard
echo Starting Whisper Transcription Dashboard...
echo.
echo This will start both frontend and backend servers.
echo.
echo Starting backend server in new window...
start "Whisper Server" cmd /k "start_server.bat"
echo.
echo Waiting 5 seconds for server to start...
timeout /t 5 /nobreak > nul
echo.
echo Starting frontend...
call start_frontend.bat