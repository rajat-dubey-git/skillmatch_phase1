#!/usr/bin/env python
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))

from app import app, db
from models import Application
from sqlalchemy import text

with app.app_context():
    print("🔍 Checking applications table...")
    
    try:
        # Get a sample application to see current data
        app_record = Application.query.first()
        
        # Check column info
        from sqlalchemy import inspect
        mapper = inspect(Application)
        
        print("\nApplication model columns:")
        for col in mapper.columns:
            print(f"  - {col.name}: {col.type} (nullable: {col.nullable}, default: {col.default})")
        
        # Try to alter the table directly using raw SQL
        print("\n✏️ Modifying applications table...")
        
        try:
            db.session.execute(text("ALTER TABLE applications MODIFY COLUMN status VARCHAR(50) DEFAULT 'applied';"))
            db.session.commit()
            print("✅ Status column modified!")
        except Exception as e:
            print(f"⚠️ Modification attempt: {e}")
            db.session.rollback()
            
            # Try alternative: increase column size if it's CHAR or too small
            try:
                db.session.execute(text("ALTER TABLE applications CHANGE COLUMN status status VARCHAR(50) DEFAULT 'applied';"))
                db.session.commit()
                print("✅ Status column changed successfully!")
            except Exception as e2:
                print(f"⚠️ Second attempt: {e2}")
                db.session.rollback()
                
                # Try simplest form
                try:
                    db.session.execute(text("ALTER TABLE applications MODIFY status VARCHAR(50);"))
                    db.session.commit()
                    print("✅ Status column size increased!")
                except Exception as e3:
                    print(f"❌ Error: {e3}")
                    db.session.rollback()
        
        # Verify
        print("\n🔍 Verifying structure...")
        result = db.session.execute(text("DESCRIBE applications;"))
        print("\nApplications table structure:")
        for row in result:
            print(f"  {row}")
        
        print("\n✅ Migration completed!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
