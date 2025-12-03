@echo off
REM Automated SkillMatch Deployment - API Method (No Heroku CLI Required!)

setlocal enabledelayedexpansion

echo.
echo ========================================
echo 🚀 SKILLMATCH DEPLOYMENT (API Method)
echo ========================================
echo.
echo This method does NOT require Heroku CLI
echo You only need your Heroku API token
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python is not installed
    echo Please install Python 3.8+ from https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Navigate to project root
cd /d "%~dp0"

REM Install requests library if needed
echo Installing required packages...
pip install requests >nul 2>&1

REM Run Python deployment script
echo.
echo Starting deployment...
echo.
python deploy_heroku_api.py

if errorlevel 1 (
    echo.
    echo ❌ Deployment failed. Check the output above.
    echo.
    pause
    exit /b 1
) else (
    echo.
    echo ✅ Deployment initiated!
    echo Your app should be live soon!
    echo.
    pause
    exit /b 0
)
