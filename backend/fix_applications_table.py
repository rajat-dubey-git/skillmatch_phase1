import os
import sys
from dotenv import load_dotenv
import MySQLdb

load_dotenv()

# Database connection
db_host = os.environ.get('DB_HOST', 'localhost')
db_user = os.environ.get('DB_USER', 'root')
db_password = os.environ.get('DB_PASSWORD', '')
db_name = os.environ.get('DB_NAME', 'skillmatch_db')

try:
    conn = MySQLdb.connect(
        host=db_host,
        user=db_user,
        passwd=db_password,
        db=db_name
    )
    cursor = conn.cursor()
    
    print("🔍 Checking applications table structure...")
    
    # Check current structure
    cursor.execute("DESCRIBE applications;")
    columns = cursor.fetchall()
    print("\nCurrent applications table structure:")
    for col in columns:
        print(f"  - {col[0]}: {col[1]}")
    
    # Modify the status column to VARCHAR(50) if it's too small
    print("\n✏️ Modifying status column to VARCHAR(50)...")
    cursor.execute("ALTER TABLE applications MODIFY COLUMN status VARCHAR(50) DEFAULT 'applied';")
    conn.commit()
    print("✅ Status column modified successfully!")
    
    # Verify the change
    print("\n🔍 Verifying changes...")
    cursor.execute("DESCRIBE applications;")
    columns = cursor.fetchall()
    print("\nUpdated applications table structure:")
    for col in columns:
        print(f"  - {col[0]}: {col[1]}")
    
    cursor.close()
    conn.close()
    
    print("\n✅ Migration completed successfully!")
    
except MySQLdb.Error as e:
    print(f"❌ Database error: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)
