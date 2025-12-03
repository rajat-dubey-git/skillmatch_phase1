# 🚀 QUICK START - Deploy SkillMatch in 3 Steps

## ✅ Status Check

Your system has:
- ✅ Git installed
- ✅ Node.js installed  
- ✅ npm installed
- ✅ Python installed
- ⚠️ Heroku CLI had issues installing

## 🎯 TWO Deployment Options

### Option 1: WITHOUT Heroku CLI (Easiest!)  ⭐ RECOMMENDED

**No Heroku CLI needed!** Use Heroku API instead:

1. Get API token: https://dashboard.heroku.com/account/applications/authorizations
2. Run: `DEPLOY_NO_CLI.cmd`
3. Paste your token when prompted
4. Done! ✅

📖 [Full Guide →](./DEPLOY_NO_CLI_GUIDE.md)

**Time: ~10-15 minutes**

---

### Option 2: WITH Heroku CLI (Traditional)

If you want to install Heroku CLI:

1. Download: https://devcenter.heroku.com/articles/heroku-cli
2. Install and restart command prompt
3. Run: `DEPLOY.cmd`

**Time: ~20 minutes (includes CLI install)**

---

## ⚡ Recommended: Option 1 (No CLI)

**Why?**
- ✅ No installation issues
- ✅ Works immediately
- ✅ Same result
- ✅ Faster deployment

---

## 🚀 Deploy NOW (Option 1)

### Step 1: Get API Token (2 min)

Go here: https://dashboard.heroku.com/account/applications/authorizations

Click "Create authorization" → Copy token → Done!

### Step 2: Run Deployment (10 min)

```bash
Double-click: DEPLOY_NO_CLI.cmd
```

**That's it!** 🎉

---

## 📋 Pre-Deployment Checklist

- [ ] Heroku account created (free at https://www.heroku.com)
- [ ] API token copied
- [ ] Python installed and working
- [ ] Internet connection stable
- [ ] You're in the skillmath-phase1 folder

---

## 🌐 After Deployment

You'll see:

```
🌐 Website URL:
   https://skillmatch-XXXXX.herokuapp.com
```

**Open it in your browser - your app is LIVE!** 🎉

---

## 🔑 Important After Deployment

### Update Email Settings

To enable email notifications:

```bash
heroku config:set SMTP_USER="your-email@gmail.com" SMTP_PASS="your-app-password" -a skillmatch-XXXXX
```

[Get Gmail App Password →](https://support.google.com/accounts/answer/185833)

---

## 🆘 Troubleshooting

**Problem: "Invalid token"**
→ Get a new token from Heroku dashboard

**Problem: "Python error"**
→ Install Python 3.8+ from https://www.python.org

**Problem: "App already exists"**
→ Delete old app on Heroku dashboard, try again

---

## 📁 Key Files

| File | Purpose |
|------|---------|
| **`DEPLOY_NO_CLI.cmd`** | One-click deployment ⭐ |
| **`deploy_heroku_api.py`** | Main deployment script |
| **`DEPLOY_NO_CLI_GUIDE.md`** | Detailed guide |
| **`DEPLOY.cmd`** | Alternative (needs Heroku CLI) |
| **`deploy_heroku.py`** | Alternative script |

---

## 🎯 Next Steps

1. **Get Heroku API token** (2 min)
   → https://dashboard.heroku.com/account/applications/authorizations

2. **Create Heroku account** (if not done)
   → https://www.heroku.com

3. **Run deployment** (10 min)
   → Double-click: `DEPLOY_NO_CLI.cmd`

4. **Get live URL** 🎉
   → Open website and test!

---

## ⏰ Timeline

| Step | Duration |
|------|----------|
| Get API token | 2 min |
| Create Heroku account | 2 min (if needed) |
| Run deployment | 10 min |
| **TOTAL** | **~15 min** |

---

## 💡 Pro Tips

✅ Keep command prompt open during deployment
✅ Save your API token somewhere safe
✅ Don't close browser when Heroku page opens
✅ First deploy takes longest (sets up server)

---

**Ready to go live?** 🚀

👉 **Get your API token**: https://dashboard.heroku.com/account/applications/authorizations

👉 **Run**: `DEPLOY_NO_CLI.cmd`

---

**Questions?** Check the troubleshooting section above!

---

## 🎯 3-Step Deployment Process

### Step 1: Install Heroku CLI (5 minutes)

**Option A: Automatic Installation**
```bash
Double-click: INSTALL_HEROKU.cmd
```

**Option B: Manual Installation**

Download from: https://devcenter.heroku.com/articles/heroku-cli

Or use npm:
```bash
npm install -g heroku
```

**After installing:** Restart your command prompt

### Step 2: Create Free Heroku Account (2 minutes)

Go to: https://www.heroku.com

Sign up for free (takes 2 minutes)

### Step 3: Deploy! (10 minutes)

```bash
Double-click: DEPLOY.cmd
```

**That's it!** 🎉

---

## 📋 Pre-Deployment Checklist

- [ ] Heroku CLI installed (`heroku --version` works)
- [ ] Command prompt restarted after installing Heroku CLI
- [ ] Heroku account created
- [ ] Internet connection stable
- [ ] You're in the skillmath-phase1 folder

---

## 🚀 Deploy Now

### Quick Command (Copy & Paste)

```bash
cd "c:\Users\rajat\Documents\3rdSem\Minor Project\skillmath-phase1"
python deploy_heroku.py
```

Or just:
```
Double-click DEPLOY.cmd
```

---

## 📊 What Happens During Deployment

1. **✅ Checks system** - Verifies all tools installed
2. **✅ Builds React** - Optimizes frontend for production  
3. **✅ Setups Git** - Commits your code
4. **✅ Creates Heroku app** - With unique name
5. **✅ Adds database** - ClearDB MySQL
6. **✅ Sets secrets** - Auto-generated security keys
7. **✅ Deploys code** - Uploads to Heroku
8. **✅ Initializes DB** - Creates tables and seed data
9. **✅ Provides URL** - Your live website link!

**Total time: ~5-10 minutes**

---

## 🌐 After Deployment

You'll see:

```
🌐 Website URL:
   https://skillmatch-XXXXX.herokuapp.com
```

**Open it in your browser - your app is LIVE!** 🎉

---

## 🔑 Important After Deployment

### Update Email Settings

To enable email notifications, update Gmail credentials:

```bash
heroku config:set SMTP_USER="your-email@gmail.com" SMTP_PASS="your-app-password" -a skillmatch-XXXXX
```

[Get Gmail App Password →](https://support.google.com/accounts/answer/185833)

### View Live Logs

```bash
heroku logs --tail -a skillmatch-XXXXX
```

---

## 🆘 Troubleshooting

**Problem: "heroku not found"**
→ Run `INSTALL_HEROKU.cmd` and restart command prompt

**Problem: "Heroku login required"**
→ The script will open browser for login (just follow it)

**Problem: npm build fails**
→ Run: `cd frontend && npm install && npm run build`

**Problem: App won't start**
→ Check logs: `heroku logs --tail -a skillmatch-XXXXX`

---

## 📝 Deployment Script Files

- **`DEPLOY.cmd`** - Run this! (Windows wrapper)
- **`deploy_heroku.py`** - Main deployment script
- **`INSTALL_HEROKU.cmd`** - Install Heroku CLI
- **`Procfile`** - Heroku configuration
- **`app.json`** - Heroku app manifest

---

## 🎯 Next Steps

1. **Install Heroku CLI** (if not done)
2. **Create Heroku account** (if not done)
3. **Run DEPLOY.cmd**
4. **Wait 5-10 minutes** for deployment
5. **Get your live URL** 🎉

---

## ⏰ Timeline

| Step | Duration |
|------|----------|
| Install Heroku CLI | 5 min |
| Create Heroku account | 2 min |
| Deploy script runs | 8-10 min |
| **TOTAL** | **~20 min** |

---

## 💡 Pro Tips

✅ Keep command prompt open during deployment
✅ Check internet connection before starting
✅ Don't close browser during Heroku login
✅ Wait for "DEPLOYMENT COMPLETE" message

---

**Ready to go live? 🚀**

👉 **Run: `DEPLOY.cmd`**

(Or: `INSTALL_HEROKU.cmd` first if needed)

---

**Questions?** Check the troubleshooting section above!
