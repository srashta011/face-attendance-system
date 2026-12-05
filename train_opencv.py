import os
import pickle
import numpy as np
import cv2

def get_face_features(image_path):
    image = cv2.imread(image_path)
    if image is None:
        return None
    
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    
    if len(faces) == 0:
        return None
    
    (x, y, w, h) = faces[0]
    face_roi = gray[y:y+h, x:x+w]
    face_roi = cv2.resize(face_roi, (100, 100))
    features = face_roi.flatten()
    return features

def train_model():
    print("Training model with OpenCV...")
    
    known_faces = []
    known_names = []
    
    if not os.path.exists('dataset'):
        print("dataset folder not found!")
        return
    
    for person in os.listdir('dataset'):
        person_folder = os.path.join('dataset', person)
        if not os.path.isdir(person_folder):
            continue
        
        print(f"Processing: {person}")
        
        for img_file in os.listdir(person_folder):
            if not img_file.endswith(('.jpg', '.jpeg', '.png')):
                continue
            
            img_path = os.path.join(person_folder, img_file)
            features = get_face_features(img_path)
            
            if features is not None:
                known_faces.append(features)
                known_names.append(person)
                print(f"  ✅ Processed: {img_file}")
            else:
                print(f"  ❌ No face: {img_file}")
    
    if not known_faces:
        print("No faces found! Try re-capturing with better lighting.")
        return
    
    data = {
        "encodings": known_faces,
        "names": known_names
    }
    
    os.makedirs('models', exist_ok=True)
    with open('models/encodings.pkl', 'wb') as f:
        pickle.dump(data, f)
    
    print(f"✅ Trained on {len(known_faces)} faces!")

if __name__ == "__main__":
    train_model()
