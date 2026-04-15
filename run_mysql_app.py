import os
import sys
import traceback
from tkinter import Tk, messagebox

def main():
    try:
        print("Setting up MySQL database...")
        
        # First, set up MySQL using our helper
        from mysql_helper import test_mysql_connection, save_mysql_config
        
        # Test the MySQL connection
        if not test_mysql_connection():
            print("MySQL connection failed!")
            messagebox.showerror("MySQL Error", 
                "Failed to connect to MySQL. Please check MySQL connection settings in mysql_helper.py")
            sys.exit(1)
        
        # If connection successful, save the MySQL config
        save_mysql_config()
        print("MySQL configuration saved")
        
        # Now import and run the main application
        from main import Face_Recognition_System
        print("Starting Face Recognition System...")
        root = Tk()
        app = Face_Recognition_System(root)
        root.mainloop()
        
    except Exception as e:
        print(f"Error occurred: {str(e)}")
        print("Traceback:")
        traceback.print_exc()
        messagebox.showerror("Error", f"Error occurred: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main() 