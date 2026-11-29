@echo off
title Dialectica AI - Argument Arena
echo ===================================================
echo   Starting Dialectica AI Development Server...
echo   Open your browser at: http://127.0.0.1:8000/
echo ===================================================
echo.
.\venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
pause
