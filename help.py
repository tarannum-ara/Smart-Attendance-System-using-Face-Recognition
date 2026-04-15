from tkinter import *
from tkinter import ttk 
from PIL import Image, ImageTk
from tkinter import messagebox
import os
import traceback
import sqlite3
import cv2

class Help:
    def __init__(self, root):
        try:
            self.root = root
            self.root.geometry("1530x790+0+0") 
            self.root.title("Face Recognition System")
            
            title_lbl = Label(self.root, text="HELP DESK", font=("times new roman", 30, "bold"), bg="black", fg="white")
            title_lbl.place(x=0, y=0, width=1300, height=45)

            img_top = Image.open(r"C:\Users\Tarannum Ara\OneDrive\Desktop\Face Recognition System - Copy\Req_Images\helpd.jpg")
            img_top = img_top.resize((1300,600), Image.Resampling.LANCZOS)
            self.photoimage_top = ImageTk.PhotoImage(img_top)

            f_lbl = Label(self.root, image=self.photoimage_top)
            f_lbl.place(x=0, y=44, width=1300, height=600)
        except Exception as e:
            messagebox.showerror("Error", f"Error due to: {str(e)}")
            print(f"Error: {str(e)}")
            traceback.print_exc()

        dep_label=Label(f_lbl,text="Email:aratarannum49@gmail.com",font=("times new roman",15,"bold"),bg="white",fg="blue")
        dep_label.place(x=4,y=530)
        dep_label=Label(f_lbl,text="Email:siakanksha085@gmail.com",font=("times new roman",15,"bold"),bg="white",fg="gray")
        dep_label.place(x=8,y=559)


if __name__ == "__main__":
    print("Face Recognition System Started")
    root = Tk()
    obj = Help(root)
    root.mainloop()