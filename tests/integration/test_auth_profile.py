import requests
import os

BASE = os.environ.get('BASE_URL', 'http://127.0.0.1:5000')


def test_login_and_profile_flow():
    # Login with the localstudent user created earlier
    resp = requests.post(f'{BASE}/api/login', json={'email': 'localstudent@example.com', 'password': 'Student@123'})
    assert resp.status_code == 200, resp.text
    data = resp.json()
    assert 'access_token' in data
    token = data['access_token']

    headers = {'Authorization': f'Bearer {token}'}

    # Fetch profile
    r = requests.get(f'{BASE}/api/student/profile', headers=headers)
    assert r.status_code == 200, r.text
    profile = r.json()
    assert profile.get('full_name') is not None

    # Update profile
    upd = {'full_name': 'Integration Student', 'cgpa': 9.0}
    r2 = requests.put(f'{BASE}/api/student/profile', json=upd, headers=headers)
    assert r2.status_code == 200, r2.text

    # Verify update
    r3 = requests.get(f'{BASE}/api/student/profile', headers=headers)
    assert r3.status_code == 200, r3.text
    p2 = r3.json()
    assert p2.get('full_name') == 'Integration Student'
