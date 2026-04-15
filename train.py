from tkinter import *
from tkinter import ttk 
from PIL import Image, ImageTk
from tkinter import messagebox
import os
import traceback
import sqlite3
import cv2
import numpy as np

class Train:
    def __init__(self, root):
        try:
            self.root = root
            self.root.geometry("1530x790+0+0") 
            self.root.title("Face Recognition System")
            
            # Title label
            title_lbl = Label(self.root, text="TRAIN DATA SET[PHOTO SAMPLE TRAINING]", font=("times new roman", 30, "bold"), bg="white", fg="red")
            title_lbl.place(x=0, y=0, width=1200, height=45)

            img_top = Image.open(r"C:\Users\Tarannum Ara\OneDrive\Desktop\Face Recognition System - Copy\Req_Images\midd.jpg")
            img_top = img_top.resize((1500,325), Image.Resampling.LANCZOS)
            self.photoimage_top = ImageTk.PhotoImage(img_top)

            f_lbl = Label(self.root, image=self.photoimage_top)
            f_lbl.place(x=0, y=44, width=1350, height=300)

            #button
            b1 = Button(self.root, text="CLICK HERE",command=self.train_classifier ,cursor="hand2",font=("time new roman",30,"bold"),bg="yellow",fg="dark blue")  
            b1.place(x=0, y=340, width=1290, height=60)

            img_bottom = Image.open(r"C:\Users\Tarannum Ara\OneDrive\Desktop\Face Recognition System - Copy\Req_Images\picss.jpg")
            img_bottom = img_bottom.resize((1500,325), Image.Resampling.LANCZOS)
            self.photoimage_bottom = ImageTk.PhotoImage(img_bottom)

            f_lbl = Label(self.root, image=self.photoimage_bottom)
            f_lbl.place(x=0, y=400, width=1350, height=240)

        except Exception as e:
            print(f"Error initializing Train window: {str(e)}")
            traceback.print_exc()
            messagebox.showerror("Error", f"Could not initialize Train window: {str(e)}")
    
    def train_classifier(self):
        try:
            # Add training code here
            data_dir = ("data")
            path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]
            
            faces = []
            ids = []
            
            # Create a window to show training progress
            cv2.namedWindow("Training", cv2.WINDOW_NORMAL)
            cv2.resizeWindow("Training", 400, 400)
            
            for image in path:
                # Extract student ID from filename format "user.{id}.{counter}.jpg"
                try:
                    id = int(os.path.split(image)[1].split('.')[1])
                    
                    # Read and preprocess image
                    img = Image.open(image).convert('L')  # Convert to grayscale
                    img_np = np.array(img, 'uint8')
                    
                    # Skip any corrupted or tiny images
                    if img_np.size == 0 or img_np.shape[0] < 50 or img_np.shape[1] < 50:
                        print(f"Skipping invalid image: {image}")
                        continue
                    
                    faces.append(img_np)
                    ids.append(id)
                    
                    # Display the image being processed
                    cv2.imshow("Training", img_np)
                    cv2.waitKey(1)  # Short delay to show image
                    
                except Exception as e:
                    print(f"Error processing image {image}: {str(e)}")
                    continue
            
            # Ensure we have faces to train
            if len(faces) == 0:
                messagebox.showerror("Error", "No valid face images found for training")
                cv2.destroyAllWindows()
                return
                
            print(f"Training on {len(faces)} images...")
            ids = np.array(ids)
            
            # =======================================Train the classifier
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.train(faces, ids)
            clf.write("classifier.xml")
            
            cv2.destroyAllWindows()
            messagebox.showinfo("Result", f"Training datasets completed !")
            
        except Exception as e:
            cv2.destroyAllWindows()
            messagebox.showerror("Error", "Error training classifier")
            print(traceback.format_exc())

if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()