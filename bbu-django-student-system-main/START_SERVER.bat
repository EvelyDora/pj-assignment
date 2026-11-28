@echo off
echo ========================================
echo  BBU Student Management System - Start
echo ========================================
cd /d "%~dp0"
echo Starting Django development server...
echo.
echo Open your browser at: http://127.0.0.1:8000
echo.
echo Press Ctrl+C to stop the server.
echo ========================================
python manage.py runserver
pause
