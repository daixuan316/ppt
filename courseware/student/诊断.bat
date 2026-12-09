@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
title Class AI Assistant - Diagnose

if exist "run-python.bat" goto usepy
where python >nul 2>nul && (python diagnose.py & goto end)
where py >nul 2>nul && (py -3 diagnose.py & goto end)
goto nopython

:usepy
call run-python.bat diagnose.py
goto end

:nopython
echo.
echo   [X] Python not found. Please run 安装.bat first.
echo.
pause

:end
