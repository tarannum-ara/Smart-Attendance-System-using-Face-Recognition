# Face Recognition Attendance System

A smart attendance system that uses face recognition technology to mark student attendance. This application is designed to work with a MySQL database for storing student information.

## Required Software

1. **Python 3.6+**
2. **MySQL Server** - You need MySQL server installed on your computer
3. **MySQL Workbench** (optional but recommended) - For managing your MySQL database visually

## Installation Steps

### 1. Set Up MySQL Server

1. Download and install MySQL Server from [MySQL Downloads](https://dev.mysql.com/downloads/installer/)
2. During installation, remember your root password (or use "root" as password)
3. Make sure the MySQL service is running:
   - On Windows: Check Services (services.msc) and ensure "MySQL" is running
   - On macOS/Linux: Run `sudo service mysql status` or `sudo systemctl status mysql`

### 2. Install Python Dependencies

Open a command prompt or terminal and run:

```
pip install mysql-connector-python pillow
```

## Running the Application

We've created several scripts to make it easy to run the application:

### Option 1: Easy Launcher (Recommended)

1. Run `python launch_app.py`
2. If MySQL is not configured, you'll be prompted to set it up
3. Follow the on-screen instructions to enter your MySQL credentials

### Option 2: Manual MySQL Configuration

1. Run `python configure_mysql.py`
2. Enter your MySQL server details (host, username, password)
3. The script will test the connection, create the necessary database and tables
4. After successful configuration, run `python run_mysql_app.py`

### Option 3: Run with SQLite (Without MySQL)

If you want to run the app without MySQL for testing:

1. Run `python force_sqlite.py`
2. Note: Data will be stored in a local SQLite database

## Viewing Student Data in MySQL Workbench

1. Open MySQL Workbench
2. Connect to your MySQL server
3. In the Navigator panel, expand the "SCHEMAS" section
4. Find and expand "face_recognizer" database
5. Expand "Tables" and select "student"
6. Right-click on "student" table and select "Select Rows - Limit 1000"
7. You will see all the student data stored in the database

## Troubleshooting MySQL Connection

If you have issues connecting to MySQL:

1. **Check MySQL Service**: Make sure MySQL server is running
2. **Verify Credentials**: Check that username and password are correct
3. **Port Conflicts**: Ensure no other service is using port 3306
4. **Firewall Issues**: Check if your firewall is blocking MySQL connections
5. **Permission Problems**: Ensure the MySQL user has appropriate permissions

You can run `python mysql_helper.py` to test the MySQL connection with detailed error information.

## Using the Application

1. From the main screen, click on "Student Details"
2. Fill in student information including:
   - Department, Course, Year, Semester
   - Student ID, Name, Division, Roll number
   - Gender, DOB, Email, Phone, Address
3. Click "Save" to add the student to the database
4. The data will be saved in MySQL and visible in MySQL Workbench

## Project Structure

- `main.py`: Main application interface
- `student.py`: Student management functionality
- `mysql_helper.py`: MySQL database helper functions
- `configure_mysql.py`: MySQL configuration utility
- `run_mysql_app.py`: Run application with MySQL database
- `force_sqlite.py`: Run application with SQLite database (backup option)
- `launch_app.py`: Easy launcher script

## Need More Help?

If you're having trouble:

1. Check the MySQL setup guide (`MySQL_Setup_Guide.md`)
2. Run the MySQL test tool: `python mysql_helper.py`
3. Ensure MySQL is properly installed and running 