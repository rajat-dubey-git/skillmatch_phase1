import sqlite3
import bcrypt
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / 'instance' / 'skillmatch.db'
if not DB.exists():
    print('Instance DB not found at', DB)
    raise SystemExit(1)

con = sqlite3.connect(str(DB))
cur = con.cursor()
email = 'localstudent@example.com'
password = 'Student@123'
# check if exists
cur.execute('SELECT id FROM users WHERE email=?',(email,))
if cur.fetchone():
    print('User already exists in instance DB')
else:
    pw_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    cur.execute('INSERT INTO users (email, password_hash, role, created_at, is_active) VALUES (?,?,?,datetime("now"),1)', (email, pw_hash, 'student'))
    user_id = cur.lastrowid
    cur.execute('INSERT INTO student_profiles (user_id, full_name, phone, university, course, year_of_study, cgpa, skills, projects, certifications, created_at, updated_at) VALUES (?,?,?,?,?,?,?,?,?,?,datetime("now"),datetime("now"))', (user_id, 'Local Student', '9999999999', 'Local Univ', 'CS', '3', 8.2, 'Python,SQL', 'Proj', 'Cert'))
    con.commit()
    print('Inserted user', email, 'password', password)
con.close()
