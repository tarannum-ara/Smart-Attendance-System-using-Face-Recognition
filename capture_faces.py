import os
import cv2
import numpy as np
import sqlite3
import time
from tkinter import Tk, Label, Entry, Button, StringVar, messagebox, Frame, Scale, HORIZONTAL

class FaceCapture:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Capture Tool")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f0f0")
        
        # Variables
        self.student_id = StringVar()
        self.student_name = StringVar()
        self.department = StringVar()
        self.roll = StringVar()
        
        # Frame for user info
        info_frame = Frame(root, bg="#f0f0f0", bd=2, relief="ridge")
        info_frame.place(x=10, y=10, width=780, height=150)
        
        # Student info fields
        Label(info_frame, text="Student ID:", bg="#f0f0f0", font=("times new roman", 12)).grid(row=0, column=0, padx=10, pady=10, sticky="w")
        Entry(info_frame, textvariable=self.student_id, width=20, font=("times new roman", 12)).grid(row=0, column=1, padx=10, pady=10)
        
        Label(info_frame, text="Name:", bg="#f0f0f0", font=("times new roman", 12)).grid(row=0, column=2, padx=10, pady=10, sticky="w")
        Entry(info_frame, textvariable=self.student_name, width=20, font=("times new roman", 12)).grid(row=0, column=3, padx=10, pady=10)
        
        Label(info_frame, text="Department:", bg="#f0f0f0", font=("times new roman", 12)).grid(row=1, column=0, padx=10, pady=10, sticky="w")
        Entry(info_frame, textvariable=self.department, width=20, font=("times new roman", 12)).grid(row=1, column=1, padx=10, pady=10)
        
        Label(info_frame, text="Roll No:", bg="#f0f0f0", font=("times new roman", 12)).grid(row=1, column=2, padx=10, pady=10, sticky="w")
        Entry(info_frame, textvariable=self.roll, width=20, font=("times new roman", 12)).grid(row=1, column=3, padx=10, pady=10)
        
        # Camera settings
        settings_frame = Frame(root, bg="#f0f0f0", bd=2, relief="ridge")
        settings_frame.place(x=10, y=170, width=780, height=100)
        
        Label(settings_frame, text="Camera Settings:", bg="#f0f0f0", font=("times new roman", 12, "bold")).grid(row=0, column=0, padx=10, pady=5, sticky="w")
        
        # Brightness
        Label(settings_frame, text="Brightness:", bg="#f0f0f0", font=("times new roman", 10)).grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.brightness = Scale(settings_frame, from_=0, to=100, orient=HORIZONTAL, length=200)
        self.brightness.set(50)
        self.brightness.grid(row=1, column=1, padx=10, pady=5)
        
        # Contrast
        Label(settings_frame, text="Contrast:", bg="#f0f0f0", font=("times new roman", 10)).grid(row=1, column=2, padx=10, pady=5, sticky="w")
        self.contrast = Scale(settings_frame, from_=1.0, to=3.0, orient=HORIZONTAL, resolution=0.1, length=200)
        self.contrast.set(1.0)
        self.contrast.grid(row=1, column=3, padx=10, pady=5)
        
        # Start button
        btn_frame = Frame(root, bg="#f0f0f0")
        btn_frame.place(x=10, y=280, width=780, height=60)
        
        Button(btn_frame, text="Start Capture", command=self.start_capture, font=("times new roman", 15, "bold"), bg="green", fg="white", width=20).pack(pady=10)
        
        # Status label
        self.status_var = StringVar()
        self.status_var.set("Ready to capture")
        Label(root, textvariable=self.status_var, bg="#f0f0f0", font=("times new roman", 12)).place(x=10, y=550, width=780, height=30)
        
    def adjust_image(self, frame):
        """Apply image adjustments based on slider values"""
        # Apply brightness
        brightness = self.brightness.get()
        adjusted = cv2.convertScaleAbs(frame, alpha=1, beta=brightness-50)
        
        # Apply contrast
        contrast = self.contrast.get()
        adjusted = cv2.convertScaleAbs(adjusted, alpha=contrast, beta=0)
        
        return adjusted
    
    def save_to_database(self, student_id, name, department, roll):
        """Save student data to database"""
        try:
            # Connect to SQLite database
            if not os.path.exists('db'):
                os.makedirs('db')
            db_path = os.path.join('db', 'face_recognizer.db')
            conn = sqlite3.connect(db_path)
            
            # Create the tables if they don't exist
            conn.execute("""
            CREATE TABLE IF NOT EXISTS student (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER UNIQUE,
                Name TEXT,
                Roll TEXT,
                Dep TEXT
            )
            """)
            
            conn.execute("""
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
            
            # Insert/update in both tables
            conn.execute("""
                INSERT OR REPLACE INTO student (student_id, Name, Roll, Dep)
                VALUES (?, ?, ?, ?)
            """, (student_id, name, roll, department))
            
            conn.execute("""
                INSERT OR REPLACE INTO student_details 
                (student_id, Name, Department, Roll, PhotoSample)
                VALUES (?, ?, ?, ?, ?)
            """, (student_id, name, department, roll, "Yes"))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Database error: {str(e)}")
            return False
    
    def start_capture(self):
        """Start capturing face images"""
        # Check required fields
        if not self.student_id.get() or not self.student_name.get():
            messagebox.showerror("Error", "Student ID and Name are required")
            return
        
        try:
            student_id = int(self.student_id.get())
        except ValueError:
            messagebox.showerror("Error", "Student ID must be a number")
            return
            
        # Save to database
        if not self.save_to_database(
            student_id, 
            self.student_name.get(),
            self.department.get(),
            self.roll.get()
        ):
            messagebox.showerror("Error", "Failed to save to database")
            return
            
        # Create data directory if it doesn't exist
        if not os.path.exists("data"):
            os.makedirs("data")
            
        # Load face detector with better parameters
        face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
        
        # Start video capture
        cap = cv2.VideoCapture(0)
        cap.set(3, 640)  # Width
        cap.set(4, 480)  # Height
        
        # Counter for images
        img_counter = 0
        total_images = 30  # Number of images to capture
        
        # Wait a moment before starting to let camera adjust
        self.status_var.set("Get ready! Capturing starts in 3 seconds...")
        self.root.update()
        time.sleep(3)
        
        while img_counter < total_images:
            ret, frame = cap.read()
            if not ret:
                messagebox.showerror("Error", "Failed to capture from camera")
                break
                
            # Mirror the frame for natural interaction
            frame = cv2.flip(frame, 1)
            
            # Apply adjustments
            adjusted_frame = self.adjust_image(frame)
            
            # Convert to grayscale for face detection
            gray = cv2.cvtColor(adjusted_frame, cv2.COLOR_BGR2GRAY)
            
            # Detect faces with improved parameters
            faces = face_cascade.detectMultiScale(
                gray, 
                scaleFactor=1.3,       # Less aggressive scaling (was 1.1)
                minNeighbors=7,        # Higher threshold for positive detection (was 5)
                minSize=(150, 150),    # Minimum face size
                flags=cv2.CASCADE_SCALE_IMAGE
            )
            
            # If multiple faces detected, use the largest one
            largest_face = None
            largest_area = 0
            
            display_frame = adjusted_frame.copy()
            
            # Draw yellow rectangles around all detected faces
            for (x, y, w, h) in faces:
                cv2.rectangle(display_frame, (x, y), (x+w, y+h), (0, 255, 255), 2)
                
                # Track the largest face
                area = w * h
                if area > largest_area:
                    largest_area = area
                    largest_face = (x, y, w, h)
            
            # Highlight the primary (largest) face in green
            if largest_face:
                x, y, w, h = largest_face
                cv2.rectangle(display_frame, (x, y), (x+w, y+h), (0, 255, 0), 3)
                cv2.putText(display_frame, "PRIMARY", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            
            # Display progress and instructions
            cv2.putText(display_frame, f"Captured: {img_counter}/{total_images}", (20, 60), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 255, 0), 2)
            cv2.putText(display_frame, "Press SPACE to capture manually", (20, 30), cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(display_frame, "Press ESC to cancel", (20, 450), cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 0, 255), 2)
            
            if len(faces) > 1:
                cv2.putText(display_frame, "Multiple faces detected! Using largest face.", (20, 90), 
                           cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 0, 255), 2)
            
            # Show the frame
            cv2.imshow("Face Capture", display_frame)
            
            # Check for key press
            key = cv2.waitKey(1)
            
            # ESC key - cancel
            if key == 27:
                break
            
            # SPACE key - capture manually
            elif key == 32:
                if largest_face:
                    if self.save_face_image(adjusted_frame, gray, largest_face, student_id, img_counter):
                        img_counter += 1
                        self.status_var.set(f"Captured image {img_counter}/{total_images}")
                        self.root.update()
                        time.sleep(0.5)  # Brief pause between captures
                else:
                    self.status_var.set("No face detected! Please position yourself correctly.")
                    self.root.update()
            
            # Auto capture every 2 seconds if face is detected and steady
            elif largest_face and img_counter % 3 == 0:  # Only try auto-capture every 3rd iteration
                if time.time() % 2 < 0.1:  # Approximately every 2 seconds
                    if self.save_face_image(adjusted_frame, gray, largest_face, student_id, img_counter):
                        img_counter += 1
                        self.status_var.set(f"Auto-captured image {img_counter}/{total_images}")
                        self.root.update()
                        time.sleep(1)  # Pause after auto-capture
            
        # Release camera and close windows
        cap.release()
        cv2.destroyAllWindows()
        
        if img_counter > 0:
            self.status_var.set(f"Captured {img_counter} images. Retraining model...")
            self.root.update()
            
            # Retrain the model
            try:
                from retrain import retrain_model
                if retrain_model():
                    messagebox.showinfo("Success", "Face capture and model training completed successfully!")
                else:
                    messagebox.showwarning("Warning", "Images captured but model training had issues.")
            except Exception as e:
                messagebox.showerror("Error", f"Error during model training: {str(e)}")
                
            self.status_var.set("Ready to capture")
            
        else:
            self.status_var.set("Capture cancelled. No images saved.")
    
    def save_face_image(self, frame, gray, face_coords, student_id, counter):
        """Save a detected face to a file"""
        x, y, w, h = face_coords
        
        # Ensure the face region is valid
        if w < 50 or h < 50:
            print(f"Face region too small: {w}x{h}")
            return False
            
        # Extract face region with a proportional margin
        margin_percent = 0.1
        margin_x = int(w * margin_percent)
        margin_y = int(h * margin_percent)
        
        y1 = max(0, y - margin_y)
        y2 = min(frame.shape[0], y + h + margin_y)
        x1 = max(0, x - margin_x)
        x2 = min(frame.shape[1], x + w + margin_x)
        
        # Use the original image for better quality
        face_region = gray[y1:y2, x1:x2]
        
        # Check if face region is valid
        if face_region.size == 0 or face_region.shape[0] < 10 or face_region.shape[1] < 10:
            print("Invalid face region extracted")
            return False
        
        # Resize to standard size for training - 200x200 is good for LBPH
        try:
            face_region = cv2.resize(face_region, (200, 200), interpolation=cv2.INTER_CUBIC)
            
            # Enhance image quality
            # Apply histogram equalization to improve contrast
            face_region = cv2.equalizeHist(face_region)
            
            # Apply mild Gaussian blur to reduce noise (adjust sigma as needed)
            face_region = cv2.GaussianBlur(face_region, (3, 3), 0)
            
            # Enhance edges for better facial feature definition
            face_region = cv2.addWeighted(face_region, 1.2, cv2.GaussianBlur(face_region, (7, 7), 0), -0.2, 0)
            
            # Save the face image
            filename = f"data/user.{student_id}.{counter+1}.jpg"
            if cv2.imwrite(filename, face_region):
                print(f"Saved face image: {filename}")
                return True
            else:
                print(f"Failed to save image: {filename}")
                return False
                
        except Exception as e:
            print(f"Error processing face image: {str(e)}")
            return False

if __name__ == "__main__":
    root = Tk()
    app = FaceCapture(root)
    root.mainloop() 