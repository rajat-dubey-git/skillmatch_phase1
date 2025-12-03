# ✅ Resume Upload - Quick Test Guide

## What Was Fixed

The resume upload feature wasn't working because the backend's JWT user authentication had a fallback issue. This has been fixed with better error handling.

---

## How to Test

### **Test 1: Upload PDF Resume**

1. **Go to:** http://localhost:3000
2. **Login** with student credentials
3. **Click Profile Tab** in Student Dashboard
4. **Scroll to "Edit Profile" section**
5. **Click "Choose File"** button
6. **Select a PDF file** from your computer
7. **Click "Upload Resume"** button
8. **Expected Result:**
   - ✅ Green success notification appears
   - ✅ Detected skills shown (e.g., "Detected skills: Python, React, SQL")
   - ✅ Profile tab shows resume filename with "View Resume" link
   - ✅ Clicking "View Resume" opens PDF in new tab

---

### **Test 2: Upload DOCX Resume**

1. **Repeat Test 1** but select a .docx file
2. **Expected Result:**
   - ✅ Same success as Test 1
   - ✅ Skills extracted from Word document
   - ✅ Can view and download resume

---

### **Test 3: Upload TXT Resume**

1. **Repeat Test 1** but select a .txt file
2. **Expected Result:**
   - ✅ Same success as Test 1
   - ✅ Skills extracted from text file

---

### **Test 4: Persistence After Refresh**

1. **Upload a resume** (Test 1-3)
2. **Refresh browser** (Ctrl+R)
3. **Go back to Profile Tab**
4. **Expected Result:**
   - ✅ Resume filename still visible
   - ✅ "View Resume" link still works
   - ✅ Proves file was saved to database

---

### **Test 5: Error Handling - Invalid File Type**

1. **Try to upload .jpg or .png image**
2. **Expected Result:**
   - ❌ Red error notification
   - ✅ Message: "File type not supported. Please upload PDF, DOCX, or TXT files."

---

### **Test 6: Error Handling - Empty File**

1. **Click "Upload Resume"** without selecting a file
2. **Expected Result:**
   - ❌ Orange warning notification
   - ✅ Message: "Please select a file to upload"

---

## Skill Detection

When you upload a resume, the backend automatically detects skills using NLP. 

**Supported Skills Examples:**
- Programming: Python, Java, C++, JavaScript, React, Node.js, SQL
- Frameworks: Django, Flask, Spring, Laravel, Express
- Databases: MySQL, PostgreSQL, MongoDB, Redis
- Tools: Git, Docker, AWS, Azure, Kubernetes

**Detected skills are:**
- ✅ Shown in notification after upload
- ✅ Merged with manually added skills
- ✅ Used for job matching algorithm
- ✅ Displayed in student profile

---

## File Viewing

### **From Student Dashboard:**
1. Go to Profile tab
2. See "Resume" section
3. See filename with "View Resume" link
4. Click link to download/view

### **From Recruiter Dashboard:**
1. Go to job applicants
2. See candidate list
3. Click "View Resume" in applications modal
4. Resume opens in new tab

---

## Supported File Formats

| Format | Extensions | Size Limit | Notes |
|--------|-----------|-----------|-------|
| PDF | .pdf | 10MB | Most compatible |
| Word | .docx | 10MB | Requires docx support |
| Text | .txt | 5MB | Plain text resume |

---

## Browser Console Debugging

If upload fails, check browser console (F12):

**Expected Success Response:**
```json
{
  "message": "Resume uploaded and processed successfully",
  "skills": ["Python", "React", "SQL"],
  "resume_url": "resume_user_5_1701500123_resume.pdf"
}
```

**Common Error Responses:**
```json
{"error": "Access denied"}           // Not logged in as student
{"error": "No file part"}            // No file selected
{"error": "File type not supported"} // Wrong file type
{"error": "Failed to parse resume"}  // File corrupted
```

---

## If Upload Still Fails

### **Check 1: Are you logged in?**
- Must be logged in as STUDENT (not recruiter/admin)
- Check top-right corner shows your email

### **Check 2: Is file size okay?**
- Files should be < 10MB
- Supported formats only: PDF, DOCX, TXT

### **Check 3: Backend Running?**
- Verify backend at http://localhost:5000
- Check terminal for Flask server message: "Running on http://127.0.0.1:5000"

### **Check 4: Browser Cache**
- Hard refresh: Ctrl+Shift+R (clears cache)
- Close browser tab and reopen http://localhost:3000

### **Check 5: Browser Console**
- Press F12 to open Developer Tools
- Click "Console" tab
- Look for red error messages
- Take screenshot and share error

---

## Backend Logs

If you see errors, check the **Flask backend terminal** for detailed logs:

```
Error in upload_resume: [detailed error message here]
```

This will show exactly what went wrong.

---

## Quick Checklist

Before testing, verify:

- [ ] Backend running (port 5000)
- [ ] Frontend running (port 3000)
- [ ] Logged in as student
- [ ] Have a PDF/DOCX/TXT file ready
- [ ] File size < 10MB
- [ ] Browser JavaScript enabled (F12 Console)

---

## After Successful Upload

✅ Resume will be available for:
1. **You (Student)**
   - Can view your resume
   - Skills used for job matching
   - Shown in your profile

2. **Recruiters**
   - Can view your resume in applications
   - See your skills match score
   - Can download for their records

3. **Admin**
   - Can see statistics on skill trends
   - Can view analytics on uploaded resumes

---

## Next Steps After Upload

1. **Recommended Jobs Tab** - See matched jobs based on uploaded resume skills
2. **Apply Now** - Apply to jobs (button becomes "✓ Applied" after clicking)
3. **Applications Tab** - Track your applications and their status

---

**Status:** ✅ Resume Upload Fixed and Ready to Test  
**Servers:** Backend ✅ | Frontend ✅  
**Date:** December 2, 2025
