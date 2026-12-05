import cv2
import os
from database import AttendanceDB

def capture_faces():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    
    folder = f"dataset/{name}_{roll}"
    if os.path.exists(folder):
        print("Student already registered!")
        return
    
    os.makedirs(folder)
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera")
        return
    
    print("Look at camera. Press 's' to capture, 'q' to quit")
    
    count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        cv2.putText(frame, f"Captured: {count}/20", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow('Register Face - Press s to capture, q to quit', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('s') and count < 20:
            cv2.imwrite(f"{folder}/{count}.jpg", frame)
            count += 1
            print(f"Captured: {count}/20")
            if count == 20:
                print("20 images captured!")
                break
        elif key == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print(f"Student {name} registered! {count} images saved.")

    if count > 0:
        db = AttendanceDB()
        db.add_student(name, roll, None, None)  # ignored if roll already exists
        db.close()


if __name__ == "__main__":
    capture_faces()
    cap.release()
    cv2.destroyAllWindows()
    print(f"Student {name} registered! {count} images saved.")

if __name__ == "__main__":
    capture_faces()
