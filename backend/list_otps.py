import sqlite3
from pathlib import Path
import json

# Try multiple likely DB locations (project root and instance/)
possible = [
    Path(__file__).resolve().parent.parent / 'skillmatch.db',
    Path(__file__).resolve().parent.parent / 'instance' / 'skillmatch.db',
    Path(__file__).resolve().parent / 'instance' / 'skillmatch.db'
]
DB = None
for p in possible:
    if p.exists():
        DB = p
        break

if not DB:
    print('Database not found in expected locations:')
    for p in possible:
        print(' -', p)
    raise SystemExit(1)

con = sqlite3.connect(str(DB))
con.row_factory = sqlite3.Row
cur = con.cursor()
cur.execute("SELECT id, phone, code, purpose, created_at, expires_at, verified FROM otp_codes ORDER BY created_at DESC LIMIT 20")
rows = cur.fetchall()
if not rows:
    print('No OTP records found')
else:
    out = [dict(r) for r in rows]
    print(json.dumps(out, indent=2, default=str))
con.close()
