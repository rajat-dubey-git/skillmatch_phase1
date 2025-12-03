@echo off
REM Deploy SkillMatch to Render - Automated Script
REM This script will push your code to GitHub and show Render deployment steps

echo.
echo ========================================
echo 🚀 SKILLMATCH RENDER DEPLOYMENT
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python not found in PATH
    echo Please ensure Python is installed and in PATH
    pause
    exit /b 1
)

REM Run deployment script
python deploy_to_render.py

if errorlevel 1 (
    echo.
    echo ❌ Deployment failed
    echo.
    pause
    exit /b 1
) else (
    echo.
    echo ✅ Deployment preparation complete!
    echo.
    pause
    exit /b 0
)
