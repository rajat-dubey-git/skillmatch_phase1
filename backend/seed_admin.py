"""
Seed script to create admin user for testing
"""

from app import app, db
from models import User, AdminProfile

def seed_admin():
    with app.app_context():
        # Check if admin already exists
        admin = User.query.filter_by(email='admin@skillmatch.com', role='admin').first()
        
        if admin:
            print("✓ Admin user already exists!")
            print(f"  Email: admin@skillmatch.com")
            print(f"  Password: Admin@123")
            return
        
        # Create admin user
        admin_user = User(
            email='admin@skillmatch.com',
            role='admin'
        )
        admin_user.set_password('Admin@123')
        db.session.add(admin_user)
        db.session.commit()
        
        # Create admin profile
        admin_profile = AdminProfile(
            user_id=admin_user.id,
            full_name='System Administrator',
            phone='+91-9999999999',
            department='Administration'
        )
        db.session.add(admin_profile)
        db.session.commit()
        
        print("✅ Admin user created successfully!")
        print("  Email: admin@skillmatch.com")
        print("  Password: Admin@123")
        print("  Full Name: System Administrator")

if __name__ == '__main__':
    seed_admin()
