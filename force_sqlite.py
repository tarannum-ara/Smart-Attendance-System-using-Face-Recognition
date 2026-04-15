import os
import sys
import sqlite3
from tkinter import Tk, messagebox
from main import Face_Recognition_System

def setup_sqlite():
    """Set up SQLite database"""
    try:
        print("Setting up SQLite database...")
        # Create directory for database if it doesn't exist
        if not os.path.exists('db'):
            os.makedirs('db')
            print("Created 'db' directory")
        
        # Save SQLite as database type
        with open('db_config.txt', 'w') as f:
            f.write('sqlite')
        print("Configured app to use SQLite")
        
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
        print("Table 'student' created or already exists")
        
        # Commit the transaction
        conn.commit()
        print("Database setup completed successfully!")
        
        # Close the connection
        cursor.close()
        conn.close()
        print("SQLite connection closed")
        return True
        
    except Exception as e:
        print(f"Error setting up SQLite database: {str(e)}")
        messagebox.showerror("Error", f"Database Error: {str(e)}")
        return False

def main():
    try:
        # Set up SQLite database
        if not setup_sqlite():
            print("Failed to set up SQLite database")
            return
        
        # Launch the application
        print("Starting Face Recognition System with SQLite database...")
        root = Tk()
        app = Face_Recognition_System(root)
        root.mainloop()
    except Exception as e:
        print(f"Error running application: {str(e)}")
        messagebox.showerror("Error", f"Application Error: {str(e)}")

if __name__ == "__main__":
    main() 