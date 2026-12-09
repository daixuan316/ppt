@echo off
chcp 65001 >nul
title AI 课程课件
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0run.ps1" %*
pause
