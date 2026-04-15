import os
import sys
import traceback
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

try:
    import mysql.connector
except ImportError:
    print("MySQL Connector for Python not found!")
    print("Installing mysql-connector-python...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "mysql-connector-python"])
    import mysql.connector

def test_connection(host, user, password, test_window=None):
    """Test MySQL connection with provided credentials"""
    try:
        print(f"Testing connection to MySQL with: host={host}, user={user}")
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password
        )
        
        if conn.is_connected():
            print("Successfully connected to MySQL server!")
            server_info = conn.get_server_info()
            print(f"MySQL Server version: {server_info}")
            
            # Create cursor
            cursor = conn.cursor()
            
            # Create database if not exists
            cursor.execute("CREATE DATABASE IF NOT EXISTS face_recognizer")
            print("Database 'face_recognizer' created or already exists")
            
            # Use database
            cursor.execute("USE face_recognizer")
            
            # Create student table if not exists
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
            
            # Close connection
            cursor.close()
            conn.close()
            print("MySQL connection closed")
            
            # Save config
            save_mysql_config(host, user, password)
            
            if test_window:
                messagebox.showinfo("Success", "Successfully connected to MySQL and set up the database!")
                test_window.destroy()
            return True
            
        else:
            print("Connection created but not connected (unusual)")
            if test_window:
                messagebox.showerror("Error", "Connection created but not connected (unusual)")
            return False
            
    except mysql.connector.Error as err:
        print(f"MySQL Error: {err}")
        if test_window:
            messagebox.showerror("MySQL Error", f"Error: {str(err)}")
        return False
    except Exception as e:
        print(f"General Error: {str(e)}")
        traceback.print_exc()
        if test_window:
            messagebox.showerror("Error", f"General Error: {str(e)}")
        return False

def save_mysql_config(host, user, password):
    """Save MySQL configuration to files"""
    # Save connection info
    with open('mysql_config.txt', 'w') as f:
        f.write(f"{host}\n{user}\n{password}")
    
    # Save database type
    with open('db_config.txt', 'w') as f:
        f.write('mysql')
    
    # Update mysql_helper.py
    update_mysql_helper(host, user, password)
    
    print("MySQL configuration saved")

def update_mysql_helper(host, user, password):
    """Update the mysql_helper.py file with new credentials"""
    try:
        with open('mysql_helper.py', 'r') as f:
            content = f.read()
        
        # Replace the MYSQL_CONFIG dictionary
        import re
        pattern = r"MYSQL_CONFIG\s*=\s*\{[^}]*\}"
        replacement = f"""MYSQL_CONFIG = {{
    'host': '{host}',
    'user': '{user}',
    'password': '{password}',
    'database': 'face_recognizer'
}}"""
        new_content = re.sub(pattern, replacement, content)
        
        with open('mysql_helper.py', 'w') as f:
            f.write(new_content)
            
        print("Updated mysql_helper.py with new credentials")
    except Exception as e:
        print(f"Error updating mysql_helper.py: {str(e)}")

def create_config_window():
    """Create GUI window to get MySQL credentials"""
    window = tk.Tk()
    window.title("MySQL Configuration")
    window.geometry("500x350")
    window.resizable(False, False)
    
    # Center the window
    window.update_idletasks()
    width = window.winfo_width()
    height = window.winfo_height()
    x = (window.winfo_screenwidth() // 2) - (width // 2)
    y = (window.winfo_screenheight() // 2) - (height // 2)
    window.geometry(f'+{x}+{y}')
    
    # Main frame
    main_frame = ttk.Frame(window, padding=20)
    main_frame.pack(fill=tk.BOTH, expand=True)
    
    # Title
    ttk.Label(main_frame, text="MySQL Connection Setup", font=("Arial", 16, "bold")).pack(pady=10)
    
    # Instructions
    ttk.Label(main_frame, text="Enter your MySQL credentials to configure the application:").pack(pady=10, anchor="w")
    
    # Host frame
    host_frame = ttk.Frame(main_frame)
    host_frame.pack(fill=tk.X, pady=5)
    ttk.Label(host_frame, text="Host:", width=12).pack(side=tk.LEFT)
    host_var = tk.StringVar(value="localhost")
    host_entry = ttk.Entry(host_frame, textvariable=host_var, width=30)
    host_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    # Username frame
    user_frame = ttk.Frame(main_frame)
    user_frame.pack(fill=tk.X, pady=5)
    ttk.Label(user_frame, text="Username:", width=12).pack(side=tk.LEFT)
    user_var = tk.StringVar(value="root")
    user_entry = ttk.Entry(user_frame, textvariable=user_var, width=30)
    user_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    # Password frame
    pass_frame = ttk.Frame(main_frame)
    pass_frame.pack(fill=tk.X, pady=5)
    ttk.Label(pass_frame, text="Password:", width=12).pack(side=tk.LEFT)
    pass_var = tk.StringVar()
    pass_entry = ttk.Entry(pass_frame, textvariable=pass_var, show="*", width=30)
    pass_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    # Note
    note_text = "Note: These credentials will be used to connect to your\nMySQL server and create the face_recognizer database."
    ttk.Label(main_frame, text=note_text, foreground="gray").pack(pady=10)
    
    # Buttons frame
    btn_frame = ttk.Frame(main_frame)
    btn_frame.pack(fill=tk.X, pady=10)
    
    def on_test():
        host = host_var.get().strip()
        user = user_var.get().strip()
        password = pass_var.get().strip()
        
        if not host or not user:
            messagebox.showerror("Error", "Host and Username are required!")
            return
        
        # Test connection
        if test_connection(host, user, password, window):
            messagebox.showinfo("Success", 
                "MySQL connection successful! The application is now configured to use your MySQL server.")
            window.destroy()
            
            # Ask if user wants to run the application now
            if messagebox.askyesno("Run Application", "Do you want to run the application now?"):
                import subprocess
                subprocess.Popen([sys.executable, "run_mysql_app.py"])
    
    ttk.Button(btn_frame, text="Test & Save", command=on_test).pack(side=tk.RIGHT, padx=5)
    ttk.Button(btn_frame, text="Cancel", command=window.destroy).pack(side=tk.RIGHT, padx=5)
    
    # Set focus to password field if username is already filled
    if user_var.get():
        pass_entry.focus()
    else:
        user_entry.focus()
    
    window.mainloop()

def main():
    try:
        print("MySQL Configuration Utility")
        print("==========================")
        
        # Check if MySQL credentials exist already
        if os.path.exists('mysql_config.txt'):
            with open('mysql_config.txt', 'r') as f:
                lines = f.readlines()
                if len(lines) >= 3:
                    host = lines[0].strip()
                    user = lines[1].strip()
                    password = lines[2].strip()
                    
                    # Ask if user wants to use existing credentials
                    root = tk.Tk()
                    root.withdraw()  # Hide the root window
                    use_existing = messagebox.askyesno("Existing Configuration",
                        f"Existing MySQL configuration found:\nHost: {host}\nUser: {user}\n\nUse this configuration?")
                    
                    if use_existing:
                        if test_connection(host, user, password):
                            messagebox.showinfo("Success", 
                                "Connected to MySQL with existing credentials! Ready to run the application.")
                            
                            # Ask if user wants to run the application now
                            if messagebox.askyesno("Run Application", "Do you want to run the application now?"):
                                import subprocess
                                subprocess.Popen([sys.executable, "run_mysql_app.py"])
                            return
                        else:
                            messagebox.showerror("Error", 
                                "Could not connect with existing credentials. Please enter new credentials.")
        
        # Show configuration window
        create_config_window()
        
    except Exception as e:
        print(f"Error: {str(e)}")
        traceback.print_exc()
        messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    main() 