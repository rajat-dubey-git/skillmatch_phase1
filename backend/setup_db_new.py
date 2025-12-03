import mysql.connector
import os
import sys
from config import Config

def setup_database():
    conn = None
    cursor = None
    
    try:
        # Connect to MySQL server
        print("Connecting to MySQL server...")
        conn = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            port=int(Config.DB_PORT)
        )
        
        cursor = conn.cursor(buffered=True)
        
        # Create database if it doesn't exist
        print(f"Creating database {Config.DB_NAME} if it doesn't exist...")
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.DB_NAME}")
        cursor.execute(f"USE {Config.DB_NAME}")
        
        print("Creating tables...")
        # Users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                email VARCHAR(255) NOT NULL UNIQUE,
                password_hash VARCHAR(255) NOT NULL,
                role ENUM('student', 'recruiter', 'admin') NOT NULL,
                is_active BOOLEAN DEFAULT TRUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            )
        """)
        
        # Student profiles
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS student_profiles (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL UNIQUE,
                full_name VARCHAR(255),
                phone VARCHAR(20),
                university VARCHAR(255),
                course VARCHAR(255),
                year_of_study INT,
                cgpa DECIMAL(4,2),
                skills TEXT,
                projects TEXT,
                certifications TEXT,
                resume_url VARCHAR(255),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)
        
        # Recruiter profiles
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS recruiter_profiles (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL UNIQUE,
                company_name VARCHAR(255),
                phone VARCHAR(20),
                company_size VARCHAR(50),
                industry VARCHAR(100),
                website VARCHAR(255),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)
        
        # Jobs
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INT AUTO_INCREMENT PRIMARY KEY,
                recruiter_id INT NOT NULL,
                title VARCHAR(255) NOT NULL,
                description TEXT,
                required_skills TEXT,
                job_type VARCHAR(50),
                location VARCHAR(255),
                salary_range VARCHAR(100),
                is_active BOOLEAN DEFAULT TRUE,
                application_deadline TIMESTAMP NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (recruiter_id) REFERENCES users(id)
            )
        """)
        
        # Applications
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INT AUTO_INCREMENT PRIMARY KEY,
                student_id INT NOT NULL,
                job_id INT NOT NULL,
                status ENUM('pending', 'reviewing', 'accepted', 'rejected') DEFAULT 'pending',
                cover_letter TEXT,
                applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES users(id),
                FOREIGN KEY (job_id) REFERENCES jobs(id)
            )
        """)
        
        # Create indexes
        print("Creating indexes...")
        try:
            cursor.execute("CREATE INDEX idx_user_email ON users(email)")
        except mysql.connector.Error as e:
            if e.errno != 1061:  # Error code for 'Index already exists'
                raise e
        
        try:
            cursor.execute("CREATE INDEX idx_job_recruiter ON jobs(recruiter_id)")
        except mysql.connector.Error as e:
            if e.errno != 1061:
                raise e
                
        try:
            cursor.execute("CREATE INDEX idx_application_status ON applications(status)")
        except mysql.connector.Error as e:
            if e.errno != 1061:
                raise e
        
        # Commit the changes
        conn.commit()
        print("Database and tables created successfully!")
        
    except mysql.connector.Error as err:
        print(f"MySQL Error: {err}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)
    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()
            print("MySQL connection closed.")

if __name__ == "__main__":
    setup_database()