@echo off
REM Spotify Clone Application Launcher for Windows

echo ========================================
echo    Spotify Clone Application
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed.
    echo Please install Python 3.6 or higher from python.org
    pause
    exit /b 1
)

REM Display Python version
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYVERSION=%%i
echo Python version: %PYVERSION%
echo.

REM Check if Pillow is installed
python -c "import PIL" >nul 2>&1
if %errorlevel% neq 0 (
    echo Warning: Pillow (PIL) is not installed.
    echo Installing Pillow...
    pip install pillow
    echo.
)

echo Starting Spotify Clone...
echo.
echo Demo Credentials:
echo   Username: demo
echo   Password: demo123
echo.
echo ========================================
echo.

REM Run the application
python spotify_app.py

pause
