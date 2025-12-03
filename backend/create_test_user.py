from app import app, db
from models import User, StudentProfile

with app.app_context():
    db.create_all()
    email = 'testuser@example.com'
    if User.query.filter_by(email=email).first():
        print('Test user already exists')
    else:
        user = User(email=email, role='student')
        user.set_password('Test@123')
        db.session.add(user)
        db.session.commit()
        profile = StudentProfile(user_id=user.id, full_name='Test User', phone='9999999999', university='Test University', course='CS', year_of_study='3', cgpa=8.5, skills='Python,React', projects='Proj1', certifications='Cert1')
        db.session.add(profile)
        db.session.commit()
        print('Created test user:', email, 'password: Test@123')
