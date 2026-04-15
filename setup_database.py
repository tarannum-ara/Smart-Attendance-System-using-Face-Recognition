import mysql.connector
import sqlite3
import sys
import traceback
import os

def setup_mysql_database():
    """Try to set up a MySQL database"""
    try:
        print("Attempting to connect to MySQL server...")
        # Connect to MySQL server
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root"
        )
        
        if conn.is_connected():
            print("Connected to MySQL server successfully!")
            
            # Create cursor
            cursor = conn.cursor()
            
            # Create database if it doesn't exist
            cursor.execute("CREATE DATABASE IF NOT EXISTS face_recognizer")
            print("Database 'face_recognizer' created or already exists")
            
            # Use the database
            cursor.execute("USE face_recognizer")
            
            # Create table if it doesn't exist
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS student (
                id INT AUTO_INCREMENT PRIMARY KEY,
                DEP VARCHAR(45),
                COURSE VARCHAR(45),
                YEAR VARCHAR(45),
                SEMESTER VARCHAR(45),
                STD_ID VARCHAR(45) UNIQUE,
                STD_NAME VARCHAR(45),
                DIVI VARCHAR(45),
                ROLL VARCHAR(45),
                GENDER VARCHAR(45),
                DOB VARCHAR(45),
                EMAIL VARCHAR(45),
                PHONE VARCHAR(45),
                ADDRESS VARCHAR(100),
                FACULTY VARCHAR(45),
                PHOTO_SAMPLE_STATUS VARCHAR(45)
            )
            """)
            print("Table 'student' created or already exists")
            
            conn.commit()
            print("Database setup completed successfully!")
            
            cursor.close()
            conn.close()
            print("MySQL connection closed")
            return True, "mysql"
            
    except mysql.connector.Error as err:
        print(f"MySQL Error: {err}")
        print(f"Error code: {err.errno if hasattr(err, 'errno') else 'Unknown'}")
        print(f"SQL State: {err.sqlstate if hasattr(err, 'sqlstate') else 'Unknown'}")
        print("Make sure MySQL is running and accessible via MySQL Workbench")
        print("Check your MySQL username and password are correct")
        print(traceback.format_exc())
        return False, None
    except Exception as e:
        print(f"General Error: {str(e)}")
        print(traceback.format_exc())
        return False, None

def setup_sqlite_database():
    """Set up a SQLite database as fallback"""
    try:
        print("Setting up SQLite database as fallback...")
        # Create directory for database if it doesn't exist
        if not os.path.exists('db'):
            os.makedirs('db')
            print("Created 'db' directory")
        
        # Connect to SQLite database (it will be created if it doesn't exist)
        db_path = os.path.join('db', 'face_recognizer.db')
        conn = sqlite3.connect(db_path)
        print(f"Connected to SQLite database at {db_path}")
        
        # Create cursor
        cursor = conn.cursor()
        
        # Create table if it doesn't exist
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            DEP TEXT,
            COURSE TEXT,
            YEAR TEXT,
            SEMESTER TEXT,
            STD_ID TEXT UNIQUE,
            STD_NAME TEXT,
            DIVI TEXT,
            ROLL TEXT,
            GENDER TEXT,
            DOB TEXT,
            EMAIL TEXT,
            PHONE TEXT,
            ADDRESS TEXT,
            FACULTY TEXT,
            PHOTO_SAMPLE_STATUS TEXT
        )
        """)
        print("Table 'student' created or already exists in SQLite")
        
        # Commit the transaction
        conn.commit()
        print("SQLite database setup completed successfully!")
        
        # Close the connection
        cursor.close()
        conn.close()
        print("SQLite connection closed")
        return True, "sqlite"
        
    except sqlite3.Error as err:
        print(f"SQLite Error: {err}")
        print(traceback.format_exc())
        return False, None
    except Exception as e:
        print(f"General Error: {str(e)}")
        print(traceback.format_exc())
        return False, None

def setup_database():
    """Set up database, attempting MySQL first and falling back to SQLite if needed"""
    print("Attempting to set up database...")
    
    # First try MySQL
    success, db_type = setup_mysql_database()
    if success:
        print(f"Successfully set up {db_type} database")
        # Create a file to store the database type
        with open('db_config.txt', 'w') as f:
            f.write(db_type)
        return True
    
    # If MySQL fails, try SQLite
    print("\nMySQL setup failed. Falling back to SQLite...")
    success, db_type = setup_sqlite_database()
    if success:
        print(f"Successfully set up {db_type} database as fallback")
        # Create a file to store the database type
        with open('db_config.txt', 'w') as f:
            f.write(db_type)
        return True
    
    # If both fail, return failure
    print("Both MySQL and SQLite setup failed. Cannot continue.")
    return False

def get_db_type():
    """Read the database type from config file"""
    try:
        if os.path.exists('db_config.txt'):
            with open('db_config.txt', 'r') as f:
                return f.read().strip()
        return None
    except:
        return None

if __name__ == "__main__":
    if setup_database():
        db_type = get_db_type()
        print(f"Database setup successful! Using {db_type} database.")
        sys.exit(0)
    else:
        print("Database setup failed!")
        sys.exit(1) 