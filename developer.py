from tkinter import *
from tkinter import ttk 
from PIL import Image, ImageTk
from tkinter import messagebox
import os
import traceback
import sqlite3
import cv2

class Developer:
    def __init__(self, root):
        try:
            self.root = root
            self.root.geometry("1530x790+0+0") 
            self.root.title("Face Recognition System")
            
            title_lbl = Label(self.root, text="DEVELOPER", font=("times new roman", 30, "bold"), bg="Dark blue", fg="yellow")
            title_lbl.place(x=0, y=0, width=1300, height=45)

            img_top = Image.open(r"C:\Users\Tarannum Ara\OneDrive\Desktop\Face Recognition System - Copy\Req_Images\dev.jpg")
            img_top = img_top.resize((1300,600), Image.Resampling.LANCZOS)
            self.photoimage_top = ImageTk.PhotoImage(img_top)

            f_lbl = Label(self.root, image=self.photoimage_top)
            f_lbl.place(x=0, y=44, width=1300, height=600)

            #framing
            main_frame=Frame(f_lbl,bd=2)
            main_frame.place(x=750,y=0,width=500,height=550)

            img1_top = Image.open(r"C:\Users\Tarannum Ara\OneDrive\Desktop\Face Recognition System - Copy\Req_Images\dev_boy.jpg")
            img1_top = img1_top.resize((200,200), Image.Resampling.LANCZOS)
            self.photoimage1_top = ImageTk.PhotoImage(img1_top)

            f_lbl = Label(main_frame, image=self.photoimage1_top)
            f_lbl.place(x=265, y=0, width=200, height=200)


            #Developer Info
            dep_label=Label(main_frame,text="Hello, Developer is here..........",font=("times new roman",15,"bold"),bg="white",fg="black")
            dep_label.place(x=2,y=5)

            img2_top = Image.open(r"C:\Users\Tarannum Ara\OneDrive\Desktop\Face Recognition System - Copy\Req_Images\develp.jpg")
            img2_top = img2_top.resize((500,350), Image.Resampling.LANCZOS)
            self.photoimage2_top = ImageTk.PhotoImage(img2_top)

            f_lbl = Label(main_frame, image=self.photoimage2_top)
            f_lbl.place(x=0, y=210, width=500, height=350)



            
        except Exception as e:
            messagebox.showerror("Error", f"Error due to: {str(e)}")
            traceback.print_exc()


if __name__ == "__main__":
    print("Face Recognition System Started")
    root = Tk()
    obj = Developer(root)
    root.mainloop()