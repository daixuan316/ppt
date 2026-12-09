@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
title Class AI Assistant

if not exist ".installed" goto nosetup

echo.
echo   Starting class AI assistant ...
echo   Browser will open at http://127.0.0.1:8770/
echo.
echo   Keep the minimized window "AI-Assistant-Service" open.
echo   Close it to stop the service.
echo.

if exist "run-python.bat" goto usepy
start "AI-Assistant-Service" /min cmd /c "python labs\voice_rag_server.py --port 8770"
goto wait

:usepy
start "AI-Assistant-Service" /min cmd /c "call run-python.bat labs\voice_rag_server.py --port 8770"

:wait
rem wait ~12s for models to load, then open the browser
ping -n 14 127.0.0.1 >nul
start "" http://127.0.0.1:8770/
exit /b 0

:nosetup
echo.
echo   [X] Not installed yet.
echo   Please double-click "安装.bat" first.
echo.
pause
exit /b 1
