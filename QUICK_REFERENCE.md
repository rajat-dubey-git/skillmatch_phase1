# Quick Reference - Testing Checklist

## ✅ Apply Button Feature

### What Changed:
```
BEFORE: "Apply Now" button always active, no visual feedback
AFTER:  "Apply Now" → "Applying..." (with spinner) → "✓ Applied" (disabled)
```

### Test Steps:
1. Login as student: http://localhost:3000/login
2. Go to Student Dashboard → Recommended Jobs tab
3. Click any "Apply Now" button
4. **Expected behavior:**
   - See spinner + "Applying..." text (1-2 seconds)
   - Button turns green with "✓ Applied" text
   - Button becomes disabled (cannot click again)
   - Auto-redirects to Applications tab

### Verification:
- Refresh page → button still shows "✓ Applied" (state saved in DB)
- Try clicking again → Nothing happens (disabled)
- Find new job → "Apply Now" is active (blue)

---

## ✅ Power BI Button Feature

### What Changed:
```
BEFORE: Button checked for environment variable, showed error if not set
AFTER:  Button opens Power BI web service at https://app.powerbi.com
```

### Test Steps:
1. Login as admin: http://localhost:3000/login
   - Email: admin@skillmatch.com
   - Password: Admin@123
2. Go to Admin Dashboard → Platform Analytics tab
3. Click "Open Power BI Dashboard" button
4. **Expected behavior:**
   - New browser tab opens
   - Power BI login page appears (https://app.powerbi.com)
   - Sign in with your Microsoft account

### Verification:
- Button opens in new tab (doesn't leave admin dashboard)
- Can see Power BI interface
- Can create dashboards and reports

---

## Server URLs

| Service | URL | Status |
|---------|-----|--------|
| Frontend | http://localhost:3000 | ✅ Running |
| Backend | http://localhost:5000 | ✅ Running |
| Power BI | https://app.powerbi.com | Opens in new tab |

---

## Admin Credentials

```
Email:    admin@skillmatch.com
Password: Admin@123
```

---

## Student Test Account

Create a new account or use existing:
- Any valid email (gmail.com, yahoo.com, outlook.com, etc.)
- Password: Min 8 chars, upper + lower + number + special char
- Role: Student

---

## Recruiter Test Account

Create a new account:
- Any valid email
- Password: Min 8 chars, upper + lower + number + special char
- Role: Recruiter
- Fill in company details

---

## Quick Test Flow

### **Student Testing:**
```
1. Register as student (or login with existing account)
2. Upload resume (PDF/DOCX/TXT)
3. Go to "Recommended Jobs" tab
4. Click "Apply Now"
5. See "✓ Applied" button (disabled)
6. Auto-redirects to "Applications" tab
7. See your application in the list
```

### **Admin Testing:**
```
1. Login as admin (admin@skillmatch.com / Admin@123)
2. Go to Platform Analytics tab
3. Click "Open Power BI Dashboard"
4. See Power BI login page in new tab
5. Login with Microsoft account
6. Can create dashboards
```

### **Recruiter Testing:**
```
1. Login as recruiter (or create new account)
2. Go to "My Job Postings" tab
3. Click on a job's "View Applications (0)" or similar
4. See modal with applicants (or "0 Applications" message)
5. Can download resumes and update status
```

---

## If Something Goes Wrong

### **Apply button not showing "Applied" state:**
- Solution: Hard refresh (Ctrl+Shift+R) to clear browser cache
- Check browser console for errors (F12)

### **Power BI button not opening:**
- Solution: Check browser allows pop-ups for localhost:3000
- Try manually opening https://app.powerbi.com

### **Cannot login:**
- Solution: Check credentials (admin@skillmatch.com / Admin@123)
- Clear localStorage if session issues

### **Servers not running:**
- Solution: Check terminal for errors
- Restart: Close all terminals and run again

---

**Last Updated:** December 2, 2025  
**Status:** ✅ Ready for Testing
