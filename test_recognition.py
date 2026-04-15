import cv2
import os
import numpy as np
from PIL import Image
import sqlite3

def test_classifier():
    print("Testing face recognition classifier...")
    
    # Check if classifier exists
    if not os.path.exists("classifier.xml"):
        print("ERROR: classifier.xml not found")
        return False
        
    # Load the LBPH face recognizer
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    try:
        recognizer.read("classifier.xml")
        print("Successfully loaded classifier.xml")
    except Exception as e:
        print(f"ERROR loading classifier: {e}")
        return False
    
    # Test with a sample image from our dataset
    data_dir = "data"
    if not os.path.exists(data_dir):
        print(f"ERROR: Data directory '{data_dir}' not found")
        return False
        
    # Get all image files for ID 25344
    test_files = []
    for file in os.listdir(data_dir):
        if file.startswith("user.25344."):
            test_files.append(os.path.join(data_dir, file))
            
    if not test_files:
        print("ERROR: No test images found for ID 25344")
        return False
        
    # Select a few images to test
    test_count = min(5, len(test_files))
    test_images = test_files[:test_count]
    print(f"Testing with {test_count} images...")
    
    # Try to recognize each image
    success_count = 0
    confidence_sum = 0
    
    for img_path in test_images:
        # Load and preprocess image
        img = Image.open(img_path).convert('L')  # Convert to grayscale
        img_np = np.array(img, 'uint8')
        
        # Predict
        try:
            id, confidence = recognizer.predict(img_np)
            confidence_value = int(100 * (1 - confidence/300))
            print(f"Image: {os.path.basename(img_path)}")
            print(f"  → Predicted ID: {id}, Confidence: {confidence_value}%")
            
            if id == 25344:
                success_count += 1
                confidence_sum += confidence_value
                print("  → CORRECT MATCH")
            else:
                print("  → INCORRECT ID")
        except Exception as e:
            print(f"Error predicting {img_path}: {e}")
            
    # Report results
    if success_count > 0:
        accuracy = (success_count / test_count) * 100
        avg_confidence = confidence_sum / success_count
        print(f"\nResults: {success_count}/{test_count} images correctly identified ({accuracy:.1f}%)")
        print(f"Average confidence: {avg_confidence:.1f}%")
    else:
        print("\nFAILED: No images were correctly identified")
        
    # Try to load and display one of the training images
    try:
        # Load a test image
        test_img_path = test_images[0]
        test_img = cv2.imread(test_img_path)
        
        # Load the face cascade classifier
        face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
        if face_cascade.empty():
            print("ERROR: Failed to load haarcascade_frontalface_default.xml")
        else:
            print("Successfully loaded face cascade classifier")
            
            # Convert to grayscale
            gray = cv2.cvtColor(test_img, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(30, 30))
            print(f"Detected {len(faces)} face(s) in test image")
            
    except Exception as e:
        print(f"Error loading test image: {e}")
        
    # Check database connection
    try:
        conn = sqlite3.connect("db/face_recognizer.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM student WHERE student_id=25344")
        result = cursor.fetchone()
        
        if result:
            print(f"\nDatabase record found for ID 25344: {result}")
        else:
            print("\nERROR: No database record found for ID 25344")
            
        conn.close()
    except Exception as e:
        print(f"Database connection error: {e}")
        
    return True

if __name__ == "__main__":
    test_classifier()
    
    print("\nPress Enter to exit...")
    input() 