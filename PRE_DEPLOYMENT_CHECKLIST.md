# 📋 Pre-Deployment Checklist - SkillMatch

Complete this checklist before deploying to production.

## 🔐 Security Checklist

- [ ] Changed `SECRET_KEY` in `backend/config.py` from default value
- [ ] Changed `JWT_SECRET_KEY` in `backend/config.py` from default value
- [ ] Database credentials updated (not using default 'skillmatch_user' / '12345')
- [ ] `.env` file is in `.gitignore` (never commit secrets)
- [ ] `.env.production` file exists with placeholder values
- [ ] All API keys/passwords removed from code
- [ ] CORS settings configured for production domain only
- [ ] DEBUG mode is set to `False` in production config
- [ ] SQL injection protections in place (using parameterized queries)
- [ ] HTTPS enabled on all endpoints
- [ ] Session cookies have SECURE and HTTPONLY flags set
- [ ] JWT tokens have appropriate expiration times
- [ ] Password hashing verified in models (bcrypt)

## 📦 Code Quality Checklist

- [ ] No `console.log()` or `print()` debug statements in production code
- [ ] No hardcoded URLs (use environment variables)
- [ ] No `localhost` references in frontend code
- [ ] Backend follows PEP 8 style guide
- [ ] Frontend uses consistent naming conventions
- [ ] All imports resolved (no missing modules)
- [ ] No unused imports or variables
- [ ] Error handling implemented for all endpoints
- [ ] Input validation on all forms
- [ ] File upload validation (size, type, virus scan if possible)

## 🗄️ Database Checklist

- [ ] Database migrations applied successfully
- [ ] All tables created with correct schema
- [ ] Indexes added for frequently queried fields
- [ ] Foreign key constraints in place
- [ ] Default values set appropriately
- [ ] No test data in production database
- [ ] Backup strategy planned
- [ ] Database user has appropriate permissions (not root)
- [ ] Connection pooling configured
- [ ] Database timeout settings reasonable

## 🚀 Backend Checklist

- [ ] `backend/requirements.txt` updated with all dependencies
- [ ] Production dependencies added (gunicorn, PyMySQL)
- [ ] `Procfile` created for Heroku deployment
- [ ] `runtime.txt` specifies Python version (3.11.7)
- [ ] `app.json` configured for one-click deployment
- [ ] Environment variable names match `config_production.py`
- [ ] Error logging configured
- [ ] Health check endpoint working (`/api/health`)
- [ ] Database connection pooling working
- [ ] File upload directory has write permissions
- [ ] CSRF protection if applicable
- [ ] Rate limiting configured for sensitive endpoints
- [ ] API documentation complete

## 🎨 Frontend Checklist

- [ ] Build created with `npm run build`
- [ ] Build directory includes all assets
- [ ] `frontend/build` in `.gitignore`
- [ ] API URLs updated to production endpoints
- [ ] `.env.production` configured with correct API URL
- [ ] No API calls to localhost
- [ ] Images optimized for web
- [ ] CSS minified/bundled
- [ ] JavaScript minified/bundled
- [ ] Service worker configured (if using)
- [ ] Favicon configured
- [ ] Meta tags for SEO added
- [ ] Mobile responsiveness tested
- [ ] Browser compatibility checked

## 📧 Email Configuration Checklist

- [ ] SMTP provider selected (Gmail, SendGrid, etc.)
- [ ] SMTP credentials obtained
- [ ] SMTP credentials stored in environment variables
- [ ] Email templates configured
- [ ] Test email sent successfully
- [ ] Email verification working
- [ ] Password reset email working
- [ ] Notification emails working
- [ ] From address branded appropriately
- [ ] Email unsubscribe links included

## ☁️ Heroku Configuration Checklist

- [ ] Heroku account created
- [ ] Heroku CLI installed and logged in
- [ ] Git repository initialized and committed
- [ ] `Procfile` specifies correct start command
- [ ] `runtime.txt` matches local Python version
- [ ] App name reserved on Heroku
- [ ] All environment variables set in Heroku config
- [ ] Database addon (ClearDB) provisioned
- [ ] Database credentials in `DATABASE_URL`
- [ ] Buildpacks configured (Python, Node)
- [ ] Release command configured for migrations

## 🧪 Testing Checklist

- [ ] Manual testing on local environment complete
- [ ] All user flows tested:
  - [ ] Registration
  - [ ] Login
  - [ ] Resume upload
  - [ ] Job search
  - [ ] Job application
  - [ ] User profile update
  - [ ] Admin dashboard
  - [ ] Recruiter dashboard
  - [ ] Notifications
  - [ ] Logout
- [ ] Error scenarios tested:
  - [ ] Invalid login credentials
  - [ ] Duplicate email registration
  - [ ] File upload errors
  - [ ] Network errors
  - [ ] Database errors
- [ ] Performance tested:
  - [ ] Page load times acceptable
  - [ ] API response times acceptable
  - [ ] Database query optimization done
- [ ] Security tested:
  - [ ] SQL injection attempts
  - [ ] XSS injection attempts
  - [ ] CSRF protection verified
  - [ ] Authorization properly enforced

## 📊 Monitoring Checklist

- [ ] Error tracking configured (Sentry, Rollbar, etc.)
- [ ] Application monitoring configured (New Relic, DataDog, etc.)
- [ ] Log aggregation configured (Papertrail, Loggly, etc.)
- [ ] Database monitoring configured
- [ ] Performance monitoring in place
- [ ] Alerts configured for errors/downtime
- [ ] Dashboard created for monitoring
- [ ] Uptime monitoring configured

## 📚 Documentation Checklist

- [ ] README.md updated with production instructions
- [ ] API documentation complete
- [ ] Environment variables documented
- [ ] Deployment procedures documented
- [ ] Rollback procedures documented
- [ ] Troubleshooting guide created
- [ ] Architecture diagram created
- [ ] Database schema documented

## 🔄 Deployment Process Checklist

- [ ] Code committed to git with descriptive message
- [ ] Code reviewed (if team environment)
- [ ] Tests passing (if CI/CD configured)
- [ ] All dependencies installed successfully
- [ ] Docker image built successfully (if using Docker)
- [ ] Deployment script tested locally
- [ ] Backup of current production taken (if updating)
- [ ] Maintenance window scheduled if needed
- [ ] Rollback plan documented
- [ ] Post-deployment testing plan ready

## ✅ Post-Deployment Checklist

- [ ] App deployed successfully
- [ ] No errors in deployment logs
- [ ] Health check endpoint responds
- [ ] Website loads in browser
- [ ] HTTPS certificate valid
- [ ] SSL/TLS configured correctly
- [ ] Redirects working (http → https)
- [ ] All pages accessible
- [ ] API endpoints responding
- [ ] Database connections working
- [ ] Emails sending successfully
- [ ] Authentication working
- [ ] All features functional on production
- [ ] Performance metrics acceptable
- [ ] Monitoring/alerts active
- [ ] Team notified of successful deployment

## 🚨 Emergency Procedures Checklist

- [ ] Rollback plan documented and tested
- [ ] Hotfix process documented
- [ ] Escalation contacts identified
- [ ] Incident response procedures documented
- [ ] Communication template for outages prepared
- [ ] Database backup/restore procedures tested
- [ ] Disaster recovery plan created

## 📝 Sign-Off

- **Deployment Date**: _______________
- **Deployed By**: _______________
- **Reviewed By**: _______________
- **Issues Found**: _______________
- **Resolution**: _______________
- **Go-Live Time**: _______________
- **Monitoring Started**: _______________

---

## Notes

Use this space for any additional notes or observations:

```
_________________________________________________________________
_________________________________________________________________
_________________________________________________________________
_________________________________________________________________
```

---

## References

- [Heroku Deployment Guide](./HEROKU_DEPLOYMENT.md)
- [Production Configuration](./backend/config_production.py)
- [Environment Variables](./.env.production)
- [Deployment Script](./deploy.cmd) or [Deployment Script (Unix)](./deploy.sh)

---

**Do not proceed with deployment until all checkboxes are marked!** ✅
