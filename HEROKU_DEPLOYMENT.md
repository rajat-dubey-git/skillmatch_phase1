# 🚀 Heroku Deployment Guide - SkillMatch

Complete step-by-step guide to deploy SkillMatch to Heroku (Easiest & Fastest)

## Prerequisites

1. **Create Heroku Account**: https://www.heroku.com
2. **Install Heroku CLI**: https://devcenter.heroku.com/articles/heroku-cli
3. **Git Installed**: For version control and deployment
4. **GitHub Account** (Optional): For easier integration with Heroku

---

## Step 1: Prepare Your Code for Production

### 1.1 Update Frontend Configuration

Edit `frontend/src/contexts/AuthContext.js` and update API URLs:

```javascript
// Change from localhost to production API
const API_BASE_URL = process.env.REACT_APP_API_URL || 'https://skillmatch-api.herokuapp.com';
```

Or create `frontend/.env.production`:
```
REACT_APP_API_URL=https://skillmatch-api.herokuapp.com
REACT_APP_ENV=production
```

### 1.2 Build Frontend for Production

```bash
cd frontend
npm install
npm run build
```

This creates optimized production build in `frontend/build/`.

### 1.3 Verify Backend Configuration

Ensure `backend/app.py` uses correct config:

```python
app.config.from_object('config_production.Config')  # For production
```

---

## Step 2: Set Up Git Repository

### 2.1 Initialize Git (if not already done)

```bash
# Navigate to project root
cd c:\Users\rajat\Documents\3rdSem\Minor Project\skillmath-phase1

# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit - Ready for production deployment"
```

### 2.2 Add GitHub Remote (Optional but Recommended)

```bash
# Create repo on GitHub first, then:
git remote add origin https://github.com/yourusername/skillmath-phase1.git
git branch -M main
git push -u origin main
```

---

## Step 3: Deploy to Heroku

### 3.1 Login to Heroku

```bash
heroku login
```

Opens browser for authentication.

### 3.2 Create Heroku App

```bash
# Create new Heroku app
heroku create skillmatch-phase1

# Or use existing app:
# heroku apps:info -a skillmatch-phase1
```

### 3.3 Add Database (ClearDB MySQL - Free Tier)

```bash
# Add free ClearDB database
heroku addons:create cleardb:ignite -a skillmatch-phase1

# Verify database URL was set
heroku config -a skillmatch-phase1 | grep DATABASE_URL
```

### 3.4 Set Environment Variables

```bash
# Generate secure keys
# Run this in Python:
# >>> import os; print(os.urandom(32).hex())

# Set SECRET_KEY
heroku config:set SECRET_KEY="your-generated-secure-key" -a skillmatch-phase1

# Set JWT_SECRET_KEY
heroku config:set JWT_SECRET_KEY="your-generated-jwt-key" -a skillmatch-phase1

# Set SMTP Configuration (Gmail recommended)
heroku config:set SMTP_HOST="smtp.gmail.com" -a skillmatch-phase1
heroku config:set SMTP_PORT="587" -a skillmatch-phase1
heroku config:set SMTP_USER="your-email@gmail.com" -a skillmatch-phase1
heroku config:set SMTP_PASS="your-app-password" -a skillmatch-phase1
heroku config:set SMTP_FROM="noreply@skillmatch.com" -a skillmatch-phase1

# Set Flask environment
heroku config:set FLASK_ENV="production" -a skillmatch-phase1
heroku config:set DEBUG="False" -a skillmatch-phase1

# Verify all config
heroku config -a skillmatch-phase1
```

**For Gmail SMTP Setup:**
1. Enable 2-Factor Authentication on your Gmail account
2. Create App Password at: https://myaccount.google.com/apppasswords
3. Use the generated 16-character password as SMTP_PASS

### 3.5 Deploy Code to Heroku

```bash
# Push to Heroku (from project root)
git push heroku main

# Or if using master branch:
# git push heroku master

# Watch logs during deployment
heroku logs --tail -a skillmatch-phase1
```

### 3.6 Run Database Setup

After successful deployment:

```bash
# Initialize database
heroku run python backend/seed.py -a skillmatch-phase1

# Or manually create tables:
heroku run "python -c 'from backend.app import app, db; app.app_context().push(); db.create_all()'" -a skillmatch-phase1
```

---

## Step 4: Verify Deployment

### 4.1 Check Heroku Logs

```bash
heroku logs --tail -a skillmatch-phase1
```

Look for:
- ✅ `Running on https://skillmatch-phase1.herokuapp.com`
- ✅ No error messages
- ✅ Database connection successful

### 4.2 Test Backend API

```bash
# Test basic endpoint
curl https://skillmatch-phase1.herokuapp.com/api/health

# Expected response:
# {"status": "ok"}
```

### 4.3 Test Frontend

Open in browser: `https://skillmatch-phase1.herokuapp.com`

Check for:
- ✅ App loads without errors
- ✅ Login page displays
- ✅ Network requests show API calls to HTTPS endpoint

### 4.4 Test API Calls

1. Go to `/register` and create test account
2. Login with test account
3. Test core functionality:
   - Resume upload
   - Job search/recommendations
   - Apply for job
   - User dashboard

---

## Step 5: Configure Custom Domain (Optional)

```bash
# List available domains
heroku domains -a skillmatch-phase1

# Add custom domain
heroku domains:add skillmatch.com -a skillmatch-phase1

# Update DNS records with your domain provider:
# CNAME: skillmatch.com -> skillmatch-phase1.herokuapp.com

# Enable auto-renewal of SSL certificate
heroku certs:auto:enable -a skillmatch-phase1
```

---

## Step 6: Monitor Production

### 6.1 View Logs

```bash
# Real-time logs
heroku logs --tail -a skillmatch-phase1

# Last 100 lines
heroku logs -n 100 -a skillmatch-phase1

# Filter by process type
heroku logs --dyno=web -a skillmatch-phase1
```

### 6.2 Check App Status

```bash
# App info
heroku apps:info -a skillmatch-phase1

# Dyno status
heroku ps -a skillmatch-phase1
```

### 6.3 Database Management

```bash
# Connect to database
heroku run "mysql --host=<host> --user=<user> --password=<password> <database>" -a skillmatch-phase1

# Or use Heroku CLI
heroku addons:open cleardb -a skillmatch-phase1
```

---

## Troubleshooting

### Problem: App Crashes Immediately

```bash
# Check logs
heroku logs --tail -a skillmatch-phase1

# Common causes:
# 1. Missing environment variables
# 2. Database connection issue
# 3. Python version mismatch
```

**Solution:**
- Verify all env vars: `heroku config -a skillmatch-phase1`
- Check database connection: `heroku config:get DATABASE_URL`
- Update runtime.txt to match Python version

### Problem: Static Files Not Loading

**Solution:**
```bash
# React build output should be served by Flask
# Verify frontend/build exists:
# If not, run: cd frontend && npm run build

# Then redeploy:
git add .
git commit -m "Add production build"
git push heroku main
```

### Problem: Database Migration Issues

```bash
# Reset database (destructive!)
heroku addons:destroy cleardb -a skillmatch-phase1
heroku addons:create cleardb:ignite -a skillmatch-phase1

# Re-initialize
heroku run python backend/seed.py -a skillmatch-phase1
```

### Problem: CORS Errors

Update `backend/app.py`:
```python
CORS(app, origins=[
    "https://skillmatch-phase1.herokuapp.com",
    "https://skillmatch.com",  # if using custom domain
    "http://localhost:3000"     # for development
])
```

Then:
```bash
git add .
git commit -m "Fix CORS for production"
git push heroku main
```

---

## Performance Optimization

### 6.1 Enable Dyno Sleep

By default, free Heroku dyno sleeps after 30 min. Upgrade to Eco or Pro dyno:

```bash
heroku ps:type=eco -a skillmatch-phase1
```

### 6.2 Database Connection Pooling

Already configured in `config_production.py`:

```python
SQLALCHEMY_ENGINE_OPTIONS = {
    'pool_size': 10,
    'pool_recycle': 3600,
    'pool_pre_ping': True,
}
```

### 6.3 Enable Compression

Add to `backend/app.py`:

```python
from flask_compress import Compress
Compress(app)
```

---

## Maintenance

### Scale Dynos (if needed)

```bash
# Scale web workers
heroku ps:scale web=2 -a skillmatch-phase1

# View current scale
heroku ps -a skillmatch-phase1
```

### Update Code

```bash
# Make changes locally
git add .
git commit -m "Your changes"

# Deploy
git push heroku main

# View deployment
heroku logs --tail -a skillmatch-phase1
```

### Database Backups

```bash
# Capture backup
heroku addons:open cleardb -a skillmatch-phase1

# Download backup through ClearDB console
```

---

## Cost Estimation

| Component | Tier | Cost/Month |
|-----------|------|-----------|
| Dyno | Free | $0 (sleep after 30 min) |
| Database | Free (ignite) | $0 (100MB limit) |
| **Total** | | **$0/month** |

**Recommended for Production:**
- Upgrade to Eco dyno: $7/month (always on)
- Upgrade to Spark MySQL: $9/month (dedicated)
- Total: ~$16/month

---

## Success Checklist

- [ ] Git repository created and committed
- [ ] Heroku app created
- [ ] ClearDB database added
- [ ] All environment variables set
- [ ] Code pushed to Heroku
- [ ] Database initialized
- [ ] Backend API responding
- [ ] Frontend loads correctly
- [ ] Login/Register working
- [ ] Resume upload working
- [ ] Job recommendations working
- [ ] Can apply for jobs
- [ ] Logs show no errors

---

## Next Steps

1. **Set up monitoring** with Sentry or LogRocket
2. **Configure email notifications** for users
3. **Set up backups** for database
4. **Monitor performance** with New Relic (free tier available)
5. **Plan scaling strategy** as user base grows

---

## Support

- **Heroku Docs**: https://devcenter.heroku.com
- **ClearDB Docs**: https://www.cleardb.com/documentation
- **Flask Deployment**: https://flask.palletsprojects.com/en/2.3.x/deploying/

---

**Your app will be live at: `https://skillmatch-phase1.herokuapp.com` 🎉**
