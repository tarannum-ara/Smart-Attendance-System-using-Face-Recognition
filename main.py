from tkinter import *
from tkinter import ttk
import tkinter.messagebox
from PIL import Image, ImageTk
from student import Student
import tkinter
import os
from time import strftime
from datetime import datetime
import traceback
from tkinter import messagebox
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance
from developer import Developer
from help import Help

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")  # Ensure the window is large enough
        self.root.title("Face Recognition System")

        # First Image
        img = Image.open(os.path.join("Req_Images", "lmost.jpg"))
        img = img.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimage = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimage)
        f_lbl.place(x=0, y=0, width=500, height=130)

        # Merge 2nd, 3rd, and 4th Images
        img1 = Image.open(os.path.join("Req_Images", "mid.jpg"))
        img2 = Image.open(os.path.join("Req_Images", "mid1.jpg"))
        img3 = Image.open(os.path.join("Req_Images", "mid2.jpg"))

        # Resize images for merging proportionally
        width_per_image = 500 // 3
        img1 = img1.resize((width_per_image, 130), Image.Resampling.LANCZOS)
        img2 = img2.resize((width_per_image, 130), Image.Resampling.LANCZOS)
        img3 = img3.resize((width_per_image, 130), Image.Resampling.LANCZOS)

        # Create a blank canvas to merge images
        merged_image = Image.new("RGB", (500, 130))
        merged_image.paste(img1, (0, 0))
        merged_image.paste(img2, (width_per_image, 0))
        merged_image.paste(img3, (2 * width_per_image, 0))

        # Display merged image
        self.merged_photoimage = ImageTk.PhotoImage(merged_image)
        f_lbl1 = Label(self.root, image=self.merged_photoimage)
        f_lbl1.place(x=500, y=0, width=500, height=130)

        # Fifth Image
        img4 = Image.open(os.path.join("Req_Images", "Pic1.jpg"))
        img4 = img4.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimage2 = ImageTk.PhotoImage(img4)

        f_lbl2 = Label(self.root, image=self.photoimage2)
        f_lbl2.place(x=1000, y=0, width=500, height=130)


        #background imG
        img5 = Image.open(os.path.join("Req_Images", "bg.jpg"))
        img5 = img5.resize((1530, 710), Image.Resampling.LANCZOS)
        self.photoimage5 = ImageTk.PhotoImage(img5)

        bg_image = Label(self.root, image=self.photoimage5)
        bg_image.place(x=0, y=130, width=1530, height=710)


        title_lbl=Label(bg_image,text="SMART ATTENDANCE SYSTEM USING FACE RECOGNITIOIN",font=("times new roman",30,"bold"),bg="white",fg="black")
        title_lbl.place(x=0,y=0,width=1276,height=55)

        #==============Timer===============
        def time():
            string = strftime('%H:%M:%S:%p')
            lbl.config(text=string)
            lbl.after(1000, time)

        lbl = Label(title_lbl, font=('times new roman', 10, 'bold'), background='white', foreground='blue')
        lbl.place(x=0,y=37,height=20)
        time()

        
        #First line button
        #Student Details button
        img6 = Image.open(os.path.join("Req_Images", "std.jpg"))
        img6 = img6.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimage6 = ImageTk.PhotoImage(img6)

        b1 = Button(bg_image, image=self.photoimage6,command=self.student_details,cursor="hand2")  
        b1.place(x=200, y=100, width=150, height=150)

        b1_1 = Button(bg_image, text="Student Details",command=self.student_details,cursor="hand2",font=("times new roman",13,"bold"),bg="navyblue",fg="white")  
        b1_1.place(x=200, y=240, width=150, height=25)


        #Detect face button
        img7 = Image.open(os.path.join("Req_Images", "face.jpg"))
        img7= img7.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimage7 = ImageTk.PhotoImage(img7)

        b1 = Button(bg_image, image=self.photoimage7, cursor="hand2",command=self.face_data)  
        b1.place(x=400, y=100, width=150, height=150)

        b1_1 = Button(bg_image, text="Face Detector", cursor="hand2",command=self.face_data,font=("times new roman",13,"bold"),bg="navyblue",fg="white")  
        b1_1.place(x=400, y=240, width=150, height=25)

        
        #Attendance button
        img8 = Image.open(os.path.join("Req_Images", "att.jpg"))
        img8= img8.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimage8 = ImageTk.PhotoImage(img8)

        b1 = Button(bg_image, image=self.photoimage8, cursor="hand2",command=self.attendance_data)  
        b1.place(x=600, y=100, width=150, height=150)

        b1_1 = Button(bg_image, text="Attendance System", cursor="hand2",command=self.attendance_data, font=("times new roman",13,"bold"),bg="navyblue",fg="white")  
        b1_1.place(x=600, y=240, width=150, height=25)


        #Help Desk button
        img9 = Image.open(os.path.join("Req_Images", "helpp.jpg"))
        img9= img9.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimage9 = ImageTk.PhotoImage(img9)

        b1 = Button(bg_image, image=self.photoimage9, cursor="hand2",command=self.help_data)  
        b1.place(x=800, y=100, width=150, height=150)

        b1_1 = Button(bg_image, text="Help Desk", cursor="hand2",command=self.help_data,font=("times new roman",13,"bold"),bg="navyblue",fg="white")  
        b1_1.place(x=800, y=240, width=150, height=25)


        # #Chatbot button
        # img10 = Image.open(r"C:\Users\Tarannum Ara\OneDrive\Desktop\Face Recognition System\Req_Images\face.jpg")
        # img10= img10.resize((220, 220), Image.Resampling.LANCZOS)
        # self.photoimage10 = ImageTk.PhotoImage(img10)

        # b1 = Button(bg_image, image=self.photoimage10, cursor="hand2")  
        # b1.place(x=1000, y=100, width=150, height=150)

        # b1_1 = Button(bg_image, text="Chatbot", cursor="hand2",font=("times new roman",13,"bold"),bg="navyblue",fg="white")  
        # b1_1.place(x=1000, y=240, width=150, height=25)

        #Second line button start
        #Train Data button
        img11 = Image.open(os.path.join("Req_Images", "training.jpg"))
        img11= img11.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimage11 = ImageTk.PhotoImage(img11)

        b1 = Button(bg_image, image=self.photoimage11, cursor="hand2",command=self.train_data)  
        b1.place(x=200, y=300, width=150, height=150)

        b1_1 = Button(bg_image, text="Train Data", cursor="hand2",command=self.train_data,font=("times new roman",13,"bold"),bg="navyblue",fg="white")  
        b1_1.place(x=200, y=445, width=150, height=25)

        #Images button
        img12 = Image.open(os.path.join("Req_Images", "picss.jpg"))
        img12= img12.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimage12 = ImageTk.PhotoImage(img12)

        b1 = Button(bg_image, image=self.photoimage12, cursor="hand2",command=self.open_img)  
        b1.place(x=400, y=300, width=150, height=150)

        b1_1 = Button(bg_image, text="Images", cursor="hand2",command=self.open_img,font=("times new roman",13,"bold"),bg="navyblue",fg="white")  
        b1_1.place(x=400, y=445, width=150, height=25)

        #Developer
        img13 = Image.open(os.path.join("Req_Images", "developer.jpg"))
        img13= img13.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimage13 = ImageTk.PhotoImage(img13)

        b1 = Button(bg_image, image=self.photoimage13, cursor="hand2",command=self.developer_data)  
        b1.place(x=600, y=300, width=150, height=150)

        b1_1 = Button(bg_image, text="Developer", cursor="hand2",command=self.developer_data,font=("times new roman",13,"bold"),bg="navyblue",fg="white")  
        b1_1.place(x=600, y=445, width=150, height=25)

        #Exit
        img14 = Image.open(os.path.join("Req_Images", "exit.jpg"))
        img14= img14.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimage14 = ImageTk.PhotoImage(img14)

        b1 = Button(bg_image, image=self.photoimage14, cursor="hand2",command=self.i_exit)  
        b1.place(x=800, y=300, width=150, height=150)

        b1_1 = Button(bg_image, text="Exit", cursor="hand2",command=self.i_exit,font=("times new roman",13,"bold"),bg="navyblue",fg="white")  
        b1_1.place(x=800, y=445, width=150, height=25)

    # Define the open_img method
    def open_img(self):
        try:
            if os.path.exists("data"):
                os.startfile("data")
            else:
                messagebox.showerror("Error", "Data directory does not exist. Please take photo samples first.")
        except Exception as e:
            messagebox.showerror("Error", f"Could not open image folder: {str(e)}")

    def i_exit(self):
        self.i_exit=tkinter.messagebox.askyesno("Face Recognition","Are you sure, want to exit?",parent=self.root)
        if self.i_exit >0:
            self.root.destroy()
        else:
            return


    #===============================Functions================================
    def student_details(self):
        try:
            self.new_window = Toplevel(self.root)
            self.new_window.title("Student Details")
            self.new_window.geometry("1530x790+0+0")
            try:
                self.app = Student(self.new_window)
            except Exception as es:
                error_msg = f"Error: {str(es)}\n\n{traceback.format_exc()}"
                print(error_msg)
        except Exception as e:
            print(f"Error in opening student details window: {str(e)}")
            print(traceback.format_exc())
            messagebox.showerror("Error", f"Could not open Student Details: {str(e)}")

    def train_data(self):
        try:
            self.new_window = Toplevel(self.root)
            self.new_window.title("Train Data")
            self.new_window.geometry("1530x790+0+0")
            try:
                self.app = Train(self.new_window)
            except Exception as es:
                error_msg = f"Error: {str(es)}\n\n{traceback.format_exc()}"
                print(error_msg)
        except Exception as e:
            print(f"Error in opening train data window: {str(e)}")
            print(traceback.format_exc())
            messagebox.showerror("Error", f"Could not open Train Data: {str(e)}")

    def face_data(self):
        try:
            self.new_window = Toplevel(self.root)
            self.new_window.title("Face Recognition")
            self.new_window.geometry("1530x790+0+0")
            try:
                self.app = Face_Recognition(self.new_window)
            except Exception as es:
                error_msg = f"Error: {str(es)}\n\n{traceback.format_exc()}"
                print(error_msg)
        except Exception as e:
            print(f"Error in opening face recognition window: {str(e)}")
            print(traceback.format_exc())
            messagebox.showerror("Error", f"Could not open Face Recognition: {str(e)}")

    def attendance_data(self):
        try:
            self.new_window = Toplevel(self.root)
            self.new_window.title("ATTANDANCE MANAGEMENT SYSTEM")
            self.new_window.geometry("1280x720+0+0")
            try:
                self.app = Attendance(self.new_window)
            except Exception as es:
                error_msg = f"Error: {str(es)}\n\n{traceback.format_exc()}"
                print(error_msg)
        except Exception as e:
            print(f"Error in opening attendance data window: {str(e)}")
            print(traceback.format_exc())
            messagebox.showerror("Error", f"Could not open Attendance Management: {str(e)}")
            

    def developer_data(self):
        try:
            self.new_window = Toplevel(self.root)
            self.new_window.title("Developer")
            self.new_window.geometry("1280x720+0+0")
            try:
                self.app = Developer(self.new_window)
            except Exception as es:
                error_msg = f"Error: {str(es)}\n\n{traceback.format_exc()}"
                print(error_msg)
        except Exception as e:
            print(f"Error in opening attendance data window: {str(e)}")
            print(traceback.format_exc())
            messagebox.showerror("Error", f"Could not open Attendance Management: {str(e)}")


    def help_data(self):
        try:
            self.new_window = Toplevel(self.root)
            self.new_window.title("Help Desk")
            self.new_window.geometry("1280x720+0+0")
            try:
                self.app = Help(self.new_window)
            except Exception as es:
                error_msg = f"Error: {str(es)}\n\n{traceback.format_exc()}"
                print(error_msg)
        except Exception as e:
            print(f"Error in opening help desk window: {str(e)}")
            print(traceback.format_exc())
            messagebox.showerror("Error", f"Could not open Help Desk: {str(e)}")



if __name__ == "__main__":
    print("Face Recognition System Started")
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
