@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
title Class AI Assistant - Setup

set PY=
where python >nul 2>nul && set PY=python
if not defined PY (where py >nul 2>nul && set PY=py -3)

if not defined PY goto nopython

%PY% installer.py
goto end

:nopython
echo.
echo   [X] Python not found.
echo.
echo   1. Open  https://www.python.org/downloads/
echo   2. Download Python 3.12 (Windows installer)
echo   3. IMPORTANT: tick "Add python.exe to PATH" on the first screen
echo   4. Run this setup again
echo.
pause
exit /b 1

:end
