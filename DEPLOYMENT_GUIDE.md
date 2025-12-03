# 🚀 SkillMatch Deployment Guide

## Deployment Options Overview

### Option 1: **Heroku** (Easiest, Fastest)
- ✅ Free tier available
- ✅ Git-based deployment
- ✅ Easy database setup
- ⏱️ Time: 30-45 minutes
- 💰 Cost: Free (with limitations) or $7-50/month

### Option 2: **AWS** (Most Scalable)
- ✅ Very scalable
- ✅ Many services available
- ⚠️ More complex setup
- ⏱️ Time: 2-3 hours
- 💰 Cost: Pay-as-you-go

### Option 3: **DigitalOcean** (Good Balance)
- ✅ Simple & affordable
- ✅ Good documentation
- ✅ Droplets or App Platform
- ⏱️ Time: 1-2 hours
- 💰 Cost: $5-12/month

### Option 4: **Render** (Modern Alternative)
- ✅ Modern platform
- ✅ Free tier available
- ✅ Automatic HTTPS
- ⏱️ Time: 30-45 minutes
- 💰 Cost: Free tier or $7+/month

---

## Recommended: Heroku (Quick & Easy)

### Why Heroku?
- Simplest for beginners
- Git-based deployment (push to deploy)
- Built-in database options
- Free tier perfect for testing
- Can upgrade later if needed

---

## Step-by-Step: Deploy to Heroku

### Step 1: Create Heroku Account

1. Go to https://www.heroku.com
2. Click "Sign Up"
3. Fill in email, password, company (optional)
4. Verify email
5. Choose role: "Developer"

### Step 2: Install Heroku CLI

**Windows:**
```bash
# Download installer from https://devcenter.heroku.com/articles/heroku-cli
# Or use chocolatey
choco install heroku-cli

# Verify installation
heroku --version
```

**After Installation:**
```bash
# Login to Heroku
heroku login
# Browser will open for authentication
```

### Step 3: Prepare Git Repository

```bash
cd c:\Users\rajat\Documents\3rdSem\Minor Project\skillmath-phase1

# Initialize git if not already done
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: SkillMatch job matching platform"

# Add remote (we'll do this after creating app)
```

### Step 4: Create Heroku App

```bash
# Create app with unique name
heroku create skillmatch-platform
# Or let Heroku generate a name: heroku create

# View your app URL:
# https://skillmatch-platform.herokuapp.com
```

### Step 5: Configure Environment Variables

**Create/Update `.env` file for production:**

```env
# Production environment
FLASK_ENV=production
DEBUG=False
SECRET_KEY=your-secure-secret-key-here-change-this
JWT_SECRET_KEY=your-secure-jwt-key-here-change-this

# Database (will set via Heroku CLI)
DATABASE_URL=postgresql://...

# Email (optional)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASS=your-app-password
SMTP_FROM=noreply@skillmatch.com
```

**Set Heroku config variables:**

```bash
# Set production secrets
heroku config:set FLASK_ENV=production
heroku config:set DEBUG=False
heroku config:set SECRET_KEY=your-very-secure-random-key-here
heroku config:set JWT_SECRET_KEY=your-very-secure-jwt-key-here

# Verify
heroku config
```

### Step 6: Add Database (PostgreSQL)

**Option A: Heroku Postgres (Recommended)**

```bash
# Add PostgreSQL to app
heroku addons:create heroku-postgresql:hobby-dev
# hobby-dev is free tier (20MB)

# Verify
heroku addons
```

**Option B: Migrate from MySQL to PostgreSQL**

Create migration script `backend/migrate_to_postgres.py`:

```python
import os
import MySQLdb
import psycopg2
from dotenv import load_dotenv

load_dotenv()

# Connect to both databases
mysql_conn = MySQLdb.connect(
    host=os.environ.get('DB_HOST'),
    user=os.environ.get('DB_USER'),
    passwd=os.environ.get('DB_PASSWORD'),
    db=os.environ.get('DB_NAME')
)

postgres_conn = psycopg2.connect(os.environ.get('DATABASE_URL'))

# Copy tables and data...
```

### Step 7: Create Procfile

Create `Procfile` in project root:

```
web: gunicorn backend.app:app
worker: python backend/tasks.py
release: flask db upgrade
```

### Step 8: Update Requirements

```bash
# Add production dependencies
pip install gunicorn psycopg2-binary python-dotenv

# Update requirements.txt
pip freeze > backend/requirements.txt

# Add to requirements.txt:
gunicorn==21.2.0
psycopg2-binary==2.9.9
```

### Step 9: Update Frontend API Endpoints

**File: `frontend/src/contexts/AuthContext.js`**

Change all `http://localhost:5000` to your Heroku URL:

```javascript
// OLD
const response = await axios.post('http://localhost:5000/api/login', {

// NEW
const API_URL = process.env.REACT_APP_API_URL || 'https://skillmatch-platform.herokuapp.com';
const response = await axios.post(`${API_URL}/api/login`, {
```

**Create `.env.production` in frontend:**

```env
REACT_APP_API_URL=https://skillmatch-platform.herokuapp.com
```

### Step 10: Deploy to Heroku

```bash
# Add Heroku remote
heroku git:remote -a skillmatch-platform

# Deploy
git push heroku master
# or: git push heroku main

# View logs
heroku logs --tail

# Check if app is running
heroku ps
```

### Step 11: Initialize Database

```bash
# Run migrations
heroku run flask db upgrade
# or
heroku run python backend/seed.py
```

### Step 12: Test Deployment

1. Go to https://skillmatch-platform.herokuapp.com
2. Test all features:
   - ✅ Register user
   - ✅ Login
   - ✅ Upload resume
   - ✅ Apply for job
   - ✅ View applications

---

## Alternative: Docker Deployment

### Create Dockerfile

**File: `Dockerfile`**

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    default-libmysqlclient-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy backend
COPY backend/ ./backend/
COPY backend/requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy frontend build
COPY frontend/build ./frontend/build

# Expose port
EXPOSE 5000

# Run Flask app
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "backend.app:app"]
```

**File: `docker-compose.yml`**

```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/skillmatch
      - FLASK_ENV=production
    depends_on:
      - db

  db:
    image: postgres:15
    environment:
      - POSTGRES_USER=skillmatch_user
      - POSTGRES_PASSWORD=secure_password
      - POSTGRES_DB=skillmatch_db
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

---

## Security Checklist

- [ ] Remove debug mode (DEBUG=False)
- [ ] Set strong SECRET_KEY (32+ random characters)
- [ ] Set strong JWT_SECRET_KEY
- [ ] Use environment variables for all secrets
- [ ] Enable HTTPS only
- [ ] Set CORS properly (not * in production)
- [ ] Configure CSRF protection
- [ ] Set secure cookies
- [ ] Rotate JWT tokens regularly
- [ ] Set up logging & monitoring
- [ ] Regular security updates
- [ ] Database backups enabled

---

## Performance Optimization

### Backend
- [ ] Enable caching (Redis)
- [ ] Optimize database queries
- [ ] Use connection pooling
- [ ] Gzip compression
- [ ] Rate limiting

### Frontend
- [ ] Minify JavaScript
- [ ] Optimize images
- [ ] Use CDN for assets
- [ ] Lazy loading
- [ ] Code splitting

---

## Monitoring & Logging

### Set Up
- [ ] Application Performance Monitoring (APM)
- [ ] Error tracking (Sentry)
- [ ] Log aggregation (LogRocket)
- [ ] Uptime monitoring
- [ ] Performance metrics

### Tools
- **Sentry** - Error tracking
- **New Relic** - APM
- **DataDog** - Monitoring
- **LogRocket** - Session replay

---

## DNS & Domain

1. **Buy Domain**
   - Namecheap, GoDaddy, Google Domains

2. **Update DNS**
   - Point to Heroku
   - Add CNAME record

3. **SSL Certificate**
   - Heroku provides free SSL
   - Auto-renewed

---

## Costs Estimate (Monthly)

| Service | Free | Hobby | Production |
|---------|------|-------|-----------|
| Heroku Dyno | ❌ | $7 | $50+ |
| PostgreSQL | 20MB | $9 | $50+ |
| File Storage | S3 | $1 | $5+ |
| Monitoring | No | $10 | $50+ |
| **Total** | **$0** | **$27** | **$155+** |

---

## Post-Deployment

### Daily
- [ ] Monitor error logs
- [ ] Check uptime status
- [ ] Review user feedback

### Weekly
- [ ] Performance review
- [ ] Security updates
- [ ] Database backups check

### Monthly
- [ ] Feature release
- [ ] Dependency updates
- [ ] Cost optimization

---

## Next Steps

1. **Decide on platform** (Heroku recommended)
2. **Create account** on chosen platform
3. **Prepare code** (remove debug mode, set env vars)
4. **Deploy backend** first
5. **Deploy frontend** second
6. **Test thoroughly**
7. **Set up monitoring**
8. **Launch!**

---

## Quick Deployment Command Reference

### Heroku
```bash
# Create app
heroku create skillmatch-platform

# Deploy
git push heroku main

# View logs
heroku logs --tail

# Run command
heroku run python backend/seed.py

# SSH into dyno
heroku ps:exec
```

### Docker (Local)
```bash
# Build image
docker build -t skillmatch:latest .

# Run container
docker run -p 5000:5000 skillmatch:latest
```

---

**Recommended:** Start with Heroku free tier to test, then upgrade to production when ready.

Would you like me to help with any specific deployment method?
