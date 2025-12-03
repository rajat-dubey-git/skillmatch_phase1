# SkillMatch - Phase 1 (local dev)

This project is a small job-student matching webapp (backend Flask + frontend React).

Quick start (Windows cmd)

1. Copy environment example and fill SMTP credentials (optional for OTP delivery):

```
copy .env.example .env
notepad .env
```

Fill SMTP_* settings (Mailtrap recommended for dev). Save and close.

2. Install backend Python deps and start backend:

```
python -m pip install -r backend\requirements.txt
python backend\app.py
```

Backend runs on http://127.0.0.1:5000

3. Install and start frontend (requires Node.js):

```
cd frontend
npm install
npm start
```

Frontend runs on http://localhost:3000

Dev notes
- OTP delivery: configure SMTP (Mailtrap/Ethereal/Gmail). If SMTP is not configured the backend will still create OTPs in the local SQLite DB; you can view latest OTPs with `python backend\list_otps.py` (dev only).
- DB location: `instance/skillmatch.db` is used when running the Flask backend in this repository structure.
- To create a quick local test student account (without OTP):
  - A helper script exists to insert a test account in the instance DB: `python backend\insert_instance_user.py` (creates `localstudent@example.com` / `Student@123`).

What I changed while working on Phase 1 fixes
- Switched OTP flow to email-based and removed dev OTP exposure in frontend.
- Added SMTP logging and `.env.example` with placeholders for Mailtrap/Gmail.
- Small UI polish in `frontend/src/index.css`.
- Added helper scripts: `backend/list_otps.py` and `backend/insert_instance_user.py` to inspect OTPs and insert test users into the instance DB during development.

Next recommended steps
- Configure Mailtrap (or another SMTP) to enable email OTP delivery.
- Add basic unit/integration tests for auth/profile flows.
- Add Alembic migrations if you want to rename OTP column to `contact`.

If you want, I can now:
- Add a small dev-only HTTP endpoint to fetch OTPs (protected by a DEBUG flag), or
- Continue polishing the UI (theme, colors, responsive layout), or
- Add tests and a small CI configuration.

