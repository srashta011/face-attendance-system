import cv2
import pickle
import numpy as np
from database import AttendanceDB

def mark_by_roll(db, roll):
    for student in db.get_all_students():
        if student[2] == roll:
            if db.mark_attendance(student[0]):
                print(f"Attendance marked for roll {roll}")
            else:
                print(f"Roll {roll} is already marked today")
            return
    print(f"Roll {roll} is not in the database")

def recognize_face():
    try:
        with open('models/encodings.pkl', 'rb') as f:
            data = pickle.load(f)
            known_encodings = data["encodings"]
            known_names = data["names"]
        print("Model loaded successfully!")
    except:
        print("No trained model found. Run train_opencv.py first.")
        return
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera")
        return
    
    print("Press 'q' to quit")
    
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    
    db = AttendanceDB()
    handled = set()  # rolls already processed in this session
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        for (x, y, w, h) in faces:
            face_roi = gray[y:y+h, x:x+w]
            face_roi = cv2.resize(face_roi, (100, 100))
            features = face_roi.flatten()
            
            best_match = None
            best_dist = float('inf')
            
            for i, known in enumerate(known_encodings):
                # Convert before subtracting so negative values don't wrap around
                diff = features.astype(np.float32) - known.astype(np.float32)
                dist = np.linalg.norm(diff)
                if dist < best_dist:
                    best_dist = dist
                    best_match = i
            
            # Temporary: used to choose a threshold
            if best_match is not None:
                print(f"closest: {known_names[best_match]}  distance: {best_dist:.0f}")
            
            if best_match is not None and best_dist < 10000:
                name, roll = known_names[best_match].rsplit('_', 1)
                if roll not in handled:
                    mark_by_roll(db, roll)
                    handled.add(roll)
                cv2.putText(frame, f"Hello {name}!", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            else:
                cv2.putText(frame, "Unknown", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)
        
        cv2.imshow('Face Recognition Attendance', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    db.close()
    cv2.destroyAllWindows()
    print("Attendance session ended.")

if __name__ == "__main__":
    recognize_face()
