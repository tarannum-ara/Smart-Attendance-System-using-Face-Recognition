from tkinter import *
from tkinter import ttk 
from PIL import Image, ImageTk
from tkinter import messagebox
import os
import traceback
import sqlite3
import cv2


# Try to import MySQL connector if needed
try:
    import mysql.connector
except ImportError:
    print("MySQL connector not available, will use SQLite")

# Function to get database type from config file
def get_db_type():
    """Read the database type from config file"""
    try:
        if os.path.exists('db_config.txt'):
            with open('db_config.txt', 'r') as f:
                return f.read().strip()
        return "sqlite"  # Default to sqlite if no config
    except:
        print("Error reading db_config.txt, defaulting to SQLite")
        return "sqlite"

# Try to import MySQL helper, but don't fail if it's not available
try:
    from mysql_helper import get_mysql_connection, MYSQL_CONFIG
except ImportError:
    print("mysql_helper.py not found, will use SQLite")
    # Define empty placeholder for MySQL functions
    def get_mysql_connection():
        print("MySQL connection not available, using SQLite instead")
        return None
    MYSQL_CONFIG = {}

class Student:
    def __init__(self, root):
        try:
            self.root = root
            self.root.geometry("1530x790+0+0") 
            self.root.title("Face Recognition System")

            # =======================variables==============================
            self.var_dep=StringVar()
            self.var_course=StringVar()
            self.var_year=StringVar()
            self.var_semester=StringVar()
            self.var_std_id=StringVar()
            self.var_std_name=StringVar()
            self.var_div=StringVar()
            self.var_roll=StringVar()
            self.var_gender=StringVar()
            self.var_dob=StringVar()
            self.var_email=StringVar()
            self.var_phone=StringVar()
            self.var_address=StringVar()
            self.var_faculty=StringVar()
            
            # Determine which database we're using
            self.db_type = get_db_type()
            print(f"Using database type: {self.db_type}")
            
            # Test database connection immediately to ensure it works
            print("Testing database connection during initialization...")
            try:
                if self.db_type == "mysql":
                    # Try MySQL connection
                    try:
                        conn = get_mysql_connection()
                        if not conn:
                            print("MySQL connection failed, falling back to SQLite")
                            self.db_type = "sqlite"
                            db_path = os.path.join('db', 'face_recognizer.db')
                            conn = sqlite3.connect(db_path)
                    except Exception as mysql_err:
                        print(f"MySQL error: {str(mysql_err)}")
                        print("Falling back to SQLite")
                        self.db_type = "sqlite"
                        db_path = os.path.join('db', 'face_recognizer.db')
                        conn = sqlite3.connect(db_path)
                else:  # sqlite
                    # Ensure db directory exists
                    if not os.path.exists('db'):
                        os.makedirs('db')
                    db_path = os.path.join('db', 'face_recognizer.db')
                    conn = sqlite3.connect(db_path)
                
                # Create database table if it doesn't exist (for SQLite)
                if self.db_type == "sqlite":
                    cursor = conn.cursor()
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
                    conn.commit()
                    cursor.close()
                
                conn.close()
                print("Database connection test successful")
            except Exception as db_err:
                print(f"Database connection error: {str(db_err)}")
                print(traceback.format_exc())
                messagebox.showerror("Database Error", f"Cannot connect to database: {str(db_err)}\n\nThe application will continue but may not function correctly.")
            
            # Update db_config.txt with actual type being used
            with open('db_config.txt', 'w') as f:
                f.write(self.db_type)
            
            # Create the UI
            self.create_ui()
            
            # Initialize data
            self.fetch_data()
            
        except Exception as e:
            print(f"Student initialization error: {str(e)}")
            print(traceback.format_exc())
            raise Exception(f"Failed to initialize Student window: {str(e)}")
    
    def create_ui(self):
        """Create the UI elements for the Student window"""
        try:
            # First Image
            img = Image.open(os.path.join("Req_Images", "st1.jpg"))
            img = img.resize((500, 130), Image.Resampling.LANCZOS)
            self.photoimage = ImageTk.PhotoImage(img)

            f_lbl = Label(self.root, image=self.photoimage)
            f_lbl.place(x=-0.5, y=0, width=500, height=130)

            #Second Image
            img1 = Image.open(os.path.join("Req_Images", "st3.jpg"))
            img1 = img1.resize((500, 130), Image.Resampling.LANCZOS)
            self.photoimage1 = ImageTk.PhotoImage(img1)

            f_lbl = Label(self.root, image=self.photoimage1)
            f_lbl.place(x=450, y=0, width=500, height=130)

            #Third Image
            img2 = Image.open(os.path.join("Req_Images", "st2.jpg"))
            img2 = img2.resize((500, 130), Image.Resampling.LANCZOS)
            self.photoimage2 = ImageTk.PhotoImage(img2)

            f_lbl = Label(self.root, image=self.photoimage2)
            f_lbl.place(x=900, y=0, width=500, height=130)

            #background imG
            img5 = Image.open(os.path.join("Req_Images", "bg1.jpg"))
            img5 = img5.resize((1530, 710), Image.Resampling.LANCZOS)
            self.photoimage5 = ImageTk.PhotoImage(img5)

            bg_image = Label(self.root, image=self.photoimage5)
            bg_image.place(x=0, y=130, width=1530, height=710)


            title_lbl=Label(bg_image,text="STUDENT MANAGEMENT SYSTEM",font=("times new roman",30,"bold"),bg="darkgreen",fg="white")
            title_lbl.place(x=0,y=0,width=1267,height=45)

            #framing
            main_frame=Frame(bg_image,bd=2)
            main_frame.place(x=5,y=55,width=1400,height=450)

            #Left label frames
            Left_frame=LabelFrame(main_frame,bd=2,bg="white",relief="ridge",text="Student Details",font=("times new roman",12,"bold")) 
            Left_frame.place(x=10,y=10,width=610,height=435)

            #Current Course frames
            current_course_frame=LabelFrame(main_frame,bd=2,bg="white",relief="ridge",text="Current Course Information",fg="blue",font=("times new roman",12,"bold",)) 
            current_course_frame.place(x=12,y=30,width=606,height=107)
            
            #Department
            dep_label=Label(current_course_frame,text="Department",font=("times new roman",12,"bold"),width=10,bg="white")
            dep_label.grid(row=0,column=0,padx=10,sticky=W)

            dep_combo=ttk.Combobox(current_course_frame,textvariable=self.var_dep,font=("times new roman",12,"bold"),state="read only")
            dep_combo["values"]=("Select Department","CSE","EC","Electrical","Mechanical","Civil")
            dep_combo.current(0) #for showing current values=Select department
            dep_combo.grid(row=0,column=1)

            #Course
            course_label=Label(current_course_frame,text="Course",font=("times new roman",12,"bold"),width=10,bg="white")
            course_label.grid(row=0,column=2,padx=5,sticky=W)

            course_combo=ttk.Combobox(current_course_frame,textvariable=self.var_course,font=("times new roman",12,"bold"),state="read only")
            course_combo["values"]=("Select Course","DS","AI","DM","SE","WD","OS","OOps","ML","DL")
            course_combo.current(0) #for showing current values=Select department
            course_combo.grid(row=0,column=3,padx=2,pady=5,sticky=W)

            #Year
            year_label=Label(current_course_frame,text="Year",font=("times new roman",12,"bold"),width=9,bg="white")
            year_label.grid(row=1,column=0,padx=10,sticky=W)

            year_combo=ttk.Combobox(current_course_frame,textvariable=self.var_year,font=("times new roman",12,"bold"),state="read only")
            year_combo["values"]=("Select Year","2024-25","2025-26","2026-27","2027-28","2028-29")
            year_combo.current(0) #for showing current values=Select department
            year_combo.grid(row=1,column=1,padx=0,pady=10,sticky=W)

            #Semester
            semester_label=Label(current_course_frame,text="Semester",font=("times new roman",12,"bold"),width=9,bg="white")
            semester_label.grid(row=1,column=2,padx=10,sticky=W)

            semester_combo=ttk.Combobox(current_course_frame,textvariable=self.var_semester,font=("times new roman",12,"bold"),state="read only")
            semester_combo["values"]=("Select Semester","1st","2nd","3rd","4th","5th","6th","7th","8th")
            semester_combo.current(0) #for showing current values=Select department
            semester_combo.grid(row=1,column=3,padx=2,pady=10,sticky=W)
            
            #Class Student Information frames
            class_student_frame=LabelFrame(main_frame,bd=2,bg="white",relief="ridge",text="Class Student Information",fg="blue",font=("times new roman",12,"bold",)) 
            class_student_frame.place(x=12,y=140,width=606,height=300)

            #Student Id
            dep_label=Label(class_student_frame,text="Student_ID",font=("times new roman",12,"bold"),width=9,bg="white")
            dep_label.grid(row=0,column=0,padx=10,sticky=W)

            Student_ID_entry=ttk.Entry(class_student_frame,textvariable=self.var_std_id,width=20,font=("times new roman",12,"bold"))
            Student_ID_entry.grid(row=0,column=1,padx=10,sticky=W)

            #Student name
            dep_label=Label(class_student_frame,text="Student Name",font=("times new roman",12,"bold"),width=12,bg="white")
            dep_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

            Student_name_entry=ttk.Entry(class_student_frame,textvariable=self.var_std_name,width=20,font=("times new roman",12,"bold"))
            Student_name_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)

            #class division
            dep_label=Label(class_student_frame,text="Class Division",font=("times new roman",12,"bold"),width=12,bg="white")
            dep_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

            div_combo=ttk.Combobox(class_student_frame,textvariable=self.var_div,font=("times new roman",12,"bold"),state="read only")
            div_combo["values"]=("Select Divison","A","B","C")
            div_combo.current(0) #for showing current values=Select department
            div_combo.grid(row=1,column=1,padx=10,pady=7,sticky=W)


            #Roll No
            dep_label=Label(class_student_frame,text="Roll Number",font=("times new roman",12,"bold"),width=12,bg="white")
            dep_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

            Student_ID_entry=ttk.Entry(class_student_frame,textvariable=self.var_roll,width=20,font=("times new roman",12,"bold"))
            Student_ID_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

            #Gender
            dep_label=Label(class_student_frame,text="Gender",font=("times new roman",12,"bold"),width=9,bg="white")
            dep_label.grid(row=2,column=0,padx=10,pady=7,sticky=W)


            gender_combo=ttk.Combobox(class_student_frame,textvariable=self.var_gender,font=("times new roman",12,"bold"),state="read only")
            gender_combo["values"]=("Select Gender","Male","Female","Other")
            gender_combo.current(0) #for showing current values=Select department
            gender_combo.grid(row=2,column=1,padx=0,pady=5,sticky=W)

            #DOB
            dep_label=Label(class_student_frame,text="DOB",font=("times new roman",12,"bold"),width=9,bg="white")
            dep_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)

            Student_ID_entry=ttk.Entry(class_student_frame,textvariable=self.var_dob,width=20,font=("times new roman",12,"bold"))
            Student_ID_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

            #Phone No
            dep_label=Label(class_student_frame,text="Phone Number",font=("times new roman",12,"bold"),width=12,bg="white")
            dep_label.grid(row=3,column=2,padx=10,pady=5,sticky=W)

            phone_entry=ttk.Entry(class_student_frame,textvariable=self.var_phone,width=20,font=("times new roman",12,"bold"))
            phone_entry.grid(row=3,column=3,padx=10,pady=5,sticky=W)

            #Email
            dep_label=Label(class_student_frame,text="Email",font=("times new roman",12,"bold"),width=9,bg="white")
            dep_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)

            Student_ID_entry=ttk.Entry(class_student_frame,textvariable=self.var_email,width=20,font=("times new roman",12,"bold"))
            Student_ID_entry.grid(row=3,column=1,padx=10,pady=5,sticky=W)

            #Address
            dep_label=Label(class_student_frame,text="Address",font=("times new roman",12,"bold"),width=9,bg="white")
            dep_label.grid(row=4,column=0,padx=10,pady=5,sticky=W)

            Student_ID_entry=ttk.Entry(class_student_frame,textvariable=self.var_address,width=20,font=("times new roman",12,"bold"))
            Student_ID_entry.grid(row=4,column=1,padx=10,pady=5,sticky=W)

            #Faculty's Name
            dep_label=Label(class_student_frame,text="Faculty's Name",font=("times new roman",12,"bold"),width=12,bg="white")
            dep_label.grid(row=4,column=2,padx=10,pady=5,sticky=W)

            Student_ID_entry=ttk.Entry(class_student_frame,textvariable=self.var_faculty,width=20,font=("times new roman",12,"bold"))
            Student_ID_entry.grid(row=4,column=3,padx=10,pady=5,sticky=W)

            # Radiobutton
            self.var_radio1=StringVar()
            radiobtn1=ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="Take photo",value="Yes")
            radiobtn1.grid(row=6,column=0)

            radiobtn2=ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="No photo",value="No")
            radiobtn2.grid(row=6,column=1)

            #button frame
            btn_frame=Frame(class_student_frame,bd=2,relief=RIDGE)
            btn_frame.place(x=0,y=210,width=700,height=39)

            save_btn=Button(btn_frame,text="Save",command=self.add_data,width=16,font=("times new roman",12,"bold"),bg="lightblue",fg="black")
            save_btn.grid(row=0,column=0)

            Update_btn=Button(btn_frame,text="Update",command=self.update_data,width=16,font=("times new roman",12,"bold"),bg="lightblue",fg="black")
            Update_btn.grid(row=0,column=2)

            delet_btn=Button(btn_frame,text="Delete",command=self.delete_data,width=16,font=("times new roman",12,"bold"),bg="lightblue",fg="black")
            delet_btn.grid(row=0,column=1)

            Reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=16,font=("times new roman",12,"bold"),bg="lightblue",fg="black")
            Reset_btn.grid(row=0,column=3)

             #button frame
            btn_frame1=Frame(class_student_frame,bd=2,relief=RIDGE)
            btn_frame1.place(x=0,y=245,width=700,height=39)

            take_photo_btn=Button(btn_frame1,command=self.generate_dataset,text="Take photo sample",width=33,font=("times new roman",12,"bold"),bg="lightblue",fg="black")
            take_photo_btn.grid(row=0,column=0)

            update_photo_btn=Button(btn_frame1,text="Update photo sample",width=33,font=("times new roman",12,"bold"),bg="lightblue",fg="black")
            update_photo_btn.grid(row=0,column=1)


            #Right label frames
            Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief="ridge",text="Student Details",font=("times new roman",12,"bold")) 
            Right_frame.place(x=630,y=10,width=620,height=435)

            #========================================SEARCH_SYSTEM================================================
            #Search frames
            Search_frame=LabelFrame(Right_frame,bd=2,bg="white",relief="ridge",text="Search System",fg="blue",font=("times new roman",12,"bold",)) 
            Search_frame.place(x=0,y=0,width=615,height=75)

            Search_label=Label(Search_frame,text="Search by:",font=("times new roman",10,"bold"),bg="black",fg="white")
            Search_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

            Search_combo=ttk.Combobox(Search_frame,font=("times new roman",10,"bold"),state="read only")
            Search_combo["values"]=("Select","Student_Id","Roll Number","DOB")
            Search_combo.current(0) #for showing current values=Select department
            Search_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

            Search_entry=ttk.Entry(Search_frame,width=15,font=("times new roman",12,"bold"))
            Search_entry.grid(row=0,column=2,padx=10,pady=5,sticky=W)

            Search_btn=Button(Search_frame,text="Search",width=10,font=("times new roman",12,"bold"),bg="lightblue",fg="black")
            Search_btn.grid(padx=4,row=0,column=3)

            Showall_btn=Button(Search_frame,text="Show all",width=10,font=("times new roman",12,"bold"),bg="lightblue",fg="black")
            Showall_btn.grid(padx=4,row=0,column=4)

            #table frame
            table_frame=Frame(Right_frame,bd=2,bg="white",relief="ridge") 
            table_frame.place(x=0,y=85,width=615,height=320)

            scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
            scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
            self.student_table=ttk.Treeview(table_frame,columns=("id","dep","course","year","sem","std_id","name","div","roll","gender","dob","email","phone","address","faculty","photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
            scroll_x.pack(side=BOTTOM,fill=X)
            scroll_y.pack(side=RIGHT,fill=Y)
            scroll_x.config(command=self.student_table.xview)
            scroll_y.config(command=self.student_table.yview)

            self.student_table.heading("id",text="Serial No")
            self.student_table.heading("dep",text="Department")
            self.student_table.heading("course",text="Course")
            self.student_table.heading("year",text="Year")
            self.student_table.heading("sem",text="Semester")
            self.student_table.heading("std_id",text="StudentID")
            self.student_table.heading("name",text="Name")
            self.student_table.heading("div",text="Division")
            self.student_table.heading("roll",text="Roll")
            self.student_table.heading("gender",text="Gender")
            self.student_table.heading("dob",text="DOB")
            self.student_table.heading("email",text="Email")
            self.student_table.heading("phone",text="Phone")
            self.student_table.heading("address",text="Address")
            self.student_table.heading("faculty",text="Faculty")
            self.student_table.heading("photo",text="PhotoSample")
            
            self.student_table["show"]="headings"

            #width setting
            self.student_table.column("id",width=70)
            self.student_table.column("dep",width=100)
            self.student_table.column("course",width=100)
            self.student_table.column("year",width=100)
            self.student_table.column("sem",width=100)
            self.student_table.column("std_id",width=100)
            self.student_table.column("name",width=100)
            self.student_table.column("div",width=100)
            self.student_table.column("roll",width=100)
            self.student_table.column("gender",width=100)
            self.student_table.column("dob",width=100)
            self.student_table.column("email",width=100)
            self.student_table.column("phone",width=100)
            self.student_table.column("address",width=100)
            self.student_table.column("faculty",width=100)
            self.student_table.column("photo",width=100)

            self.student_table.pack(fill=BOTH,expand=1)
            self.student_table.bind("<ButtonRelease>",self.get_cursor)
            self.fetch_data()

            
            #pack
            self.student_table.pack(fill=BOTH,expand=1)

        except Exception as ui_error:
            print(f"Error creating UI: {str(ui_error)}")
            messagebox.showerror("UI Error", f"Error creating student interface: {str(ui_error)}")
            raise Exception(f"Error creating UI: {str(ui_error)}")

    # =====================================function_declaration==================================
    
    def add_data(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                print("Attempting to connect to database...")
                
                # Connect to SQLite database
                if not os.path.exists('db'):
                    os.makedirs('db')
                db_path = os.path.join('db', 'face_recognizer.db')
                conn = sqlite3.connect(db_path)
                my_cursor = conn.cursor()
                
                # Create a more comprehensive table that stores all student details
                my_cursor.execute("""
                CREATE TABLE IF NOT EXISTS student_details (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id INTEGER UNIQUE,
                    Name TEXT,
                    Department TEXT,
                    Course TEXT,
                    Year TEXT,
                    Semester TEXT,
                    Division TEXT,
                    Roll TEXT,
                    Gender TEXT,
                    DOB TEXT,
                    Email TEXT,
                    Phone TEXT,
                    Address TEXT,
                    Faculty TEXT,
                    PhotoSample TEXT
                )
                """)
                
                # Insert into the comprehensive table
                my_cursor.execute("""
                    INSERT OR REPLACE INTO student_details 
                    (student_id, Name, Department, Course, Year, Semester, Division, Roll, Gender, DOB, Email, Phone, Address, Faculty, PhotoSample) 
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    int(self.var_std_id.get()),
                    self.var_std_name.get(),
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_div.get(),
                    self.var_roll.get(),
                    self.var_gender.get(),
                    self.var_dob.get(),
                    self.var_email.get(),
                    self.var_phone.get(),
                    self.var_address.get(),
                    self.var_faculty.get(),
                    self.var_radio1.get()
                ))
                
                # Also maintain the simple student table for backward compatibility with face recognition
                my_cursor.execute("""
                CREATE TABLE IF NOT EXISTS student (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id INTEGER UNIQUE,
                    Name TEXT,
                    Roll TEXT,
                    Dep TEXT
                )
                """)
                
                # Insert into the simple table too
                my_cursor.execute("""
                    INSERT OR REPLACE INTO student 
                    (student_id, Name, Roll, Dep) 
                    VALUES (?, ?, ?, ?)
                """, (
                    int(self.var_std_id.get()),
                    self.var_std_name.get(),
                    self.var_roll.get(),
                    self.var_dep.get()
                ))
                
                # Commit the transaction
                conn.commit()

                # Fetch the updated data
                self.fetch_data()

                # Close the connection
                conn.close()
                print("Data inserted and connection closed.")

                # Show success message
                messagebox.showinfo("Success", "Student details have been added successfully", parent=self.root)
            except Exception as es:
                print(f"Error occurred: {str(es)}")
                print(traceback.format_exc())
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    # =======================================Fetching data=======================================================
    def fetch_data(self):
        try:
            # Connect to SQLite database
            if not os.path.exists('db'):
                os.makedirs('db')
            db_path = os.path.join('db', 'face_recognizer.db')
            conn = sqlite3.connect(db_path)
            my_cursor = conn.cursor()
            
            # Check if the student_details table exists
            my_cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='student_details'")
            student_details_exists = my_cursor.fetchone() is not None
            
            if student_details_exists:
                # Use the comprehensive table if it exists
                my_cursor.execute("SELECT * FROM student_details")
                data = my_cursor.fetchall()
                
                if len(data) != 0:
                    self.student_table.delete(*self.student_table.get_children())
                    
                    for row in data:
                        # The order in student_details is:
                        # id, student_id, Name, Department, Course, Year, Semester, Division, Roll, Gender, DOB, Email, Phone, Address, Faculty, PhotoSample
                        
                        # The student table expects:
                        # id, dep, course, year, sem, std_id, name, div, roll, gender, dob, email, phone, address, faculty, photo
                        
                        # Just map directly with minor adjustments
                        row_to_display = [
                            row[0],  # id
                            row[3],  # Department -> dep
                            row[4],  # Course -> course
                            row[5],  # Year -> year
                            row[6],  # Semester -> sem
                            row[1],  # student_id -> std_id
                            row[2],  # Name -> name
                            row[7],  # Division -> div
                            row[8],  # Roll -> roll
                            row[9],  # Gender -> gender
                            row[10], # DOB -> dob
                            row[11], # Email -> email
                            row[12], # Phone -> phone
                            row[13], # Address -> address
                            row[14], # Faculty -> faculty
                            row[15]  # PhotoSample -> photo
                        ]
                        self.student_table.insert("", "end", values=row_to_display)
            else:
                # Fall back to the simple student table
                my_cursor.execute("SELECT * FROM student")
                data = my_cursor.fetchall()
                
                if len(data) != 0:
                    self.student_table.delete(*self.student_table.get_children())
                    
                    for row in data:
                        # Our database columns: id, student_id, Name, Roll, Dep
                        # The student table expects:
                        # id, dep, course, year, semester, std_id, name, div, roll, gender, dob, email, phone, address, faculty, photo
                        row_to_display = [
                            row[0],                  # id - Database 'id'
                            row[4] if len(row) > 4 else "",  # dep - Database 'Dep'
                            "Data Science",          # course - Default value
                            "2023-24",               # year - Default value
                            "Semester 1",            # semester - Default value
                            row[1],                  # std_id - Database 'student_id'
                            row[2],                  # name - Database 'Name'
                            "A",                     # div - Default division
                            row[3] if len(row) > 3 else "",  # roll - Database 'Roll'
                            "Male",                  # gender - Default value
                            "01/01/2000",            # dob - Default value
                            "student@example.com",   # email - Default value
                            "1234567890",            # phone - Default value
                            "Address",               # address - Default value
                            "Faculty Name",          # faculty - Default value
                            "Yes"                    # photo - Default to Yes
                        ]
                        self.student_table.insert("", "end", values=row_to_display)
                        
            conn.commit()
            conn.close()
        except Exception as es:
            print(f"Error fetching data: {str(es)}")
            print(traceback.format_exc())
            # Don't show error message here to prevent popup at startup

#==========================Get cursor=============================
    def get_cursor(self,event=""):
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]
        
        try:
            # Data in treeview matches display order, not database order
            # Tree view columns order:
            # id, dep, course, year, sem, std_id, name, div, roll, gender, dob, email, phone, address, faculty, photo
            if data:
                self.var_std_id.set(data[5])      # std_id at position 5
                self.var_std_name.set(data[6])    # name at position 6
                self.var_dep.set(data[1])         # dep at position 1
                self.var_course.set(data[2])      # course at position 2
                self.var_year.set(data[3])        # year at position 3
                self.var_semester.set(data[4])    # semester at position 4
                self.var_div.set(data[7])         # division at position 7
                self.var_roll.set(data[8])        # roll at position 8
                self.var_gender.set(data[9])      # gender at position 9
                self.var_dob.set(data[10])        # dob at position 10
                self.var_email.set(data[11])      # email at position 11
                self.var_phone.set(data[12])      # phone at position 12
                self.var_address.set(data[13])    # address at position 13
                self.var_faculty.set(data[14])    # faculty at position 14
                self.var_radio1.set(data[15])     # photo at position 15
                
                print(f"Retrieved data for student ID: {self.var_std_id.get()}")
        except Exception as e:
            print(f"Error in get_cursor: {str(e)}")
            print(f"Data length: {len(data) if data else 0}, Data: {data}")
        
    # update function
    def update_data(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                Update = messagebox.askyesno("Update", "Do you want to update this student details", parent=self.root)
                if Update > 0:
                    # Connect to SQLite database
                    if not os.path.exists('db'):
                        os.makedirs('db')
                    db_path = os.path.join('db', 'face_recognizer.db')
                    conn = sqlite3.connect(db_path)
                    my_cursor = conn.cursor()
                    
                    # Check if the student_details table exists
                    my_cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='student_details'")
                    student_details_exists = my_cursor.fetchone() is not None
                    
                    if student_details_exists:
                        # Update in the comprehensive table
                        my_cursor.execute("""
                            UPDATE student_details SET 
                            Name=?, Department=?, Course=?, Year=?, Semester=?, 
                            Division=?, Roll=?, Gender=?, DOB=?, Email=?, 
                            Phone=?, Address=?, Faculty=?, PhotoSample=?
                            WHERE student_id=?
                        """, (
                            self.var_std_name.get(),
                            self.var_dep.get(),
                            self.var_course.get(),
                            self.var_year.get(),
                            self.var_semester.get(),
                            self.var_div.get(),
                            self.var_roll.get(),
                            self.var_gender.get(),
                            self.var_dob.get(),
                            self.var_email.get(),
                            self.var_phone.get(),
                            self.var_address.get(),
                            self.var_faculty.get(),
                            self.var_radio1.get(),
                            int(self.var_std_id.get())
                        ))
                    
                    # Also update the simple table for face recognition compatibility
                    my_cursor.execute("""
                        UPDATE student SET 
                        Name=?, Roll=?, Dep=?
                        WHERE student_id=?
                    """, (
                        self.var_std_name.get(),
                        self.var_roll.get(),
                        self.var_dep.get(),
                        int(self.var_std_id.get())
                    ))
                    
                    conn.commit()
                    self.fetch_data()
                    conn.close()
                    messagebox.showinfo("Success", "Student details successfully updated", parent=self.root)
                else:
                    return  # User clicked "No"
            except Exception as e:
                print(f"Error updating data: {str(e)}")
                print(traceback.format_exc())
                messagebox.showerror("Error", f"Due to: {str(e)}", parent=self.root)

    #Delete function
    def delete_data(self):
        if self.var_std_id.get()=="":
            messagebox.showerror("Error","Student id must be required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("Student delete page","Do you want to delete this student record?",parent=self.root)
                if delete>0:
                    # Connect to SQLite database
                    if not os.path.exists('db'):
                        os.makedirs('db')
                    db_path = os.path.join('db', 'face_recognizer.db')
                    conn = sqlite3.connect(db_path)
                    my_cursor = conn.cursor()
                    
                    # Delete from student_details if it exists
                    my_cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='student_details'")
                    student_details_exists = my_cursor.fetchone() is not None
                    
                    if student_details_exists:
                        # Delete from the comprehensive table
                        my_cursor.execute("DELETE FROM student_details WHERE student_id=?", (int(self.var_std_id.get()),))
                    
                    # Also delete from the simple student table
                    my_cursor.execute("DELETE FROM student WHERE student_id=?", (int(self.var_std_id.get()),))
                        
                    conn.commit()
                    self.fetch_data()
                    conn.close()
                    messagebox.showinfo("Delete", "Student record successfully deleted", parent=self.root)
                    self.reset_data()
                else:
                    return  # User clicked "No"
            except Exception as e:
                print(f"Error deleting data: {str(e)}")
                print(traceback.format_exc())
                messagebox.showerror("Error", f"Due to: {str(e)}", parent=self.root)

    #reset function
    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select year")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_div.set("Select Division")
        self.var_roll.set("")
        self.var_gender.set("Select Gender")
        self.var_dob.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_address.set("")
        self.var_faculty.set("")
        self.var_radio1.set("")



    #================================Generate data set and Take photo samples==============================
    def generate_dataset(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                # Connect to SQLite database
                if not os.path.exists('db'):
                    os.makedirs('db')
                db_path = os.path.join('db', 'face_recognizer.db')
                conn = sqlite3.connect(db_path)
                my_cursor = conn.cursor()
                
                # Get the student ID to use for images
                student_id = int(self.var_std_id.get())
                
                # Create the student_details table if it doesn't exist
                my_cursor.execute("""
                CREATE TABLE IF NOT EXISTS student_details (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id INTEGER UNIQUE,
                    Name TEXT,
                    Department TEXT,
                    Course TEXT,
                    Year TEXT,
                    Semester TEXT,
                    Division TEXT,
                    Roll TEXT,
                    Gender TEXT,
                    DOB TEXT,
                    Email TEXT,
                    Phone TEXT,
                    Address TEXT,
                    Faculty TEXT,
                    PhotoSample TEXT
                )
                """)
                
                # Set PhotoSample to Yes since we're taking photos
                self.var_radio1.set("Yes")
                
                # Check if the student exists in student_details first
                my_cursor.execute("SELECT student_id FROM student_details WHERE student_id=?", (student_id,))
                existing_record = my_cursor.fetchone()
                
                if existing_record:
                    # Update existing record in student_details
                    my_cursor.execute("""
                        UPDATE student_details SET 
                        Name=?, Department=?, Course=?, Year=?, Semester=?, 
                        Division=?, Roll=?, Gender=?, DOB=?, Email=?, 
                        Phone=?, Address=?, Faculty=?, PhotoSample=?
                        WHERE student_id=?
                    """, (
                        self.var_std_name.get(),
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_faculty.get(),
                        self.var_radio1.get(),
                        student_id
                    ))
                else:
                    # Insert new record in student_details
                    my_cursor.execute("""
                        INSERT INTO student_details 
                        (student_id, Name, Department, Course, Year, Semester, Division, Roll, Gender, DOB, Email, Phone, Address, Faculty, PhotoSample) 
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        student_id,
                        self.var_std_name.get(),
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_faculty.get(),
                        self.var_radio1.get()
                    ))
                
                # Also update the regular student table for compatibility with face recognition
                my_cursor.execute("""
                CREATE TABLE IF NOT EXISTS student (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id INTEGER UNIQUE,
                    Name TEXT,
                    Roll TEXT,
                    Dep TEXT
                )
                """)
                
                # Update or insert in student
                my_cursor.execute("""
                    INSERT OR REPLACE INTO student 
                    (student_id, Name, Roll, Dep) 
                    VALUES (?, ?, ?, ?)
                """, (
                    student_id,
                    self.var_std_name.get(),
                    self.var_roll.get(),
                    self.var_dep.get()
                ))
                
                conn.commit()
                self.fetch_data()
                conn.close()
                
                # Load predefined data on face frontals from OpenCV
                face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
                
                def face_cropped(img):
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    faces = face_classifier.detectMultiScale(gray, 1.3, 5)
                    # scaling factor=1.3, min neighbor=5
                    for (x, y, w, h) in faces:
                        face_cropped = img[y:y+h, x:x+w]
                        return face_cropped
                    return None
                
                # Create directory for dataset if it doesn't exist
                if not os.path.exists('data'):
                    os.makedirs('data')
                    
                cap = cv2.VideoCapture(0)  # opening camera video capture with cv2
                img_id = 0  # storing the images
                while True:
                    ret, my_frame = cap.read()
                    if face_cropped(my_frame) is not None:
                        img_id += 1
                        face = cv2.resize(face_cropped(my_frame), (450, 450))
                        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                        file_name_path = f"data/user.{student_id}.{img_id}.jpg"
                        cv2.imwrite(file_name_path, face)
                        cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                        cv2.imshow("Cropped face", face)
                    
                    if cv2.waitKey(1) == 13 or int(img_id) == 100:
                        break
                
                cap.release()
                cv2.destroyAllWindows()
                
                # After capturing images, retrain the model
                try:
                    # Import and use the retrain function from retrain.py
                    from retrain import retrain_model
                    retrain_result = retrain_model()
                    if retrain_result:
                        messagebox.showinfo("Result", "Generating data sets and training model completed successfully")
                    else:
                        messagebox.showinfo("Result", "Data sets generated but model training had issues. Please check the console.")
                except Exception as retrain_error:
                    print(f"Error during retraining: {str(retrain_error)}")
                    messagebox.showinfo("Result", "Generating data sets completed successfully but automatic retraining failed.")
                
                self.reset_data()
                
            except Exception as e:
                print(f"Error generating dataset: {str(e)}")
                print(traceback.format_exc())
                messagebox.showerror("Error", f"Due to: {str(e)}", parent=self.root)


                                
                    
  

    

if __name__ == "__main__":
    print("Face Recognition System Started")
    root = Tk()
    obj = Student(root)
    root.mainloop()