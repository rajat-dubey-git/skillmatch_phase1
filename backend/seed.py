from app import app
from models import db, User

def ensure_admin():
    with app.app_context():
        db.create_all()
        admin = User.query.filter_by(email='admin@gmail.com').first()
        if not admin:
            admin = User(email='admin@gmail.com', role='admin')
            admin.set_password('Admin@123')
            db.session.add(admin)
            db.session.commit()
            print('Admin user created: admin@skillmatch.local / Admin@123')
        else:
            print('Admin user already exists')

if __name__ == '__main__':
    ensure_admin()


