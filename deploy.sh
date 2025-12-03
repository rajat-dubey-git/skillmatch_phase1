#!/bin/bash
# Quick Deployment Script for Heroku
# Usage: ./deploy.sh skillmatch-phase1 gmail-address gmail-app-password

APP_NAME=${1:-skillmatch-phase1}
SMTP_USER=${2}
SMTP_PASS=${3}

if [ -z "$APP_NAME" ]; then
    echo "Usage: ./deploy.sh <app-name> <smtp-user> <smtp-pass>"
    echo "Example: ./deploy.sh skillmatch-phase1 your-email@gmail.com your-app-password"
    exit 1
fi

echo "🚀 Starting Heroku Deployment for: $APP_NAME"

# Step 1: Generate secure keys
echo "📋 Generating secure keys..."
SECRET_KEY=$(python -c 'import os; print(os.urandom(32).hex())' 2>/dev/null || python3 -c 'import os; print(os.urandom(32).hex())')
JWT_SECRET_KEY=$(python -c 'import os; print(os.urandom(32).hex())' 2>/dev/null || python3 -c 'import os; print(os.urandom(32).hex())')

# Step 2: Build frontend
echo "🎨 Building React frontend..."
cd frontend
npm install
npm run build
cd ..

# Step 3: Initialize git if needed
if [ ! -d ".git" ]; then
    echo "📦 Initializing git repository..."
    git init
    git add .
    git commit -m "Initial deployment commit"
fi

# Step 4: Create Heroku app
echo "☁️  Creating Heroku app: $APP_NAME"
heroku create $APP_NAME 2>/dev/null || echo "App already exists, skipping creation"

# Step 5: Add database
echo "🗄️  Adding ClearDB database..."
heroku addons:create cleardb:ignite -a $APP_NAME 2>/dev/null || echo "Database already exists"

# Step 6: Set environment variables
echo "🔐 Setting environment variables..."
heroku config:set SECRET_KEY="$SECRET_KEY" -a $APP_NAME
heroku config:set JWT_SECRET_KEY="$JWT_SECRET_KEY" -a $APP_NAME

if [ -n "$SMTP_USER" ] && [ -n "$SMTP_PASS" ]; then
    heroku config:set SMTP_HOST="smtp.gmail.com" -a $APP_NAME
    heroku config:set SMTP_PORT="587" -a $APP_NAME
    heroku config:set SMTP_USER="$SMTP_USER" -a $APP_NAME
    heroku config:set SMTP_PASS="$SMTP_PASS" -a $APP_NAME
    heroku config:set SMTP_FROM="noreply@skillmatch.com" -a $APP_NAME
fi

heroku config:set FLASK_ENV="production" -a $APP_NAME
heroku config:set DEBUG="False" -a $APP_NAME

# Step 7: Deploy to Heroku
echo "📤 Deploying to Heroku..."
git push heroku main 2>/dev/null || git push heroku master

# Step 8: Initialize database
echo "🗄️  Initializing database..."
heroku run python backend/seed.py -a $APP_NAME

# Step 9: Show deployment info
echo ""
echo "✅ Deployment complete!"
echo "🌐 Your app is live at: https://$APP_NAME.herokuapp.com"
echo ""
echo "📊 View logs: heroku logs --tail -a $APP_NAME"
echo "⚙️  View config: heroku config -a $APP_NAME"
echo ""
echo "📝 Next steps:"
echo "1. Visit https://$APP_NAME.herokuapp.com"
echo "2. Create a test account"
echo "3. Test all functionality"
echo "4. Monitor with: heroku logs --tail -a $APP_NAME"
