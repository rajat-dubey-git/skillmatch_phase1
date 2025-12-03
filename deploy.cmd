@echo off
REM Automated SkillMatch Deployment Wrapper (Windows)
REM Just run this file - it handles everything automatically!

setlocal enabledelayedexpansion

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python is not installed or not in PATH
    echo Please install Python 3.11+ and ensure it's in your PATH
    echo Download: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Navigate to project root
cd /d "%~dp0"

REM Run Python deployment script
python deploy_heroku.py

if errorlevel 1 (
    echo.
    echo ❌ Deployment failed. Check the output above for details.
    echo.
    pause
    exit /b 1
) else (
    echo.
    echo ✅ Deployment completed successfully!
    echo Your SkillMatch app is now live! 🎉
    echo.
    pause
    exit /b 0
)

set APP_NAME=%~1
set SMTP_USER=%~2
set SMTP_PASS=%~3

echo.
echo ========================================
echo 🚀 Starting Heroku Deployment
echo App Name: %APP_NAME%
echo ========================================
echo.

REM Step 1: Check if Heroku CLI is installed
echo Checking Heroku CLI...
heroku --version
if errorlevel 1 (
    echo ❌ Heroku CLI not found. Please install it first.
    echo Download: https://devcenter.heroku.com/articles/heroku-cli
    exit /b 1
)

REM Step 2: Check if logged in to Heroku
echo Checking Heroku login...
heroku auth:whoami >nul 2>&1
if errorlevel 1 (
    echo Please login to Heroku:
    heroku login
)

REM Step 3: Build frontend
echo.
echo 🎨 Building React frontend...
cd frontend
call npm install
call npm run build
if errorlevel 1 (
    echo ❌ Frontend build failed
    exit /b 1
)
cd ..

REM Step 4: Initialize git if needed
if not exist ".git" (
    echo.
    echo 📦 Initializing git repository...
    git init
    git add .
    git commit -m "Initial deployment commit"
)

REM Step 5: Create Heroku app
echo.
echo ☁️  Creating Heroku app: %APP_NAME%
heroku create %APP_NAME% 2>nul || (
    echo App already exists or error occurred
)

REM Step 6: Add database
echo.
echo 🗄️  Adding ClearDB database...
heroku addons:create cleardb:ignite -a %APP_NAME% 2>nul || (
    echo Database already exists or error occurred
)

REM Step 7: Generate and set secure keys
echo.
echo 🔐 Setting environment variables...

REM Generate SECRET_KEY
for /f "delims=" %%a in ('python -c "import os; print(os.urandom(32).hex())" 2>nul || python -c "import os; print(os.urandom(32).hex())"') do set SECRET_KEY=%%a

REM Generate JWT_SECRET_KEY
for /f "delims=" %%a in ('python -c "import os; print(os.urandom(32).hex())" 2>nul || python -c "import os; print(os.urandom(32).hex())"') do set JWT_SECRET_KEY=%%a

heroku config:set SECRET_KEY="%SECRET_KEY%" -a %APP_NAME%
heroku config:set JWT_SECRET_KEY="%JWT_SECRET_KEY%" -a %APP_NAME%

if not "%SMTP_USER%"=="" (
    echo Setting SMTP configuration...
    heroku config:set SMTP_HOST="smtp.gmail.com" -a %APP_NAME%
    heroku config:set SMTP_PORT="587" -a %APP_NAME%
    heroku config:set SMTP_USER="%SMTP_USER%" -a %APP_NAME%
    heroku config:set SMTP_PASS="%SMTP_PASS%" -a %APP_NAME%
    heroku config:set SMTP_FROM="noreply@skillmatch.com" -a %APP_NAME%
)

heroku config:set FLASK_ENV="production" -a %APP_NAME%
heroku config:set DEBUG="False" -a %APP_NAME%

REM Step 8: Deploy to Heroku
echo.
echo 📤 Deploying to Heroku...
git push heroku main 2>nul || git push heroku master

if errorlevel 1 (
    echo ❌ Deployment failed
    exit /b 1
)

REM Step 9: Initialize database
echo.
echo 🗄️  Initializing database...
heroku run python backend/seed.py -a %APP_NAME%

REM Step 10: Show deployment info
echo.
echo ========================================
echo ✅ DEPLOYMENT COMPLETE!
echo ========================================
echo.
echo 🌐 Your app is live at:
echo https://%APP_NAME%.herokuapp.com
echo.
echo 📊 Useful commands:
echo - View logs: heroku logs --tail -a %APP_NAME%
echo - View config: heroku config -a %APP_NAME%
echo - View app info: heroku apps:info -a %APP_NAME%
echo.
echo 📝 Next steps:
echo 1. Visit https://%APP_NAME%.herokuapp.com
echo 2. Create a test account
echo 3. Test all functionality
echo 4. Monitor logs in real-time
echo.
echo ========================================
pause
