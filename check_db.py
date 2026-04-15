import sqlite3
import os
import sys

def check_database():
    """Check the database schema and content"""
    try:
        # Try to find the database file
        db_paths = ["db/face_recognizer.db", "face_recognizer.db", "./db/face_recognizer.db"]
        db_path = None
        
        for path in db_paths:
            if os.path.exists(path):
                db_path = path
                print(f"Found database at: {path}")
                break
        
        if not db_path:
            print("ERROR: Could not find database file")
            return
            
        # Connect to database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # List all tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        print("\nTables in database:")
        for table in tables:
            print(f"- {table[0]}")
            
        # Check student table schema
        try:
            cursor.execute("PRAGMA table_info(student)")
            columns = cursor.fetchall()
            print("\nStudent table schema:")
            for column in columns:
                print(f"- {column[1]} ({column[2]})")
        except Exception as e:
            print(f"Error getting student table schema: {e}")
            
        # Try to find ID 25344 in student table
        try:
            cursor.execute("SELECT * FROM student WHERE STD_ID='25344' OR STD_ID=25344")
            result = cursor.fetchone()
            if result:
                print(f"\nFound student with ID 25344: {result}")
            else:
                print("\nNo student found with ID 25344 in student table")
                
                # Try alternative column name
                cursor.execute("SELECT * FROM student WHERE student_id=25344")
                result = cursor.fetchone()
                if result:
                    print(f"Found student with student_id=25344: {result}")
                else:
                    print("No student found with student_id=25344 in student table")
                    
        except Exception as e:
            print(f"Error searching for student: {e}")
            
        # Print all students
        try:
            cursor.execute("SELECT * FROM student LIMIT 10")
            students = cursor.fetchall()
            print("\nSample students in database:")
            for student in students:
                print(f"- {student}")
        except Exception as e:
            print(f"Error listing students: {e}")
            
        conn.close()
        
    except Exception as e:
        print(f"Database error: {e}")
        
if __name__ == "__main__":
    check_database() 