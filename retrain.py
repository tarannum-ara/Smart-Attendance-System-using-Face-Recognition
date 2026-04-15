import os
import cv2
import numpy as np
from PIL import Image
import sqlite3
import traceback
from tkinter import messagebox, Tk
import tkinter as tk
from tkinter import Label, Button
import shutil
import tkinter.ttk as ttk

def is_valid_image(image_path):
    """Check if an image is valid and has a face in it"""
    try:
        # Try to open the image
        img = cv2.imread(image_path)
        if img is None:
            return False
            
        # Check image dimensions
        if img.shape[0] < 50 or img.shape[1] < 50:
            return False
            
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Enhance contrast for better face detection
        gray = cv2.equalizeHist(gray)
        
        # Load face detector
        face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
        
        # Detect faces with more lenient parameters
        faces = face_cascade.detectMultiScale(gray, 1.1, 3, minSize=(30, 30))
        
        # Check if faces were detected
        return len(faces) > 0
    except Exception as e:
        print(f"Error checking image {image_path}: {str(e)}")
        return False

def retrain_model():
    """Retrain the face recognition model from scratch with optimal parameters"""
    try:
        # Check if data directory exists
        if not os.path.exists("data"):
            print("Error: No training data found")
            return False
                
        # Get list of image files
        data_dir = "data"
        image_paths = [os.path.join(data_dir, file) for file in os.listdir(data_dir) if file.endswith('.jpg')]
        
        if len(image_paths) == 0:
            print("Error: No training images found in data directory")
            return False
        
        # Setup progress window
        root = tk.Tk()
        root.title("Model Retraining")
        root.geometry("500x250")
        
        frame = tk.Frame(root, padx=20, pady=20)
        frame.pack(fill="both", expand=True)
        
        tk.Label(frame, text="Retraining Face Recognition Model", font=("Arial", 16, "bold")).pack(pady=10)
        
        status_var = tk.StringVar(value="Preparing training data...")
        status_label = tk.Label(frame, textvariable=status_var, font=("Arial", 12))
        status_label.pack(pady=10)
        
        progress = ttk.Progressbar(frame, orient="horizontal", length=400, mode="determinate")
        progress.pack(pady=10)
        
        count_var = tk.StringVar(value="0 / 0 images processed")
        count_label = tk.Label(frame, textvariable=count_var, font=("Arial", 10))
        count_label.pack(pady=5)
        
        # Update the UI
        root.update()
        
        # Process images
        faces = []
        ids = []
        total_images = len(image_paths)
        student_dict = {}
        
        # Create student dictionary for better logging
        try:
            db_path = os.path.join('db', 'face_recognizer.db')
            if os.path.exists(db_path):
                conn = sqlite3.connect(db_path)
                cursor = conn.cursor()
                cursor.execute("SELECT student_id, Name FROM student")
                for row in cursor.fetchall():
                    student_dict[row[0]] = row[1]
                conn.close()
        except:
            pass
        
        # Process each image
        for i, image_path in enumerate(image_paths):
            try:
                # Extract student ID from filename
                student_id = int(os.path.split(image_path)[1].split('.')[1])
                
                # Read image and convert to grayscale
                img = Image.open(image_path).convert('L')
                img_np = np.array(img, 'uint8')
                
                # Skip any corrupted or tiny images
                if img_np.size == 0 or img_np.shape[0] < 50 or img_np.shape[1] < 50:
                    print(f"Skipping invalid image: {image_path}")
                    continue
                
                # Apply image enhancement if needed
                img_np = cv2.equalizeHist(img_np)
                
                # Add to training data
                faces.append(img_np)
                ids.append(student_id)
                
                # Update progress
                progress["value"] = (i + 1) / total_images * 100
                student_name = student_dict.get(student_id, f"ID: {student_id}")
                status_var.set(f"Processing images for {student_name}")
                count_var.set(f"{i+1} / {total_images} images processed")
                root.update()
                
            except Exception as e:
                print(f"Error processing image {image_path}: {str(e)}")
                continue
        
        # Check if we have enough training data
        if len(faces) < 5:
            status_var.set("Error: Not enough valid face images found")
            root.update()
            root.after(3000, root.destroy)
            return False
        
        # Convert to numpy array for training
        ids = np.array(ids)
        
        # Update status
        status_var.set(f"Training model with {len(faces)} images...")
        root.update()
        
        # Create and train classifier with optimal parameters
        clf = cv2.face.LBPHFaceRecognizer_create(
            radius=1,             # Standard radius
            neighbors=8,          # Standard 8 neighbors
            grid_x=8,             # Standard grid
            grid_y=8,             # Standard grid
            threshold=80          # Lower threshold for more matches
        )
        clf.train(faces, ids)
        
        # Backup existing classifier
        if os.path.exists("classifier.xml"):
            backup_path = "classifier_backup.xml"
            shutil.copy2("classifier.xml", backup_path)
            print(f"Backed up existing classifier to {backup_path}")
        
        # Save the new classifier
        clf.write("classifier.xml")
        
        # Update status and close
        status_var.set(f"Successfully trained model with {len(faces)} images!")
        progress["value"] = 100
        root.update()
        root.after(3000, root.destroy)
        
        print(f"Training completed with {len(faces)} face images")
        return True
        
    except Exception as e:
        print(f"Error during training: {str(e)}")
        print(traceback.format_exc())
        try:
            status_var.set(f"Error: {str(e)}")
            root.update()
            root.after(3000, root.destroy)
        except:
            pass
        return False

def verify_database():
    """Check if the database has entries that match our training data IDs"""
    try:
        # Create db directory if it doesn't exist
        if not os.path.exists('db'):
            os.makedirs('db')
            
        # Connect to the database
        conn = sqlite3.connect('db/face_recognizer.db')
        cursor = conn.cursor()
        
        # Create table if it doesn't exist
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER UNIQUE,
            Name TEXT,
            Roll TEXT,
            Dep TEXT
        )
        ''')
        
        # Get list of unique student IDs from training data
        data_dir = "data"
        student_ids = set()
        if os.path.exists(data_dir):
            for img_name in os.listdir(data_dir):
                try:
                    id = int(img_name.split('.')[1])
                    student_ids.add(id)
                except:
                    pass
        
        # Compare with database entries
        missing_ids = []
        for id in student_ids:
            cursor.execute("SELECT student_id FROM student WHERE student_id=?", (id,))
            result = cursor.fetchone()
            if not result:
                missing_ids.append(id)
                
        if missing_ids:
            print(f"Missing database entries for IDs: {missing_ids}")
            # Add placeholder entries for missing IDs
            for id in missing_ids:
                cursor.execute('''
                INSERT OR IGNORE INTO student (student_id, Name, Roll, Dep)
                VALUES (?, ?, ?, ?)
                ''', (id, f"Student {id}", f"CS{id}", "Computer Science"))
                print(f"Added placeholder entry for ID: {id}")
                
            # Commit changes
            conn.commit()
            
        # Close the connection
        conn.close()
        
        return not missing_ids  # Return True if no missing IDs
        
    except Exception as e:
        print(f"Database verification error: {str(e)}")
        print(traceback.format_exc())
        return False

def create_gui():
    """Create a simple GUI for the retraining tool"""
    root = Tk()
    root.title("Face Recognition Maintenance")
    root.geometry("500x350")
    root.configure(bg="light blue")
    
    # Title
    Label(root, text="Face Recognition System Maintenance", 
          font=("times new roman", 16, "bold"), bg="light blue").pack(pady=20)
    
    # Status frame
    status_frame = tk.Frame(root, bg="white", bd=2, relief="ridge")
    status_frame.pack(pady=10, padx=20, fill="x")
    
    db_status = "Unknown"
    training_status = "Unknown"
    
    db_label = Label(status_frame, text=f"Database Status: {db_status}", 
                      font=("times new roman", 12), bg="white", anchor="w")
    db_label.pack(fill="x", padx=10, pady=5)
    
    training_label = Label(status_frame, text=f"Training Data Status: {training_status}", 
                            font=("times new roman", 12), bg="white", anchor="w")
    training_label.pack(fill="x", padx=10, pady=5)
    
    # Buttons
    Button(root, text="Check Database", font=("times new roman", 12, "bold"), 
           bg="green", fg="white", command=lambda: check_db(db_label)).pack(pady=10)
           
    Button(root, text="Verify Training Data", font=("times new roman", 12, "bold"), 
           bg="green", fg="white", command=lambda: check_training(training_label)).pack(pady=10)
           
    Button(root, text="Retrain Model", font=("times new roman", 12, "bold"), 
           bg="red", fg="white", command=retrain_model).pack(pady=10)
           
    Button(root, text="Exit", font=("times new roman", 12, "bold"), 
           bg="gray", fg="white", command=root.destroy).pack(pady=10)
    
    def check_db(label):
        if verify_database():
            label.config(text="Database Status: OK")
        else:
            label.config(text="Database Status: Fixed issues")
    
    def check_training(label):
        data_dir = "data"
        if not os.path.exists(data_dir) or len(os.listdir(data_dir)) == 0:
            label.config(text="Training Data Status: No data found")
            return
            
        valid = 0
        invalid = 0
        for img_name in os.listdir(data_dir):
            img_path = os.path.join(data_dir, img_name)
            if is_valid_image(img_path):
                valid += 1
            else:
                invalid += 1
        
        label.config(text=f"Training Data Status: {valid} valid, {invalid} invalid images")
    
    # Initial checks
    check_db(db_label)
    check_training(training_label)
    
    root.mainloop()

if __name__ == "__main__":
    print("Starting model retraining...")
    success = retrain_model()
    print(f"Retraining {'completed successfully' if success else 'failed'}") 