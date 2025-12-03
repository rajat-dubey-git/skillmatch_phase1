import mysql.connector
import os
from config import Config

def update_tables():
    conn = None
    cursor = None
    
    try:
        # Connect to MySQL server
        print("Connecting to MySQL server...")
        conn = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            port=int(Config.DB_PORT),
            database=Config.DB_NAME
        )
        
        cursor = conn.cursor(buffered=True)
        
        # Add new columns to recruiter_profiles if they don't exist
        print("Adding new columns to recruiter_profiles table...")
        
        # Check if columns exist
        cursor.execute("SHOW COLUMNS FROM recruiter_profiles")
        existing_columns = [column[0] for column in cursor.fetchall()]
        
        # Add company_size if it doesn't exist
        if 'company_size' not in existing_columns:
            print("Adding company_size column...")
            cursor.execute("""
                ALTER TABLE recruiter_profiles
                ADD COLUMN company_size VARCHAR(50) NULL
            """)
        
        # Add industry if it doesn't exist
        if 'industry' not in existing_columns:
            print("Adding industry column...")
            cursor.execute("""
                ALTER TABLE recruiter_profiles
                ADD COLUMN industry VARCHAR(100) NULL
            """)
        
        # Add website if it doesn't exist
        if 'website' not in existing_columns:
            print("Adding website column...")
            cursor.execute("""
                ALTER TABLE recruiter_profiles
                ADD COLUMN website VARCHAR(255) NULL
            """)
        
        # Commit the changes
        conn.commit()
        print("Database updates completed successfully!")
        
    except mysql.connector.Error as err:
        print(f"MySQL Error: {str(err)}")
        if conn:
            conn.rollback()
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        if conn:
            conn.rollback()
    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()
            print("MySQL connection closed.")

if __name__ == "__main__":
    update_tables()