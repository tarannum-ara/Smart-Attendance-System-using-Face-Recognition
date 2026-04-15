from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from student import Student
import os
import traceback
from tkinter import messagebox
from train import Train
import cv2
import sqlite3
from time import strftime
from datetime import datetime
import numpy as np
import threading

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")  # Ensure the window is large enough
        self.root.title("Face Recognition System")
        
        # Debug mode flag
        self.debug_mode = BooleanVar()
        self.debug_mode.set(False)

        # Title bar at the top
        title_lbl = Label(self.root, text="FACE RECOGNITION", font=("times new roman", 35, "bold"), bg="navy blue", fg="white")
        title_lbl.place(x=0, y=0, width=1500, height=50)

        # Left image
        img_top = Image.open(r"Req_Images\att.jpg")
        img_top = img_top.resize((700, 680), Image.Resampling.LANCZOS)
        self.photoimage_top = ImageTk.PhotoImage(img_top)

        f_lbl = Label(self.root, image=self.photoimage_top)
        f_lbl.place(x=0, y=51, width=700, height=680)
        
        # Right image
        img_bottom = Image.open(r"Req_Images\recc.jpg")
        img_bottom = img_bottom.resize((700, 600), Image.Resampling.LANCZOS)
        self.photoimage_bottom = ImageTk.PhotoImage(img_bottom)

        right_img_lbl = Label(self.root, image=self.photoimage_bottom)
        right_img_lbl.place(x=700, y=51, width=700, height=600)

        #button
        b1 = Button(self.root, text="CLICK HERE", command=self.face_recog, cursor="hand2", font=("time new roman",12,"bold"), bg="red", fg="white")  
        b1.place(x=950, y=580, width=190, height=40)

        # Start Recognition Button on right side
        b1 = Button(self.root, text="START RECOGNITION", command=self.face_recog, cursor="hand2", 
        font=("times new roman", 16, "bold"), bg="dark green", fg="white")  
        b1.place(x=965, y=736, width=360, height=45)
        
        # View Attendance Button on left side
        b2 = Button(self.root, text="VIEW ATTENDANCE", command=self.view_attendance, cursor="hand2", 
        font=("times new roman", 16, "bold"), bg="blue", fg="white")  
        b2.place(x=200, y=736, width=360, height=45)

        # Add retrain button
        b3 = Button(self.root, text="RETRAIN MODEL", command=self.retrain_model, cursor="hand2", 
        font=("times new roman", 16, "bold"), bg="purple", fg="white")  
        b3.place(x=600, y=736, width=300, height=45)
        
        # Add debug mode checkbox
        debug_check = Checkbutton(self.root, text="Debug Mode", variable=self.debug_mode, 
                                 onvalue=True, offvalue=False, font=("times new roman", 12),
                                 bg="white", fg="black")
        debug_check.place(x=900, y=690, width=120, height=30)

    # ================================attendance===========================================================
    def mark_attendance(self, i, r, n):
        try:
            # Check if file exists, create if it doesn't
            if not os.path.exists("Attendance"):
                os.makedirs("Attendance")
                
            attendance_file = f"Attendance/Attendance_{datetime.now().strftime('%d-%m-%Y')}.csv"
            
            # Create file with headers if it doesn't exist
            if not os.path.exists(attendance_file):
                with open(attendance_file, "w", newline="") as f:
                    f.write("ID,Roll,Name,Time,Date,Status\n")
            
            # Now open for reading and appending
            with open(attendance_file, "r+", newline="") as f:
                myDatalist = f.readlines()
                id_list = []
                
                # Extract IDs from existing entries
                for line in myDatalist:
                    if line.strip():  # Skip empty lines
                        entry = line.split(",")
                        if len(entry) > 0:
                            id_list.append(entry[0])
                
                # Check if this ID is already present today
                if i not in id_list:
                    now = datetime.now()
                    d1 = now.strftime("%d/%m/%Y")
                    dtString = now.strftime("%H:%M:%S")
                    f.writelines(f"{i},{r},{n},{dtString},{d1},Present\n")
                    print(f"Marked attendance for {n} (ID: {i})")
                    
        except Exception as e:
            print(f"Attendance error: {str(e)}")
            print(traceback.format_exc())

    def view_attendance(self):
        """Open the attendance viewer window"""
        try:
            # Check if attendance directory exists
            if not os.path.exists("Attendance"):
                messagebox.showinfo("Info", "No attendance records found.")
                return
                
            # Get today's file by default
            today_file = f"Attendance/Attendance_{datetime.now().strftime('%d-%m-%Y')}.csv"
            
            # If no attendance file for today, show message
            if not os.path.exists(today_file):
                messagebox.showinfo("Info", "No attendance records for today.")
                return
                
            # Open the file with default application
            os.startfile(today_file)
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open attendance viewer: {str(e)}")
            
    # ==========================Face Recognition============================
    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            try:
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                features = classifier.detectMultiScale(gray, scaleFactor=scaleFactor, minNeighbors=minNeighbors)
                
                if self.debug_mode.get():
                    print(f"Detected faces: {len(features)}")
                
                coord = []
                for (x, y, w, h) in features:
                    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 3)
                    
                    # Create a properly sized face image for recognition
                    face_crop = gray[y:y+h, x:x+w]
                    
                    # Skip if face region is too small
                    if face_crop.shape[0] < 30 or face_crop.shape[1] < 30:
                        print("Face region too small")
                        continue
                        
                    # Get prediction with the model's default parameters
                    id, confidence = clf.predict(face_crop)
                    confidence_percentage = int((100 * (1 - confidence/300)))
                    
                    if self.debug_mode.get():
                        print(f"Detected face ID: {id}, Confidence: {confidence_percentage}%")
                    
                    # Lower threshold for more matches (50% confidence minimum)
                    if confidence_percentage >= 50:
                        # Check if database file exists
                        db_path = os.path.join('db', 'face_recognizer.db')
                        if not os.path.exists(db_path):
                            print(f"Database file not found: {db_path}")
                            cv2.rectangle(img, (x, y-30), (x+w, y), (0, 0, 255), -1)
                            cv2.putText(img, "DB Not Found", (x+5, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            continue
                            
                        conn = sqlite3.connect(db_path)
                        my_cursor = conn.cursor()

                        try:
                            # Check if the student table exists
                            my_cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='student'")
                            if not my_cursor.fetchone():
                                print("Student table does not exist in the database")
                                cv2.rectangle(img, (x, y-30), (x+w, y), (0, 0, 255), -1)
                                cv2.putText(img, "No Student Table", (x+5, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                                conn.close()
                                continue
                            
                            # Cast ID to integer to avoid SQL injection and potential errors
                            student_id = int(id)
                            
                            # Use correct column name from database schema
                            my_cursor.execute("SELECT Name FROM student WHERE student_id=?", (student_id,))
                            n_result = my_cursor.fetchone()
                            
                            if not n_result:
                                print(f"No student found with ID: {student_id}")
                                cv2.rectangle(img, (x, y-30), (x+w, y), (0, 0, 255), -1)
                                cv2.putText(img, "Unknown Student", (x+5, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                                conn.close()
                                continue
                                
                            n = n_result[0] if n_result[0] else "Unknown"

                            # Get roll number
                            my_cursor.execute("SELECT Roll FROM student WHERE student_id=?", (student_id,))
                            r_result = my_cursor.fetchone()
                            r = r_result[0] if r_result and r_result[0] else "Unknown"

                            # Get student ID (for attendance)
                            my_cursor.execute("SELECT student_id FROM student WHERE student_id=?", (student_id,))
                            i_result = my_cursor.fetchone()
                            i = str(i_result[0]) if i_result and i_result[0] else "Unknown"

                            # Mark attendance if we have a valid student ID
                            if i != "Unknown":
                                self.mark_attendance(i, r, n)
                                
                            # Display information (removed Dept)
                            cv2.rectangle(img, (x, y-65), (x+w, y), (0, 255, 0), -1)
                            cv2.putText(img, f"ID:{i}", (x+5, y-45), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            cv2.putText(img, f"Name:{n}", (x+5, y-25), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            cv2.putText(img, f"Roll:{r}", (x+5, y-5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            
                            # Display confidence if in debug mode
                            if self.debug_mode.get():
                                conf_text = f"Conf:{confidence_percentage}%"
                                cv2.putText(img, conf_text, (x+5, y+h+20), cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 255, 0), 2)
                                
                        except sqlite3.Error as e:
                            print(f"SQLite error: {str(e)}")
                            cv2.rectangle(img, (x, y-30), (x+w, y), (0, 0, 255), -1)
                            cv2.putText(img, f"DB Error: {str(e)[:15]}", (x+5, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.6, (255, 255, 255), 2)
                        except Exception as e:
                            print(f"Database access error: {str(e)}")
                            cv2.rectangle(img, (x, y-30), (x+w, y), (0, 0, 255), -1)
                            cv2.putText(img, f"Error: {str(e)[:15]}", (x+5, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.6, (255, 255, 255), 2)
                        finally:
                            conn.close()
                    else:
                        cv2.rectangle(img, (x, y-30), (x+w, y), (0, 0, 255), -1)
                        cv2.putText(img, "Low Confidence", (x+5, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                        
                        # Display exact confidence in debug mode
                        if self.debug_mode.get():
                            conf_text = f"Conf:{confidence_percentage}%"
                            cv2.putText(img, conf_text, (x+5, y+h+20), cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 0, 255), 2)

                    coord = [x, y, w, h]
                return coord
            except Exception as e:
                print(f"Error in draw_boundary: {str(e)}")
                print(traceback.format_exc())
                return []

        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1, 5, (255, 25, 255), "Face", clf)
            return img

        try:
            # Use OpenCV's built-in haarcascade
            cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
            print(f"Loading cascade from: {cascade_path}")
            faceCascade = cv2.CascadeClassifier(cascade_path)
            
            if faceCascade.empty():
                print("ERROR: Cascade classifier not loaded!")
                messagebox.showerror("Error", "Failed to load face detector. Cascade classifier is empty.")
                return
                
            # Load face recognizer with default parameters
            clf = cv2.face.LBPHFaceRecognizer_create()
            print("Loading classifier.xml")
            clf.read("classifier.xml")

            video_cap = cv2.VideoCapture(0)
            
            if not video_cap.isOpened():
                print("ERROR: Could not open camera")
                messagebox.showerror("Error", "Could not open camera")
                return

            while True:
                ret, img = video_cap.read()
                if not ret:
                    print("Failed to grab frame")
                    break
                    
                img = recognize(img, clf, faceCascade)
                cv2.imshow("Welcome to Face Recognition", img)

                if cv2.waitKey(1) == 13:  # Enter key to exit
                    break

            video_cap.release()
            cv2.destroyAllWindows()   
                        
        except Exception as e:
            print(f"Face recognition error: {str(e)}")
            print(traceback.format_exc())
            messagebox.showerror("Error", f"Error in face recognition: {str(e)}")

    def retrain_model(self):
        """Retrain the face recognition model with improved parameters"""
        try:
            # Check if data directory exists
            if not os.path.exists("data"):
                messagebox.showerror("Error", "No training data found. Please capture face samples first.")
                return
                
            # Get list of image files
            data_dir = "data"
            image_paths = [os.path.join(data_dir, file) for file in os.listdir(data_dir) if file.endswith('.jpg')]
            
            if len(image_paths) == 0:
                messagebox.showerror("Error", "No training images found in data directory.")
                return
                
            # Show information to user
            messagebox.showinfo("Training", "Starting model retraining. This may take a few moments.")
            
            # Start training in a separate process to avoid freezing the UI
            train_thread = threading.Thread(target=self._do_training)
            train_thread.daemon = True
            train_thread.start()
            
        except Exception as e:
            print(f"Error starting retraining: {str(e)}")
            print(traceback.format_exc())
            messagebox.showerror("Error", f"Failed to start retraining: {str(e)}")
            
    def _do_training(self):
        """Actual model training process - runs in separate thread"""
        try:
            data_dir = "data"
            path = [os.path.join(data_dir, file) for file in os.listdir(data_dir) if file.endswith('.jpg')]
            
            # Create progress window
            import tkinter as tk
            progress_win = tk.Toplevel()
            progress_win.title("Training Progress")
            progress_win.geometry("400x100")
            tk.Label(progress_win, text="Training in progress...").pack(pady=10)
            progress = ttk.Progressbar(progress_win, orient="horizontal", length=300, mode="indeterminate")
            progress.pack(pady=10)
            progress.start()
            
            faces = []
            ids = []
            
            # Process images
            for image in path:
                try:
                    # Extract student ID from filename format "user.{id}.{counter}.jpg"
                    id = int(os.path.split(image)[1].split('.')[1])
                    
                    # Read and preprocess image
                    img = Image.open(image).convert('L')  # Convert to grayscale
                    img_np = np.array(img, 'uint8')
                    
                    # Skip any corrupted or tiny images
                    if img_np.size == 0 or img_np.shape[0] < 50 or img_np.shape[1] < 50:
                        print(f"Skipping invalid image: {image}")
                        continue
                    
                    # Apply histogram equalization to improve contrast
                    img_np = cv2.equalizeHist(img_np)
                    
                    faces.append(img_np)
                    ids.append(id)
                    
                except Exception as e:
                    print(f"Error processing image {image}: {str(e)}")
                    continue
            
            # Ensure we have faces to train
            if len(faces) == 0:
                progress_win.destroy()
                messagebox.showerror("Error", "No valid face images found for training")
                return
                
            print(f"Training on {len(faces)} images...")
            ids = np.array(ids)
            
            # Create and train the classifier with improved parameters
            clf = cv2.face.LBPHFaceRecognizer_create(
                radius=2,           # Increase radius for more detail
                neighbors=8,        # Standard 8 neighbors
                grid_x=8,           # More cells horizontally
                grid_y=8,           # More cells vertically
                threshold=100       # Higher threshold for stricter matching
            )
            clf.train(faces, ids)
            
            # Backup existing classifier
            if os.path.exists("classifier.xml"):
                import shutil
                backup_path = "classifier_backup.xml"
                shutil.copy2("classifier.xml", backup_path)
                print(f"Backed up existing classifier to {backup_path}")
                
            # Save new classifier
            clf.write("classifier.xml")
            
            progress_win.destroy()
            messagebox.showinfo("Success", f"Successfully retrained model with {len(faces)} images!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error during training: {str(e)}")
            print(f"Training error: {str(e)}")
            print(traceback.format_exc())
            try:
                progress_win.destroy()
            except:
                pass

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()