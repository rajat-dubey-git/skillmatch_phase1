# 🚀 **DEPLOY SKILLMATCH TO RENDER (FREE)**

## **Complete Step-by-Step Guide**

Render is **completely free** with no credit card required. Perfect for testing and demos!

---

## **Step 1: Create GitHub Repository**

### 1.1 Create GitHub Account (If you don't have one)
- Go to: https://github.com/signup
- Sign up for free
- Verify email

### 1.2 Create Repository on GitHub

1. Go to: https://github.com/new
2. Repository name: `skillmatch-phase1`
3. Description: "AI-powered job matching platform"
4. Choose: **Public** (required for free Render deployment)
5. Click **Create repository**

### 1.3 Push Your Code to GitHub

Run these commands in your project folder:

```bash
git remote add origin https://github.com/YOUR_USERNAME/skillmatch-phase1.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

---

## **Step 2: Create Render Account**

1. Go to: https://render.com
2. Click **"Get Started"** (Free)
3. Sign up with GitHub (easiest option)
4. Click **"Continue with GitHub"**
5. Authorize Render to access your GitHub

---

## **Step 3: Deploy Backend API**

### 3.1 Create Web Service

1. Dashboard → Click **"+ New"**
2. Select **"Web Service"**
3. Connect your GitHub repository:
   - Search for: `skillmatch-phase1`
   - Click **"Connect"**

### 3.2 Configure Backend Service

| Field | Value |
|-------|-------|
| **Name** | `skillmatch-api` |
| **Environment** | `Python 3` |
| **Build Command** | `pip install -r backend/requirements.txt` |
| **Start Command** | `gunicorn -w 4 -b 0.0.0.0:$PORT --timeout 120 backend.app:app` |
| **Free Plan** | Yes (select it) |

### 3.3 Add Environment Variables

Click **"Advanced"** → Add these variables:

```
FLASK_ENV=production
DEBUG=False
DATABASE_URL=sqlite:///skillmatch.db
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-key-here
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASS=your-app-password
```

### 3.4 Deploy

Click **"Create Web Service"**

Wait 3-5 minutes for deployment to complete.

**Your API URL will be:** `https://skillmatch-api.onrender.com`

---

## **Step 4: Deploy Frontend**

### 4.1 Create Static Site

1. Dashboard → Click **"+ New"**
2. Select **"Static Site"**
3. Connect same GitHub repo
4. Configure:

| Field | Value |
|-------|-------|
| **Name** | `skillmatch-frontend` |
| **Build Command** | `cd frontend && npm install && npm run build` |
| **Publish Directory** | `frontend/build` |
| **Free Plan** | Yes |

### 4.2 Add Environment Variables

Before deploying, add:

```
REACT_APP_API_URL=https://skillmatch-api.onrender.com
REACT_APP_ENV=production
```

### 4.3 Deploy

Click **"Create Static Site"**

Wait 2-3 minutes for build and deployment.

**Your Website URL will be:** `https://skillmatch-frontend.onrender.com`

---

## **Step 5: Update API URL in Frontend**

After backend is deployed, update frontend API endpoint:

1. In your repo, edit `frontend/src/contexts/AuthContext.js`
2. Change `localhost:5000` to `https://skillmatch-api.onrender.com`
3. Commit and push:
   ```bash
   git add .
   git commit -m "Update API URL for production"
   git push origin main
   ```

Render will auto-redeploy frontend.

---

## **Step 6: Test Your Live Application**

### Test Backend API

```bash
curl https://skillmatch-api.onrender.com/api/health
```

Should return: `{"status": "ok"}`

### Test Frontend

Open in browser: `https://skillmatch-frontend.onrender.com`

Should see your app!

---

## **🌐 Your Live URLs**

After deployment:

| Component | URL |
|-----------|-----|
| **Frontend** | `https://skillmatch-frontend.onrender.com` |
| **Backend API** | `https://skillmatch-api.onrender.com` |
| **Database** | SQLite (free, local) |

---

## **📝 Important Notes**

### Cold Start
- First request after inactivity (15+ min) takes 30+ seconds
- Subsequent requests are fast
- This is normal for free tier

### Database
- Uses SQLite (local file database)
- Data persists but limited by disk space
- Upgrade to PostgreSQL if needed (paid)

### Limits (Free Tier)
- 750 hours/month (enough for continuous use)
- 50MB disk space
- No custom domain (use subdomain)

---

## **🚀 Troubleshooting**

### Problem: Build fails
**Solution:** Check build logs in Render dashboard
- Dashboard → Your service → Logs
- Look for error messages

### Problem: API not responding
**Solution:** 
```bash
# Check logs
https://dashboard.render.com → Your service → Logs

# Restart service
Click "Manual Deploy" → "Deploy latest commit"
```

### Problem: Frontend can't connect to API
**Solution:**
- Check CORS in `backend/app.py`
- Ensure REACT_APP_API_URL is set correctly
- Verify backend is running (check logs)

### Problem: Database errors
**Solution:**
- SQLite is created automatically
- Check `instance/` folder
- If corrupted, can reset in Render dashboard

---

## **📊 Monitoring**

### View Logs

Dashboard → Your service → Logs

### Monitor Performance

- Response times shown on dashboard
- Memory/CPU usage displayed
- Traffic analytics available

### Set Up Alerts (Optional)

Dashboard → Settings → Alerts

---

## **💰 Cost**

**Free Tier (What you're using):**
- $0/month
- 750 hours/month (plenty!)
- SQLite database included
- Automatic SSL/HTTPS

**Upgrade Options (Optional):**
- Starter: $7/month (always running)
- PostgreSQL: $7/month (bigger database)

---

## **✅ Deployment Checklist**

- [ ] GitHub account created
- [ ] Code pushed to GitHub repo
- [ ] Render account created
- [ ] Backend deployed (API running)
- [ ] Frontend deployed (website visible)
- [ ] API URL updated in frontend code
- [ ] Tested backend API endpoint
- [ ] Tested website in browser
- [ ] Can login and use app
- [ ] Emails configured (if needed)

---

## **🎉 Success!**

Your SkillMatch app is now **LIVE** and accessible from any device!

**Share your link:** `https://skillmatch-frontend.onrender.com`

---

## **Next Steps**

1. **Test thoroughly** on different devices
2. **Update SMTP settings** for email notifications
3. **Monitor logs** for any errors
4. **Upgrade database** if needed (PostgreSQL)
5. **Custom domain** (optional, paid feature)

---

## **📞 Need Help?**

- **Render Docs:** https://render.com/docs
- **Common Issues:** https://render.com/docs/deploy-node
- **Support:** https://render.com/support

---

**Your app is live! Congratulations! 🎉**
