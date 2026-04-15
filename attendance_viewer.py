from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import csv
import os
from datetime import datetime
import pandas as pd

class AttendanceViewer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1280x720+0+0")
        self.root.title("Attendance Management System")
        
        # Variables
        self.var_id = StringVar()
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_department = StringVar()
        self.var_time = StringVar()
        self.var_date = StringVar()
        self.var_status = StringVar()

        # Background image
        img = PhotoImage(file="Req_Images/att.jpg")
        bg_img = Label(self.root, image=img)
        bg_img.image = img
        bg_img.place(x=0, y=0, width=1280, height=200)
        
        # Title
        title_lbl = Label(self.root, text="ATTENDANCE MANAGEMENT SYSTEM", font=("times new roman", 30, "bold"), bg="white", fg="blue")
        title_lbl.place(x=0, y=200, width=1280, height=45)
        
        # Main frame
        main_frame = Frame(self.root, bd=2, bg="white")
        main_frame.place(x=10, y=250, width=1260, height=450)
        
        # Left frame
        left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Attendance Details", font=("times new roman", 12, "bold"))
        left_frame.place(x=10, y=10, width=600, height=430)
        
        # Labels and entry fields
        # ID
        id_label = Label(left_frame, text="Attendance ID:", font=("times new roman", 12, "bold"), bg="white")
        id_label.grid(row=0, column=0, padx=10, pady=10, sticky=W)
        
        id_entry = ttk.Entry(left_frame, width=20, textvariable=self.var_id, font=("times new roman", 12, "bold"))
        id_entry.grid(row=0, column=1, padx=10, pady=10, sticky=W)
        
        # Roll
        roll_label = Label(left_frame, text="Roll:", font=("times new roman", 12, "bold"), bg="white")
        roll_label.grid(row=0, column=2, padx=10, pady=10, sticky=W)
        
        roll_entry = ttk.Entry(left_frame, width=20, textvariable=self.var_roll, font=("times new roman", 12, "bold"))
        roll_entry.grid(row=0, column=3, padx=10, pady=10, sticky=W)
        
        # Name
        name_label = Label(left_frame, text="Name:", font=("times new roman", 12, "bold"), bg="white")
        name_label.grid(row=1, column=0, padx=10, pady=10, sticky=W)
        
        name_entry = ttk.Entry(left_frame, width=20, textvariable=self.var_name, font=("times new roman", 12, "bold"))
        name_entry.grid(row=1, column=1, padx=10, pady=10, sticky=W)
        
        # Department
        dep_label = Label(left_frame, text="Department:", font=("times new roman", 12, "bold"), bg="white")
        dep_label.grid(row=1, column=2, padx=10, pady=10, sticky=W)
        
        dep_entry = ttk.Entry(left_frame, width=20, textvariable=self.var_department, font=("times new roman", 12, "bold"))
        dep_entry.grid(row=1, column=3, padx=10, pady=10, sticky=W)
        
        # Time
        time_label = Label(left_frame, text="Time:", font=("times new roman", 12, "bold"), bg="white")
        time_label.grid(row=2, column=0, padx=10, pady=10, sticky=W)
        
        time_entry = ttk.Entry(left_frame, width=20, textvariable=self.var_time, font=("times new roman", 12, "bold"))
        time_entry.grid(row=2, column=1, padx=10, pady=10, sticky=W)
        
        # Date
        date_label = Label(left_frame, text="Date:", font=("times new roman", 12, "bold"), bg="white")
        date_label.grid(row=2, column=2, padx=10, pady=10, sticky=W)
        
        date_entry = ttk.Entry(left_frame, width=20, textvariable=self.var_date, font=("times new roman", 12, "bold"))
        date_entry.grid(row=2, column=3, padx=10, pady=10, sticky=W)
        
        # Status
        status_label = Label(left_frame, text="Status:", font=("times new roman", 12, "bold"), bg="white")
        status_label.grid(row=3, column=0, padx=10, pady=10, sticky=W)
        
        status_combo = ttk.Combobox(left_frame, textvariable=self.var_status, font=("times new roman", 12, "bold"), width=18, state="readonly")
        status_combo["values"] = ("Present", "Absent", "Late")
        status_combo.current(0)
        status_combo.grid(row=3, column=1, padx=10, pady=10, sticky=W)
        
        # Buttons frame
        btn_frame = Frame(left_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=10, y=300, width=570, height=70)
        
        import_btn = Button(btn_frame, text="Import CSV", command=self.import_csv, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        import_btn.grid(row=0, column=0, padx=5, pady=10)
        
        export_btn = Button(btn_frame, text="Export CSV", command=self.export_csv, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        export_btn.grid(row=0, column=1, padx=5, pady=10)
        
        update_btn = Button(btn_frame, text="Update", command=self.update_data, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        update_btn.grid(row=0, column=2, padx=5, pady=10)
        
        reset_btn = Button(btn_frame, text="Reset", command=self.reset_data, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        reset_btn.grid(row=0, column=3, padx=5, pady=10)
        
        # Right frame
        right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Attendance Records", font=("times new roman", 12, "bold"))
        right_frame.place(x=620, y=10, width=630, height=430)
        
        # Scroll bars
        scroll_x = ttk.Scrollbar(right_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(right_frame, orient=VERTICAL)
        
        # Treeview
        self.attendance_table = ttk.Treeview(right_frame, columns=("id", "roll", "name", "department", "time", "date", "status"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.attendance_table.xview)
        scroll_y.config(command=self.attendance_table.yview)
        
        self.attendance_table.heading("id", text="ID")
        self.attendance_table.heading("roll", text="Roll")
        self.attendance_table.heading("name", text="Name")
        self.attendance_table.heading("department", text="Department")
        self.attendance_table.heading("time", text="Time")
        self.attendance_table.heading("date", text="Date")
        self.attendance_table.heading("status", text="Status")
        
        self.attendance_table["show"] = "headings"
        
        self.attendance_table.column("id", width=100)
        self.attendance_table.column("roll", width=100)
        self.attendance_table.column("name", width=150)
        self.attendance_table.column("department", width=150)
        self.attendance_table.column("time", width=100)
        self.attendance_table.column("date", width=100)
        self.attendance_table.column("status", width=100)
        
        self.attendance_table.pack(fill=BOTH, expand=1)
        
        # Bind the treeview
        self.attendance_table.bind("<ButtonRelease>", self.get_cursor)
        
        # Load data if available
        self.fetch_data()
    
    def fetch_data(self):
        """Load data from CSV into the treeview"""
        try:
            if not os.path.exists("Att.csv"):
                messagebox.showinfo("Information", "No attendance records found.")
                return
                
            self.attendance_table.delete(*self.attendance_table.get_children())
            with open("Att.csv", "r") as f:
                reader = csv.reader(f)
                next(reader)  # Skip header
                for row in reader:
                    if len(row) >= 7:  # Ensure we have at least 7 columns
                        self.attendance_table.insert("", END, values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Error loading attendance data: {str(e)}")
    
    def import_csv(self):
        """Import CSV file and load into treeview"""
        try:
            from tkinter import filedialog
            file_path = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")))
            if file_path:
                try:
                    self.attendance_table.delete(*self.attendance_table.get_children())
                    with open(file_path, "r") as f:
                        reader = csv.reader(f)
                        next(reader)  # Skip header
                        for row in reader:
                            if len(row) >= 7:  # Ensure we have at least 7 columns
                                self.attendance_table.insert("", END, values=row)
                    messagebox.showinfo("Success", "Data imported successfully!")
                except Exception as e:
                    messagebox.showerror("Error", f"Error importing CSV: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error selecting file: {str(e)}")
    
    def export_csv(self):
        """Export treeview data to a CSV file"""
        try:
            if len(self.attendance_table.get_children()) < 1:
                messagebox.showerror("Error", "No data to export")
                return
                
            from tkinter import filedialog
            file_path = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Save CSV", filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")))
            if file_path:
                if not file_path.endswith('.csv'):
                    file_path = f"{file_path}.csv"
                    
                with open(file_path, "w", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(["ID", "Roll", "Name", "Department", "Time", "Date", "Status"])
                    
                    for item in self.attendance_table.get_children():
                        row = self.attendance_table.item(item, 'values')
                        writer.writerow(row)
                        
                messagebox.showinfo("Success", f"Data exported to {file_path} successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Error exporting data: {str(e)}")
    
    def get_cursor(self, event=None):
        """Get values from selected row in treeview"""
        try:
            cursor_row = self.attendance_table.focus()
            content = self.attendance_table.item(cursor_row)
            row = content["values"]
            if len(row) >= 7:
                self.var_id.set(row[0])
                self.var_roll.set(row[1])
                self.var_name.set(row[2])
                self.var_department.set(row[3])
                self.var_time.set(row[4])
                self.var_date.set(row[5])
                self.var_status.set(row[6])
        except Exception as e:
            print(f"Error getting cursor: {str(e)}")
    
    def update_data(self):
        """Update attendance record in CSV file"""
        try:
            if not self.var_id.get() or not self.var_roll.get() or not self.var_name.get():
                messagebox.showerror("Error", "All fields are required")
                return
                
            if not os.path.exists("Att.csv"):
                messagebox.showerror("Error", "No attendance file exists")
                return
                
            # Read the CSV file
            df = pd.read_csv("Att.csv")
            
            # Find and update the row
            found = False
            for idx, row in df.iterrows():
                if (str(row['ID']) == self.var_id.get() and 
                    str(row['Roll']) == self.var_roll.get() and 
                    str(row['Name']) == self.var_name.get()):
                    df.at[idx, 'Department'] = self.var_department.get()
                    df.at[idx, 'Time'] = self.var_time.get()
                    df.at[idx, 'Date'] = self.var_date.get()
                    df.at[idx, 'Status'] = self.var_status.get()
                    found = True
                    break
            
            if not found:
                messagebox.showerror("Error", "Record not found")
                return
                
            # Save the updated CSV file
            df.to_csv("Att.csv", index=False)
            
            messagebox.showinfo("Success", "Record updated successfully!")
            self.fetch_data()
            self.reset_data()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error updating record: {str(e)}")
    
    def reset_data(self):
        """Reset form fields"""
        self.var_id.set("")
        self.var_roll.set("")
        self.var_name.set("")
        self.var_department.set("")
        self.var_time.set("")
        self.var_date.set("")
        self.var_status.set("Present")


if __name__ == "__main__":
    root = Tk()
    obj = AttendanceViewer(root)
    root.mainloop() 