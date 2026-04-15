import os
import sys
import subprocess
import tkinter as tk
from tkinter import messagebox

def run_app():
    """Run the main application with MySQL database"""
    subprocess.Popen([sys.executable, "run_mysql_app.py"])

def configure_mysql():
    """Configure MySQL connection"""
    subprocess.Popen([sys.executable, "configure_mysql.py"])

def check_mysql_config():
    """Check if MySQL is configured"""
    if os.path.exists('mysql_config.txt') and os.path.exists('db_config.txt'):
        with open('db_config.txt', 'r') as f:
            db_type = f.read().strip()
        
        if db_type == 'mysql':
            return True
    
    return False

def main():
    """Main function to launch the application"""
    try:
        print("Face Recognition System Launcher")
        print("===============================")
        
        # Check if MySQL is configured
        if check_mysql_config():
            # MySQL is configured, run the app
            run_app()
        else:
            # MySQL is not configured, show setup options
            root = tk.Tk()
            root.withdraw()
            
            response = messagebox.askquestion("MySQL Setup Required",
                "MySQL database is required for this application to work correctly.\n\n" +
                "Would you like to set up MySQL now?")
            
            if response == 'yes':
                # Run MySQL configuration
                configure_mysql()
            else:
                messagebox.showinfo("Information", 
                    "Without MySQL, the application cannot run.\n" +
                    "Please run this launcher again when you're ready to set up MySQL.")
                
    except Exception as e:
        print(f"Error launching application: {str(e)}")
        messagebox.showerror("Error", f"Error launching application: {str(e)}")

if __name__ == "__main__":
    main() 