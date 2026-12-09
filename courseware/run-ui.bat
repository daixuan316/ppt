@echo off
chcp 65001 >nul
title Voice RAG - Class Assistant
cd /d "%~dp0"

echo.
echo   Starting local voice assistant ...
echo   http://127.0.0.1:8770/
echo.

start "voice-rag" /min cmd /c "python labs\voice_rag_server.py --port 8770"

rem wait for the server to finish loading models (~10s)
ping -n 12 127.0.0.1 >nul
start "" http://127.0.0.1:8770/

echo   Browser opened. The server runs in the minimized window.
echo   Close that window to stop the service.
echo.
pause
