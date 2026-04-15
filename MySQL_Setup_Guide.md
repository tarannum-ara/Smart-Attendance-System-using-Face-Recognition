# MySQL Setup Guide for Face Recognition System

This guide will help you properly set up MySQL for the Face Recognition System application.

## Prerequisites

1. **MySQL Server** - You need MySQL server installed on your computer
2. **MySQL Workbench** (optional but recommended) - For managing your MySQL database visually

## Step 1: Install MySQL

If you don't have MySQL installed:

### For Windows:
1. Download MySQL Installer from [MySQL Downloads](https://dev.mysql.com/downloads/installer/)
2. Run the installer and select "MySQL Server" and "MySQL Workbench" (recommended)
3. During installation:
   - Choose a password for the root user (remember this password!)
   - Make note of the port (default is 3306)
   - Complete the installation

### For macOS:
1. Download MySQL from [MySQL Downloads](https://dev.mysql.com/downloads/mysql/)
2. Install the DMG package
3. Note the temporary password shown during installation
4. Download and install MySQL Workbench if desired

### For Linux:
```bash
sudo apt update
sudo apt install mysql-server
sudo mysql_secure_installation
```

## Step 2: Verify MySQL is Running

### Windows:
1. Open Services (search for "services.msc")
2. Find "MySQL" in the list
3. Make sure its status is "Running"
4. If not, right-click and select "Start"

### macOS/Linux:
```bash
sudo service mysql status
# or
sudo systemctl status mysql
```

## Step 3: Configure the Application

Edit the `mysql_helper.py` file to match your MySQL settings:

```python
# MySQL configuration - MODIFY THESE TO MATCH YOUR MYSQL SERVER
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',      # Change if you use a different username
    'password': 'root',  # Change to your actual MySQL password
    'database': 'face_recognizer'
}
```

## Step 4: Test the MySQL Connection

Run the MySQL test script:

```bash
python mysql_helper.py
```

If successful, you'll see:
- "Successfully connected to MySQL server!"
- "MySQL connection test passed!"

If unsuccessful, the script will show specific error messages to help troubleshoot.

## Step 5: Run the Application with MySQL

Once MySQL is properly configured, run:

```bash
python run_mysql_app.py
```

This will:
1. Set up the MySQL database and tables
2. Launch the Face Recognition System using MySQL as the backend

## Common Issues and Solutions

### "Access Denied" Error
- Make sure the username and password in `mysql_helper.py` match your MySQL credentials
- Try connecting with MySQL Workbench to verify your credentials

### "Can't Connect to MySQL Server" Error
- Verify MySQL is running (check Services on Windows)
- Check if the host and port are correct (default: localhost:3306)
- Make sure your firewall allows MySQL connections

### "Unknown database" Error
- The script should create the database automatically
- If it fails, create the database manually in MySQL Workbench:
  ```sql
  CREATE DATABASE face_recognizer;
  ```

## Using MySQL Workbench to View Your Data

1. Open MySQL Workbench
2. Connect to your MySQL server
3. In the Navigator panel, expand "SCHEMAS"
4. Find "face_recognizer" database
5. Expand "Tables" to see the "student" table
6. Right-click on "student" and select "Select Rows - Limit 1000" to view the data

## Need More Help?

If you're still having issues:
1. Check your MySQL server installation
2. Verify you have necessary permissions
3. Check MySQL server logs for more detailed error messages

For additional MySQL troubleshooting, refer to the [MySQL documentation](https://dev.mysql.com/doc/). 