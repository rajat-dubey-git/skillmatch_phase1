# SkillMatch Deployment Guide - Unified Domain

## 🎯 What's Included
✅ **Single unified domain** - NO separate frontend/backend URLs
✅ **Flask serves React** from the same domain (e.g., `https://skillmatch-app.onrender.com`)
✅ **All API calls** use relative URLs (automatically adapts)
✅ **Production-ready** - Optimized React build + Gunicorn server
✅ **FREE deployment** - Completely free on Render

---

## 📋 Pre-Deployment Checklist

- [x] All components updated to use relative API URLs
- [x] React app built and optimized
- [x] Code pushed to GitHub
- [x] Flask configured to serve React
- [x] Environment variables configured

---

## 🚀 Deployment Steps to Render

### Step 1: Connect GitHub Repository
1. Go to https://render.com
2. Click **"New +"** → **"Web Service"**
3. Select **"Connect a repository"**
4. Find and select: `skillmatch_phase1`
5. Click **"Connect"**

### Step 2: Configure the Web Service

**Name:** `skillmatch-app` (or any name you like)

**Environment:** Select `Python` from dropdown

**Build Command:**
```bash
cd frontend && npm install && npm run build && cd .. && pip install -r backend/requirements.txt
```

**Start Command:**
```bash
cd backend && gunicorn --workers 2 --worker-class sync --timeout 30 --bind 0.0.0.0:$PORT app:app
```

**Plan:** Select `Free` (no credit card needed!)

**Region:** `US (Ohio)` or your preferred region

### Step 3: Add Environment Variables

Click **"Add Environment Variable"** and add these:

| Key | Value |
|-----|-------|
| `FLASK_ENV` | `production` |
| `PYTHONUNBUFFERED` | `1` |
| `SECRET_KEY` | (any random string) |
| `JWT_SECRET_KEY` | (any random string) |

*Note: If you need a database, Render provides free MySQL. Click "Add MySQL" from the dashboard.*

### Step 4: Deploy
1. Click **"Deploy Web Service"**
2. Wait for build to complete (usually 5-10 minutes)
3. Once "Live" appears, your app is ready! 🎉

---

## 🌐 Your Live URL

Once deployed, you'll get a URL like:
```
https://skillmatch-app.onrender.com
```

✅ **Frontend works** at this URL
✅ **API works** at `https://skillmatch-app.onrender.com/api/...`
✅ **Everything on ONE domain**

---

## 🔄 How It Works

### Frontend to Backend Communication
- **Frontend** (React) is built and served by **Backend** (Flask) at `/`
- **All API calls** automatically use relative URLs (`/api/...`)
- In production, browser requests go to same domain as frontend
- Flask routes `/api/*` to Python backend
- Flask routes `/` and other paths to React (for SPA routing)

### File Structure on Render
```
/
├── backend/          ← Flask app
├── frontend/build/   ← React production build
└── [Other files]
```

Flask serves:
- `/` → Returns `frontend/build/index.html` (React app)
- `/api/*` → Python backend routes
- `/static/*` → React optimized JS/CSS bundles
- `/uploads/*` → User uploaded files

---

## ✅ Verification

After deployment, verify everything works:

1. **Frontend loads:** `https://skillmatch-app.onrender.com`
2. **Login works:** Try login/register
3. **API works:** Open browser console, check Network tab
4. **Database connected:** Try creating a job posting or applying

---

## 🐛 Troubleshooting

### Build fails?
- Check **Build Logs** in Render dashboard
- Common issue: Missing dependencies
- Solution: Run `npm install` locally first

### API returns 404?
- Check if Flask routes are working
- Verify `API_BASE_URL` in `frontend/src/api.js`
- Should be `/api` not `http://...`

### Database connection error?
- Verify `DATABASE_URL` environment variable is set
- For Render MySQL, use connection string from dashboard
- Check format: `mysql://user:password@host:port/db`

---

## 📱 Database Setup (If Needed)

Render offers free MySQL/PostgreSQL. To add:

1. In Render dashboard, click **"New +"** → **"MySQL"** or **"PostgreSQL"**
2. Create new database
3. Copy the **connection string**
4. Add as `DATABASE_URL` environment variable in Web Service

The app will automatically create tables on first run.

---

## 🔒 Security Notes

- Change `SECRET_KEY` and `JWT_SECRET_KEY` to random strings
- Use strong database passwords
- Enable HTTPS (Render does this automatically ✅)
- Restrict CORS to your domain if needed

---

## 📊 Monitoring

Once deployed, use Render dashboard to:
- View live logs
- Monitor CPU/Memory usage
- Restart service if needed
- Check uptime

---

## ✨ That's It!

Your SkillMatch app is now **LIVE on ONE unified domain!** 🚀

**Share your link:** `https://skillmatch-app.onrender.com`

Need help? Check deployment logs in Render dashboard!
