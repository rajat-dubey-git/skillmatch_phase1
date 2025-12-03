# SkillMatch - Testing Guide

## Admin Login Credentials

**Email:** admin@skillmatch.com  
**Password:** Admin@123

### Admin Dashboard Features:
- View total count of Students, Recruiters, Admins, Jobs, and Applications
- Manage all users (activate/deactivate)
- View all job postings
- Monitor applications across the platform
- Analytics with charts showing user distribution

---

## Test Flow - Complete User Journey

### 1. **Admin Dashboard** (Login with admin credentials)
```
Email: admin@skillmatch.com
Password: Admin@123
```

**What You'll See:**
- Statistics cards showing:
  - Total Students
  - Total Recruiters
  - **Total Admins** (newly added)
  - Total Jobs
  - Total Applications
- Charts showing user distribution by role
- User management table
- Job management table
- Application tracking

---

### 2. **Student Flow**

#### Step 1: Register as Student
- Go to http://localhost:3000/register
- Select role: **Student**
- Enter email (must be valid domain: gmail.com, yahoo.com, outlook.com, etc.)
- Enter password (min 8 chars, uppercase, lowercase, number, special char)
- Fill in optional fields:
  - Full Name (required)
  - Phone
  - University
  - Course
  - Year of Study
  - CGPA
  - Skills (comma separated, e.g., "Python, React, SQL")

#### Step 2: Student Dashboard
After login, go to http://localhost:3000/student/dashboard

**Profile Tab:**
- View and edit profile information
- Upload resume (PDF, DOCX, TXT)
- See detected skills from resume
- Resume filename displayed with "View Resume" button

**Recommended Jobs Tab:**
- Browse job recommendations based on your skills
- Match score shows how well your skills match the job
- See matching skills highlighted
- **Click "Apply Now" button**
  - Shows success notification
  - Automatically redirects to **Applications tab**

**Applications Tab (NEW - Auto-redirect after applying):**
- Shows all your applications
- Status badges:
  - 🟡 **Applied** (submitted)
  - 🟢 **Shortlisted** (selected by recruiter)
  - 🔴 **Rejected** (not selected)
- Application date shown
- Company name and job title displayed

---

### 3. **Recruiter Flow**

#### Step 1: Register as Recruiter
- Go to http://localhost:3000/register
- Select role: **Recruiter**
- Enter email (must be valid domain)
- Enter password (min 8 chars, uppercase, lowercase, number, special char)
- Fill in company information:
  - Company Name (required)
  - Phone
  - Company Size
  - Industry
  - Website

#### Step 2: Recruiter Dashboard
After login, go to http://localhost:3000/recruiter/dashboard

**My Job Postings Tab:**
- Post New Job button
- Each job card shows:
  - Job title
  - Job type (Full-time, Part-time, Internship)
  - Location and Salary
  - Required skills
  - Application count
  - Edit, Delete, View Applications buttons

**View Applications Modal (NEW):**
- Click "View Applications (X)" button
- Shows all applicants for the job
- Each application shows:
  - Student name
  - Match score (%)
  - Application status
  - Cover letter (if provided)
  - "View Resume" button (click to download candidate's resume)
  - Shortlist/Reject action buttons
- If **0 applications**: Shows "0 Applications - No applications received yet for this job"

**Analytics Tab:**
- Total Jobs posted
- Total Applications received
- Average Match Rate

---

### 4. **Features Tested**

✅ **Email Validation**
- Valid domains: gmail.com, yahoo.com, outlook.com, hotmail.com, .ac.in, etc.
- Invalid domains rejected with clear message

✅ **Password Requirements**
- Minimum 8 characters
- Must contain uppercase letter
- Must contain lowercase letter
- Must contain number
- Must contain special character (!@#$%^&*)

✅ **Resume Upload & Skills Matching**
- Upload PDF, DOCX, or TXT files
- Skills automatically extracted and added to profile
- Jobs recommended based on extracted skills

✅ **Application Flow**
- Submit application with one click
- Success notification shown
- Auto-redirects to Applications tab
- Status tracking (Applied/Shortlisted/Rejected)

✅ **View Applications Modal**
- Shows "0 Applications" when no applicants
- Shows applicant list with all details when applications exist
- Recruiters can download student resumes
- Update application status (Shortlist/Reject)

✅ **Admin Analytics**
- Real-time counts of all users
- Shows Total Admins (newly added)
- User management capabilities

✅ **Database Features**
- RecruiterProfile now stores email_id
- AdminProfile created and synced
- All tables properly structured

---

## Quick Testing Checklist

- [ ] Login as admin@skillmatch.com / Admin@123
- [ ] View admin dashboard analytics
- [ ] Register as new student with valid email
- [ ] Upload resume to student profile
- [ ] View recommended jobs
- [ ] Click "Apply Now" on a job
- [ ] Verify automatic redirect to Applications tab
- [ ] Verify application shows in Applications list with status
- [ ] Register as recruiter
- [ ] Post a test job
- [ ] Click "View Applications (0)" for job with no applications
- [ ] Verify "0 Applications" message displays

---

## Server Endpoints (For Reference)

**Backend:** http://localhost:5000  
**Frontend:** http://localhost:3000

### Key API Endpoints:
- `POST /api/register` - User registration
- `POST /api/login` - User login
- `GET/PUT /api/student/profile` - Student profile management
- `POST /api/student/resume` - Resume upload
- `GET /api/student/jobs/recommended` - Recommended jobs
- `GET/POST /api/applications` - Application management
- `GET /api/recruiter/jobs/<id>/applications` - View applications for job
- `GET /api/admin/stats` - Admin analytics
- `GET /api/admin/users` - All users management

---

## Troubleshooting

**Issue:** Application still shows alerts instead of redirecting
- **Solution:** Refresh browser (Ctrl+R) to load latest code

**Issue:** Resume upload fails
- **Solution:** Ensure file is PDF, DOCX, or TXT; max size check backend

**Issue:** Admin login not working
- **Solution:** Check credentials: admin@skillmatch.com / Admin@123

**Issue:** Skills not detected from resume
- **Solution:** Resume should contain common skill names (Python, Java, React, etc.)

---

Generated: December 2, 2025  
SkillMatch Job Matching Platform v1.0
