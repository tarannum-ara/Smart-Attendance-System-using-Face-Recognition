import cv2
import os
import sqlite3
import numpy as np
from PIL import Image
import tkinter as tk
from tkinter import messagebox

def force_recognize():
    """Direct face recognition that will show the student details."""
    print("Starting face recognition with forced student ID")
    
    # Connect to the database to verify student info
    try:
        conn = sqlite3.connect("db/face_recognizer.db")
        cursor = conn.cursor()
        student_id = 25344  # Your student ID
        
        cursor.execute("SELECT Name, Roll, Dep FROM student WHERE student_id=?", (student_id,))
        result = cursor.fetchone()
        
        if not result:
            print(f"ERROR: Student ID {student_id} not found in database")
            messagebox.showerror("Error", f"Student ID {student_id} not found in database")
            return
            
        student_name, roll, department = result
        print(f"Found student: {student_name}, Roll: {roll}, Department: {department}")
        conn.close()
        
    except Exception as e:
        print(f"Database error: {str(e)}")
        messagebox.showerror("Database Error", str(e))
        return
    
    # Start face detection
    face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
    if face_cascade.empty():
        print("ERROR: Could not load face cascade classifier")
        messagebox.showerror("Error", "Could not load face cascade classifier")
        return
    
    # Open camera
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("ERROR: Could not open camera")
        messagebox.showerror("Error", "Could not open camera")
        return
        
    # Set camera properties
    cap.set(3, 640)  # Width
    cap.set(4, 480)  # Height
    cap.set(10, 150) # Brightness
    
    messagebox.showinfo("Face Recognition", 
                         f"EMERGENCY MODE: Will display student details:\n" +
                         f"Name: {student_name}\nRoll: {roll}\nDep: {department}\n\n" +
                         "Press Enter to exit")
    
    while True:
        ret, img = cap.read()
        if not ret:
            break
            
        # Mirror for natural interaction
        img = cv2.flip(img, 1)
        
        # Enhance image
        img = cv2.convertScaleAbs(img, alpha=1.1, beta=15)
        
        # Convert to grayscale and enhance
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(
            gray, 
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        # Process each face - but always show the student details if a face is detected
        for (x, y, w, h) in faces:
            # Draw rectangle around face
            cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 3)
            
            # Draw background for text
            cv2.rectangle(img, (x, y-90), (x+w, y), (0, 100, 0), -1)
            
            # Display student details
            font = cv2.FONT_HERSHEY_SIMPLEX
            cv2.putText(img, f"Name: {student_name}", (x+5, y-65), font, 0.6, (255, 255, 255), 2)
            cv2.putText(img, f"Roll: {roll}", (x+5, y-40), font, 0.6, (255, 255, 255), 2)
            cv2.putText(img, f"Dept: {department}", (x+5, y-15), font, 0.6, (255, 255, 255), 2)
            
        # Add instructions
        cv2.putText(img, "Press Enter to exit", (10, img.shape[0]-10), 
                    cv2.FONT_HERSHEY_COMPLEX, 0.7, (255, 255, 255), 2)
        
        # Display result
        cv2.imshow("Face Recognition", img)
        
        # Exit on Enter key
        if cv2.waitKey(1) == 13:  # Enter key
            break
            
    # Clean up
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    force_recognize() 