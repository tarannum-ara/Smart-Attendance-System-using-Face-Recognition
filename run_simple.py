import os
import sys
import traceback
import sqlite3
from tkinter import Tk, messagebox

def ensure_directories_exist():
    """Ensure required directories exist"""
    try:
        if not os.path.exists('db'):
            os.makedirs('db')
            print("Created 'db' directory")
        
        if not os.path.exists('Req_Images'):
            os.makedirs('Req_Images')
            print("Created 'Req_Images' directory")
            
        return True
    except Exception as e:
        print(f"Error creating directories: {str(e)}")
        traceback.print_exc()
        return False

def setup_sqlite_database():
    """Create SQLite database and tables"""
    try:
        # Create SQLite database
        db_path = os.path.join('db', 'face_recognizer.db')
        print(f"Connecting to SQLite database at {db_path}")
        
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Create student table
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
        
        # Commit changes and close connection
        conn.commit()
        cursor.close()
        conn.close()
        
        # Set database type
        with open('db_config.txt', 'w') as f:
            f.write('sqlite')
            
        print("SQLite database setup completed successfully")
        return True
    except Exception as e:
        print(f"Error setting up SQLite database: {str(e)}")
        traceback.print_exc()
        return False

def main():
    try:
        print("\n===== Face Recognition System Launcher =====\n")
        
        # Ensure directories exist
        if not ensure_directories_exist():
            messagebox.showerror("Error", "Failed to create required directories")
            return
        
        # Setup database
        if not setup_sqlite_database():
            messagebox.showerror("Error", "Failed to setup SQLite database")
            return
        
        print("Importing main module...")
        try:
            from main import Face_Recognition_System
        except ImportError as e:
            print(f"Failed to import main module: {str(e)}")
            traceback.print_exc()
            messagebox.showerror("Import Error", f"Failed to import main module: {str(e)}")
            return
            
        print("Launching application...")
        root = Tk()
        print("Created Tk root")
        
        try:
            app = Face_Recognition_System(root)
            print("Face Recognition System initialized")
            root.mainloop()
        except Exception as e:
            print(f"Error initializing application: {str(e)}")
            traceback.print_exc()
            messagebox.showerror("Application Error", f"Application initialization failed: {str(e)}")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        traceback.print_exc()
        messagebox.showerror("Error", f"Unexpected error: {str(e)}")

if __name__ == "__main__":
    main() 