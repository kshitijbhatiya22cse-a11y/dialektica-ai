@echo off
title Dialektica AI - Argument Arena
echo ===================================================
echo   Starting Dialektica AI Development Server...
echo   Open your browser at: http://127.0.0.1:8001/
echo ===================================================
echo.
.\venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001
pause
