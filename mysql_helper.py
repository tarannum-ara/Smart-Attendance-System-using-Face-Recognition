import traceback
import mysql.connector
import os
import sys
from tkinter import messagebox

# MySQL configuration - MODIFY THESE TO MATCH YOUR MYSQL SERVER
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root',
    'database': 'face_recognizer'
}

def test_mysql_connection(show_success_message=False):
    """Test the MySQL connection and return True if successful"""
    try:
        print(f"Testing MySQL connection with: {MYSQL_CONFIG}")
        print("Make sure MySQL is installed and running!")
        print("For Windows: Check Services (services.msc) to ensure MySQL is running")
        
        # First try to connect to the server without specifying a database
        server_config = MYSQL_CONFIG.copy()
        if 'database' in server_config:
            del server_config['database']
            
        print("\nConnecting to MySQL server...")
        
        # Import here to allow the script to run even if mysql-connector is not installed
        try:
            import mysql.connector
        except ImportError:
            print("ERROR: mysql-connector-python is not installed!")
            print("Please install it with: pip install mysql-connector-python")
            return False
            
        try:
            conn = mysql.connector.connect(**server_config)
        except mysql.connector.Error as err:
            # Provide specific guidance for common errors
            if hasattr(err, 'errno'):
                if err.errno == 1045:  # Access denied
                    print("\n=== ACCESS DENIED ERROR ===")
                    print("MySQL rejected your username/password combination.")
                    print(f"You tried to connect as user '{MYSQL_CONFIG['user']}' with the configured password.")
                    print("\nPOSSIBLE SOLUTIONS:")
                    print("1. Verify your MySQL credentials in mysql_helper.py")
                    print("2. Try connecting with MySQL Workbench to confirm credentials")
                    print("3. Reset your MySQL root password if necessary")
                    print("   - Windows: https://dev.mysql.com/doc/mysql-windows-excerpt/8.0/en/resetting-permissions-windows.html")
                    print("   - Other: https://dev.mysql.com/doc/refman/8.0/en/resetting-permissions.html")
                elif err.errno == 2003:  # Can't connect
                    print("\n=== CONNECTION REFUSED ERROR ===")
                    print("Cannot connect to MySQL server. The server might not be running or is inaccessible.")
                    print("\nPOSSIBLE SOLUTIONS:")
                    print("1. Ensure MySQL service is running:")
                    print("   - Windows: Check Services (services.msc) and start MySQL if stopped")
                    print("   - macOS/Linux: Run 'sudo service mysql start' or 'sudo systemctl start mysql'")
                    print("2. Check if the MySQL port (default 3306) is open and not blocked by firewall")
                    print("3. Verify the host is correct (usually 'localhost' for local installations)")
                else:
                    print(f"\n=== MySQL ERROR #{err.errno} ===")
                    print(f"Error message: {str(err)}")
            else:
                print(f"\n=== GENERAL MySQL ERROR ===")
                print(f"Error message: {str(err)}")
                
            import traceback
            print("\nTechnical Details:")
            traceback.print_exc()
            return False
            
        # If we get here, we successfully connected to the server
        if conn.is_connected():
            print("✓ Successfully connected to MySQL server!")
            
            # Get server info
            db_info = conn.get_server_info()
            print(f"MySQL Server version: {db_info}")
            
            # Create cursor
            cursor = conn.cursor()
            
            # Check if our database exists
            print(f"\nChecking if database '{MYSQL_CONFIG['database']}' exists...")
            try:
                cursor.execute("SHOW DATABASES LIKE %s", (MYSQL_CONFIG['database'],))
                result = cursor.fetchone()
                
                if not result:
                    print(f"Database '{MYSQL_CONFIG['database']}' does not exist, creating it...")
                    cursor.execute(f"CREATE DATABASE {MYSQL_CONFIG['database']}")
                    print(f"Created database {MYSQL_CONFIG['database']}")
                else:
                    print(f"✓ Database '{MYSQL_CONFIG['database']}' exists!")
                
                # Use the database
                print(f"Switching to database '{MYSQL_CONFIG['database']}'...")
                cursor.execute(f"USE {MYSQL_CONFIG['database']}")
                
                # Check if the student table exists
                print("Checking if 'student' table exists...")
                cursor.execute("SHOW TABLES LIKE 'student'")
                if not cursor.fetchone():
                    print("'student' table does not exist, creating it...")
                    cursor.execute("""
                    CREATE TABLE student (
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
                    print("Created 'student' table!")
                else:
                    print("✓ 'student' table exists!")
                
                # Close connection
                cursor.close()
                conn.close()
                print("MySQL connection closed")
                
                if show_success_message:
                    import tkinter as tk
                    from tkinter import messagebox
                    root = tk.Tk()
                    root.withdraw()  # Hide the root window
                    messagebox.showinfo("MySQL Connection", "Successfully connected to MySQL database!")
                    root.destroy()
                    
                print("\n=== SUCCESS ===")
                print("MySQL connection, database, and table setup successful!")
                print("You can now run the application with 'python run_mysql_app.py'")
                    
                return True
                
            except mysql.connector.Error as err:
                print(f"\n=== DATABASE SETUP ERROR ===")
                print(f"Error: {str(err)}")
                import traceback
                traceback.print_exc()
                return False
        else:
            print("✗ Failed to connect to MySQL server despite successful connection creation.")
            return False
            
    except Exception as e:
        print(f"\n=== UNEXPECTED ERROR ===")
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def get_mysql_connection():
    """Get a MySQL connection object"""
    try:
        import mysql.connector
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        return conn
    except Exception as e:
        print(f"Error getting MySQL connection: {str(e)}")
        return None

def save_mysql_config():
    """Save the MySQL configuration to be used by the application"""
    with open('db_config.txt', 'w') as f:
        f.write('mysql')
    return True

if __name__ == "__main__":
    # When run directly, test the MySQL connection
    if test_mysql_connection(show_success_message=True):
        print("MySQL connection test passed!")
        save_mysql_config()
        print("MySQL configuration saved. You can now run the application with 'python run_app.py'")
    else:
        print("\nMySQL connection test failed. Please fix the issues above and try again.")
        sys.exit(1) 