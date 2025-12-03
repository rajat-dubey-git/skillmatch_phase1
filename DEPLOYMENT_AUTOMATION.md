# 🚀 AUTOMATED DEPLOYMENT - SkillMatch

## One-Click Deployment to Heroku

This automated deployment package will deploy your entire SkillMatch application to Heroku **completely hands-free**.

---

## ⚡ Quick Start (2 Steps)

### Step 1: Install Requirements (One Time)

```bash
# Install Heroku CLI
# Windows: https://devcenter.heroku.com/articles/heroku-cli
# Mac: brew install heroku
# Linux: curl https://cli-assets.heroku.com/install.sh | sh
```

### Step 2: Run Deployment

**Double-click this file:**
```
DEPLOY.cmd
```

**OR run from command line:**
```bash
python deploy_heroku.py
```

That's it! ✅

---

## What Happens During Deployment

The script automatically:

1. ✅ Checks all prerequisites (Git, Node, Python, Heroku CLI)
2. ✅ Verifies Heroku login (prompts if needed)
3. ✅ Generates production secret keys
4. ✅ Builds React app for production
5. ✅ Initializes git repository
6. ✅ Creates Heroku app with unique name
7. ✅ Provisions ClearDB MySQL database
8. ✅ Sets production environment variables
9. ✅ Deploys code to Heroku
10. ✅ Initializes database
11. ✅ Verifies deployment
12. ✅ Provides live website URL

**Estimated time: 5-10 minutes**

---

## 📋 Requirements

Before running deployment, ensure you have:

- [ ] **Python 3.8+** installed and in PATH
- [ ] **Node.js + npm** installed
- [ ] **Git** installed
- [ ] **Heroku CLI** installed ([Download](https://devcenter.heroku.com/articles/heroku-cli))
- [ ] **Heroku Account** created ([Sign up free](https://www.heroku.com))
- [ ] **Internet connection**

### Check Prerequisites

Run these commands to verify:

```bash
python --version      # Should show Python 3.x.x
node --version        # Should show Node.js version
npm --version         # Should show npm version
git --version         # Should show Git version
heroku --version      # Should show Heroku version
```

If any are missing, install them and try again.

---

## 🔑 First Time Setup

### 1. Create Heroku Account (Free)

1. Go to https://www.heroku.com
2. Click "Sign up for free"
3. Fill in details and verify email
4. Done!

### 2. Install Heroku CLI

**Windows:**
- Download installer: https://devcenter.heroku.com/articles/heroku-cli
- Or via winget: `winget install Heroku.CLI`

**Mac:**
```bash
brew install heroku
```

**Linux:**
```bash
curl https://cli-assets.heroku.com/install.sh | sh
```

### 3. Login to Heroku (First Time Only)

The deployment script will prompt you if you're not logged in. Just follow the browser login.

---

## ▶️ Running the Deployment

### Option 1: Double-Click (Easiest)
```
Windows: Double-click DEPLOY.cmd
```

### Option 2: Command Line
```bash
python deploy_heroku.py
```

### Option 3: From Git Bash/PowerShell
```bash
./deploy_heroku.py
```

---

## 📊 Deployment Output Example

```
══════════════════════════════════════════════════════════════════════
🚀 SKILLMATCH AUTOMATED DEPLOYMENT TO HEROKU
══════════════════════════════════════════════════════════════════════

[10:23:45] INFO: 📋 Checking prerequisites...
[10:23:46] SUCCESS: ✅ git installed
[10:23:47] SUCCESS: ✅ node installed
[10:23:48] SUCCESS: ✅ npm installed
[10:23:49] SUCCESS: ✅ python installed
[10:23:50] SUCCESS: ✅ heroku installed

[10:23:51] INFO: 🔑 Checking Heroku authentication...
[10:23:52] SUCCESS: ✅ Logged in as: your-email@heroku.com

[10:23:53] INFO: 🔐 Generating production secrets...
[10:23:54] SUCCESS: ✅ Secrets generated

[10:23:55] INFO: 🎨 Building React frontend for production...
[10:24:15] SUCCESS: ✅ React app built successfully

[10:24:16] INFO: 📦 Setting up Git repository...
[10:24:18] SUCCESS: ✅ Git repository ready

[10:24:19] INFO: ☁️  Creating Heroku app...
[10:24:25] SUCCESS: ✅ Heroku app created: https://skillmatch-20231203-102425.herokuapp.com

[10:24:26] INFO: 🔐 Configuring Heroku environment variables...
[10:24:35] SUCCESS: ✅ Environment variables configured

[10:24:36] INFO: 📤 Deploying to Heroku...
[10:25:45] SUCCESS: ✅ Code deployed to Heroku

[10:25:46] INFO: 🗄️  Initializing production database...
[10:25:52] SUCCESS: ✅ Database initialized

╔════════════════════════════════════════════════════════════════════╗
║                   SKILLMATCH LIVE ON HEROKU                        ║
╠════════════════════════════════════════════════════════════════════╣
║                                                                    ║
║  🌐 Website URL:                                                   ║
║     https://skillmatch-20231203-102425.herokuapp.com              ║
║                                                                    ║
║  📱 Mobile Ready:     Yes                                           ║
║  🔒 HTTPS:            Enabled                                       ║
║  🗄️  Database:         ClearDB MySQL                                ║
║  ⚡ Runtime:           Python 3.11 + Node.js                        ║
║  📊 Monitoring:        Ready (view with: heroku logs --tail)        ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝
```

---

## 🌐 After Deployment

### Access Your Website

Your live website URL will be displayed at the end of deployment:

```
https://skillmatch-XXXXXXXXX.herokuapp.com
```

Open it in your browser to access the app!

### Update Email Settings (Important)

The deployment uses placeholder SMTP settings. Update with your Gmail:

```bash
heroku config:set SMTP_USER="your-email@gmail.com" \
  SMTP_PASS="your-16-char-app-password" \
  -a skillmatch-XXXXXXXXX
```

[How to get Gmail App Password](https://support.google.com/accounts/answer/185833)

### View Logs

Monitor your app in real-time:

```bash
heroku logs --tail -a skillmatch-XXXXXXXXX
```

### Manage Your App

Open Heroku dashboard:

```bash
heroku open -a skillmatch-XXXXXXXXX
```

---

## 🆘 Troubleshooting

### Problem: "heroku: command not found"
**Solution:** Install Heroku CLI (see requirements above)

### Problem: "Not logged into Heroku"
**Solution:** The script will prompt you. Just follow the browser login.

### Problem: "Python not found"
**Solution:** Install Python 3.8+ from https://www.python.org/downloads/

### Problem: "npm: command not found"
**Solution:** Install Node.js from https://nodejs.org/

### Problem: Deployment hangs
**Solution:** Press Ctrl+C and try again. Check internet connection.

### Problem: App crashes after deployment
**Solution:** 
```bash
# Check logs
heroku logs --tail -a skillmatch-XXXXXXXXX

# Restart app
heroku restart -a skillmatch-XXXXXXXXX
```

### Problem: Database errors
**Solution:**
```bash
# Reset database
heroku addons:destroy cleardb -a skillmatch-XXXXXXXXX
heroku addons:create cleardb:ignite -a skillmatch-XXXXXXXXX
heroku run python backend/seed.py -a skillmatch-XXXXXXXXX
```

---

## 📁 Files Included

```
.
├── deploy_heroku.py           ← Main deployment script
├── DEPLOY.cmd                 ← Windows wrapper (double-click to deploy!)
├── deploy.sh                  ← Mac/Linux wrapper
├── Procfile                   ← Heroku configuration
├── runtime.txt                ← Python version
├── app.json                   ← One-click deploy config
├── backend/
│   ├── requirements.txt        ← Python dependencies
│   ├── config_production.py    ← Production config
│   └── app.py                 ← Flask app
├── frontend/
│   ├── package.json           ← Node dependencies
│   └── src/                   ← React app
└── DEPLOYMENT_AUTOMATION.md   ← This file
```

---

## 💰 Cost

**Free Tier:**
- Dyno: FREE (with 30-min sleep)
- Database: FREE (100MB limit, ignite plan)
- Total: **$0/month**

**Production Tier (Recommended):**
- Dyno: $7/month (Eco)
- Database: $9/month (Spark MySQL)
- Total: **~$16/month**

---

## 🔒 Security Notes

1. **Secrets are auto-generated** and stored on Heroku (not in code)
2. **No credentials in git** (check .gitignore)
3. **HTTPS enabled by default** on Heroku
4. **Database password** auto-generated and secure

---

## ✅ What Gets Deployed

✅ Complete Flask backend with all APIs
✅ Optimized React frontend build
✅ MySQL database with full schema
✅ All dependencies and configurations
✅ HTTPS/SSL certificates
✅ Environment variables and secrets
✅ Database initializations and seed data

---

## 📞 Need Help?

1. **Check logs:**
   ```bash
   heroku logs --tail
   ```

2. **Common issues:** See Troubleshooting section above

3. **Heroku docs:** https://devcenter.heroku.com

4. **Re-run deployment:** Just run `DEPLOY.cmd` again

---

## 🎉 You're Done!

Your SkillMatch application is now live on Heroku! 

**Next steps:**
1. Test the website
2. Create test accounts
3. Test all features
4. Update email settings
5. Monitor logs

---

**Happy Deploying! 🚀**
