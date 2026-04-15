from tkinter import *
from tkinter import ttk 
from PIL import Image, ImageTk
from tkinter import messagebox
import os
import traceback
import sqlite3
import cv2
import csv
from tkinter import filedialog


mydata=[]
class Attendance:
    def __init__(self, root):
            self.root = root
            self.root.geometry("1530x790+0+0") 
            self.root.title("Face Recognition System")

            #===============Variables===================
            self.var_atten_id=StringVar()
            self.var_atten_roll=StringVar()
            self.var_atten_name=StringVar()
            self.var_atten_dep=StringVar()
            self.var_atten_time=StringVar()
            self.var_atten_date=StringVar()
            self.var_atten_attendance=StringVar()




            # First Image
            img = Image.open(os.path.join("Req_Images", "st1.jpg"))
            img = img.resize((800, 200), Image.Resampling.LANCZOS)
            self.photoimage = ImageTk.PhotoImage(img)

            f_lbl = Label(self.root, image=self.photoimage)
            f_lbl.place(x=0, y=0, width=700, height=200)

            #Second Image
            img1 = Image.open(os.path.join("Req_Images", "std.jpg"))
            img1 = img1.resize((800, 200), Image.Resampling.LANCZOS)
            self.photoimage1 = ImageTk.PhotoImage(img1)

            f_lbl = Label(self.root, image=self.photoimage1)
            f_lbl.place(x=700, y=0, width=800, height=200)

            title_lbl=Label(self.root, text="ATTENDANCE MANAGEMENT SYSTEM",font=("times new roman",30,"bold"),bg="darkgreen",fg="white")
            title_lbl.place(x=0,y=200,width=1280,height=45)

            #framing
            main_frame=Frame(self.root, bd=2)
            main_frame.place(x=5,y=250,width=1500,height=450)

            #Left label frames
            Left_frame=LabelFrame(main_frame,bd=2,bg="white",relief="ridge",text="Student Attendance Details",font=("times new roman",12,"bold")) 
            Left_frame.place(x=0,y=0,width=625,height=390)

            img_left = Image.open(os.path.join("Req_Images", "st2.jpg"))
            img_left = img_left.resize((665, 130), Image.Resampling.LANCZOS)
            self.photoimage_left = ImageTk.PhotoImage(img_left)

            f_lbl = Label(Left_frame, image=self.photoimage_left)
            f_lbl.place(x=5, y=0, width=665, height=130)

            #framing
            Left_inside_frame=Frame(main_frame,bd=2,relief="ridge",bg="white")
            Left_inside_frame.place(x=2,y=155,width=620,height=232)

            #==================================Labels and Entry======================
            #Attendance Id
            AttendanceID_label=Label(Left_inside_frame,text="Attendance_ID",font=("times new roman",12,"bold"),width=12,bg="white")
            AttendanceID_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

            Student_ID_entry=ttk.Entry(Left_inside_frame,width=20,textvariable=self.var_atten_id,font=("times new roman",12,"bold"))
            Student_ID_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

            #roll
            rollLabel=Label(Left_inside_frame,text="Roll:",font="comicsansns 11 bold",bg="white")
            rollLabel.grid(row=0,column=2,padx=4,pady=8)

            atten_roll=ttk.Entry(Left_inside_frame,width=20,textvariable=self.var_atten_roll,font="comicsansns 11 bold")
            atten_roll.grid(row=0,column=3,pady=5)

            #name
            nameLabel=Label(Left_inside_frame,text="Name:",font="comicsansns 11 bold",bg="white")
            nameLabel.grid(row=1,column=0)

            atten_name=ttk.Entry(Left_inside_frame,width=20,textvariable=self.var_atten_name,font="comicsansns 11 bold")
            atten_name.grid(row=1,column=1,pady=8)

           #department
            departmentLabel=Label(Left_inside_frame,text="Department:",font="comicsansns 11 bold",bg="white")
            departmentLabel.grid(row=1,column=2)

            atten_department=ttk.Entry(Left_inside_frame,width=20,textvariable=self.var_atten_dep,font="comicsansns 11 bold")
            atten_department.grid(row=1,column=3,pady=8)

            #time
            timeLabel=Label(Left_inside_frame,text="Time:",font="comicsansns 11 bold",bg="white")
            timeLabel.grid(row=2,column=0)

            atten_time=ttk.Entry(Left_inside_frame,width=20,textvariable=self.var_atten_time,font="comicsansns 11 bold")
            atten_time.grid(row=2,column=1,pady=8)

           #date
            dateLabel=Label(Left_inside_frame,text="Date:",font="comicsansns 11 bold",bg="white")
            dateLabel.grid(row=2,column=2)

            atten_date=ttk.Entry(Left_inside_frame,width=20,textvariable=self.var_atten_date,font="comicsansns 11 bold")
            atten_date.grid(row=2,column=3,pady=8)

            #attend
            attendLabel=Label(Left_inside_frame,text="Attendance Status",font="comicsansns 11 bold",bg="white")
            attendLabel.grid(row=3,column=0)

            self.atten_status=ttk.Combobox(Left_inside_frame,width=20,textvariable=self.var_atten_attendance,font="comicsansns 11 bold",state="readonly")
            self.atten_status["values"]=("Status","Present","Absent")
            self.atten_status.grid(row=3,column=1,pady=8)
            self.atten_status.current(0)

            #button frame
            btn_frame=Frame(Left_inside_frame,bd=2,relief=RIDGE)
            btn_frame.place(x=0,y=195,width=700,height=30)

            save_btn=Button(btn_frame,text="Import csv",command=self.importCsv,width=16,font=("times new roman",12,"bold"),bg="dark green",fg="white")
            save_btn.grid(row=0,column=0)

            Update_btn=Button(btn_frame,text="Export csv",command=self.exportCsv,width=16,font=("times new roman",12,"bold"),bg="dark green",fg="white")
            Update_btn.grid(row=0,column=2)

            delet_btn=Button(btn_frame,text="Update",command=self.update_data,width=16,font=("times new roman",12,"bold"),bg="dark green",fg="white")
            delet_btn.grid(row=0,column=1)

            Reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=16,font=("times new roman",12,"bold"),bg="dark green",fg="white")
            Reset_btn.grid(row=0,column=3)


            #Right label frames
            Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief="ridge",text="Attendance Details",font=("times new roman",12,"bold")) 
            Right_frame.place(x=630,y=10,width=630,height=390)

            table_frame=Frame(Right_frame,bd=2,relief=RIDGE)
            table_frame.place(x=5,y=5,width=610,height=355)

            #===================scroll bar table============
            scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
            scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

            self.AttendanceReportTable=ttk.Treeview(table_frame,column=("id", "roll", "name", "department","time","date","attendance"),xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
            
            scroll_x.pack(side=BOTTOM,fill=X)
            scroll_y.pack(side=RIGHT,fill=Y)

            scroll_x.config(command=self.AttendanceReportTable.xview)
            scroll_y.config(command=self.AttendanceReportTable.yview)

            self.AttendanceReportTable.heading("id",text="Attendance ID")
            self.AttendanceReportTable.heading("roll",text="Roll No")
            self.AttendanceReportTable.heading("name",text="Name")
            self.AttendanceReportTable.heading("department",text="Dept")
            self.AttendanceReportTable.heading("time",text="Time")
            self.AttendanceReportTable.heading("date",text="Date")
            self.AttendanceReportTable.heading("attendance",text="Attendance")

            self.AttendanceReportTable["show"]="headings"

            self.AttendanceReportTable.column("id",width=100)
            self.AttendanceReportTable.column("roll",width=100)
            self.AttendanceReportTable.column("name",width=100)
            self.AttendanceReportTable.column("department",width=100)
            self.AttendanceReportTable.column("time",width=100)
            self.AttendanceReportTable.column("date",width=100)
            self.AttendanceReportTable.column("attendance",width=100)
          
            self.AttendanceReportTable.pack(fill=BOTH,expand=1)

            self.AttendanceReportTable.bind("<ButtonRelease-1>",self.get_cursor)

#---=====================================fetch data=======================================-----------
    def fetchData(self,rows):
         self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
         for i in rows:
              self.AttendanceReportTable.insert("","end",values=i)
#================import CSV==============================
    def importCsv(self):
        global mydata
        mydata.clear()
        mydata = []
        try:
            fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV",filetypes=(("CSV Files", "*.csv"), ("All Files", "*.*")),parent=self.root)
            if fln:
                with open(fln) as myFile:
                    csvread = csv.reader(myFile, delimiter=",")
                    # Skip the header row
                    next(csvread, None)
                    for row in csvread:
                        mydata.append(row)
                    self.fetchData(mydata)
        except Exception as e:
            messagebox.showerror("Error", f"Error occurred: {str(e)}", parent=self.root)

    #============export CSV=======================
    def exportCsv(self):
        try:
           if len(mydata)<1:
               messagebox.showerror("No Data","No Data found to export",parent=self.root)
               return False
           fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Open CSV",filetypes=(("CSV Files", "*.csv"), ("All Files", "*.*")),parent=self.root)
           with open(fln,mode="w",newline="") as myfile:
               exp_write=csv.writer(myfile,delimiter=",")
               for i in mydata:
                   exp_write.writerow(i)
               messagebox.showinfo("Data Export","Your Data exported to " + os.path.basename(fln) + " successfully")
        except Exception as es:
                print(f"Error occurred: {str(es)}")
                print(traceback.format_exc())
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def get_cursor(self,event=""):
        cursor_row=self.AttendanceReportTable.focus()
        content=self.AttendanceReportTable.item(cursor_row)
        rows=content['values']
        self.var_atten_id.set(rows[0])
        self.var_atten_roll.set(rows[1])
        self.var_atten_name.set(rows[2])
        self.var_atten_dep.set(rows[3])
        self.var_atten_time.set(rows[4])
        self.var_atten_date.set(rows[5])
        self.var_atten_attendance.set(rows[6])

    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("")
    
    def update_data(self):
        if self.var_atten_id.get()=="" or self.var_atten_roll.get()=="" or self.var_atten_name.get()=="" or self.var_atten_dep.get()=="" or self.var_atten_time.get()=="" or self.var_atten_date.get()=="" or self.var_atten_attendance.get()=="Status":
            messagebox.showerror("Error","All Fields are Required",parent=self.root)
        else:
            try:
                selected_item = self.AttendanceReportTable.selection()[0]
                update_values = (
                    self.var_atten_id.get(),
                    self.var_atten_roll.get(),
                    self.var_atten_name.get(),
                    self.var_atten_dep.get(),
                    self.var_atten_time.get(),
                    self.var_atten_date.get(),
                    self.var_atten_attendance.get()
                )
                # Update the selected item
                self.AttendanceReportTable.item(selected_item, values=update_values)
                
                # Update the global mydata list
                global mydata
                index = self.AttendanceReportTable.index(selected_item)
                mydata[index] = list(update_values)
                
                messagebox.showinfo("Success", "Record Updated Successfully", parent=self.root)
            except IndexError:
                messagebox.showerror("Error", "Please select a record to update", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
                print(f"Error occurred: {str(es)}")
                print(traceback.format_exc())

if __name__ == "__main__":
    print("Face Recognition System Started")
    root = Tk()
    obj = Attendance(root)
    root.mainloop()