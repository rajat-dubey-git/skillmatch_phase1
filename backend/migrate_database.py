"""
Database migration script to add email_id column to recruiter_profiles 
and create admin_profiles table
"""

from app import app, db
from models import RecruiterProfile, AdminProfile, User
from sqlalchemy import text

def migrate():
    with app.app_context():
        # Check if email_id column exists in recruiter_profiles
        inspector = db.inspect(db.engine)
        recruiter_columns = [col['name'] for col in inspector.get_columns('recruiter_profiles')]
        
        if 'email_id' not in recruiter_columns:
            print("Adding email_id column to recruiter_profiles table...")
            db.session.execute(text('ALTER TABLE recruiter_profiles ADD COLUMN email_id VARCHAR(120)'))
            db.session.commit()
            print("✓ email_id column added to recruiter_profiles")
        else:
            print("✓ email_id column already exists in recruiter_profiles")
        
        # Check if admin_profiles table exists
        tables = inspector.get_table_names()
        if 'admin_profiles' not in tables:
            print("Creating admin_profiles table...")
            db.create_all()
            print("✓ admin_profiles table created")
        else:
            print("✓ admin_profiles table already exists")
        
        # Populate email_id for existing recruiters if not set
        print("Populating email_id for existing recruiters...")
        recruiters = RecruiterProfile.query.all()
        for recruiter in recruiters:
            if not recruiter.email_id and recruiter.user:
                recruiter.email_id = recruiter.user.email
                db.session.add(recruiter)
        db.session.commit()
        print(f"✓ Updated {len(recruiters)} recruiter profiles with email_id")
        
        print("\n✅ Migration completed successfully!")

if __name__ == '__main__':
    migrate()
