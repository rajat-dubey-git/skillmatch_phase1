@echo off
REM Install Heroku CLI automatically on Windows

echo.
echo ========================================
echo 📦 Installing Heroku CLI for Windows
echo ========================================
echo.

REM Check if Heroku is already installed
heroku --version >nul 2>&1
if errorlevel 0 (
    echo ✅ Heroku CLI is already installed
    exit /b 0
)

REM Method 1: Try using winget (Windows 10.1+)
echo Attempting installation via winget...
winget install Heroku.CLI >nul 2>&1

if errorlevel 1 (
    echo Winget installation failed, trying npm...
    
    REM Method 2: Try using npm
    echo Attempting installation via npm...
    npm install -g heroku >nul 2>&1
    
    if errorlevel 1 (
        echo.
        echo ❌ Automatic installation failed.
        echo Please install manually:
        echo.
        echo 1. Download: https://devcenter.heroku.com/articles/heroku-cli
        echo 2. Run the installer
        echo 3. Close and reopen command prompt
        echo 4. Run DEPLOY.cmd again
        echo.
        pause
        exit /b 1
    )
) else (
    echo ✅ Heroku CLI installed successfully!
    echo Please close and reopen this command prompt, then run DEPLOY.cmd again
    pause
    exit /b 0
)

REM Verify installation
echo.
heroku --version
if errorlevel 0 (
    echo ✅ Heroku CLI installation verified!
) else (
    echo ⚠️  Installation may need command prompt restart
)

pause
