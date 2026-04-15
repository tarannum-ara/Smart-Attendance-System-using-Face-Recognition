import os
import sys
import webbrowser
from tkinter import Tk, messagebox, Button, Label, Frame

def open_mysql_download():
    webbrowser.open("https://dev.mysql.com/downloads/installer/")

def show_instructions():
    root = Tk()
    root.title("MySQL Installation Instructions")
    root.geometry("700x600")
    
    frame = Frame(root, padx=20, pady=20)
    frame.pack(fill="both", expand=True)
    
    Label(frame, text="MySQL Installation Guide", font=("Arial", 16, "bold")).pack(pady=10)
    
    instructions = """
1. Download MySQL Installer from the website that just opened.

2. Run the MySQL Installer and choose:
   • "Custom" installation type
   • Select "MySQL Server" and "MySQL Workbench" at minimum
   • Click "Next" through the installation screens
   
3. During configuration:
   • Use the default port (3306)
   • Set the root password to "root" (or update the code later)
   • Complete the installation

4. After installation:
   • Open Services (search for "services.msc" in Windows)
   • Make sure "MySQL" service is running
   • If not, right-click and select "Start"

5. Test your MySQL installation by running:
   • Open MySQL Workbench
   • Connect to your local MySQL server
   • If you can connect, MySQL is working properly

6. After MySQL is installed and running:
   • Run "python mysql_helper.py" to test the connection
   • If successful, run "python run_mysql_app.py" to start the application
    """
    
    Label(frame, text=instructions, justify="left", anchor="w").pack(fill="both", expand=True)
    
    download_btn = Button(frame, text="Download MySQL Installer", command=open_mysql_download, bg="blue", fg="white", padx=10, pady=5)
    download_btn.pack(pady=10)
    
    close_btn = Button(frame, text="Close", command=root.destroy, bg="red", fg="white", padx=10, pady=5)
    close_btn.pack(pady=10)
    
    root.mainloop()

if __name__ == "__main__":
    print("=== MySQL Installation Helper ===")
    print("This script will help you install MySQL for the Face Recognition System")
    print("\nOpening MySQL download page and showing installation instructions...")
    
    try:
        # Open MySQL download page
        open_mysql_download()
        
        # Show installation instructions
        show_instructions()
        
    except Exception as e:
        print(f"Error: {str(e)}")
        messagebox.showerror("Error", f"An error occurred: {str(e)}")
        sys.exit(1) 