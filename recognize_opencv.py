import cv2
from database import AttendanceDB
from config import MODEL_PATH, CONFIRM_FRAMES, read_threshold
from preprocess import detect_faces, face_vector
from eigenfaces import Eigenfaces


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
        model = Eigenfaces.load(MODEL_PATH)
        print("Model loaded successfully!")
    except OSError:
        print("No trained model found. Run train_opencv.py first.")
        return

    threshold = read_threshold()
    print(f"Using threshold {threshold:.0f} (run evaluate.py to tune it)")

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera")
        return
    print("Press 'q' to quit")

    db = AttendanceDB()
    handled = set()
    streak = {}

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        seen_now = set()

        for box in detect_faces(gray):
            x, y, w, h = box
            person, dist = model.match(face_vector(gray, box))

            if dist < threshold:
                name, roll = person.rsplit("_", 1)
                seen_now.add(roll)
                streak[roll] = streak.get(roll, 0) + 1
                if streak[roll] >= CONFIRM_FRAMES and roll not in handled:
                    mark_by_roll(db, roll)
                    handled.add(roll)
                label, color = f"{name} ({dist:.0f})", (0, 255, 0)
            else:
                label, color = f"Unknown ({dist:.0f})", (0, 0, 255)

            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
            cv2.putText(frame, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        streak = {r: c for r, c in streak.items() if r in seen_now}

        cv2.imshow("Face Recognition Attendance", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    db.close()
    cv2.destroyAllWindows()
    print("Attendance session ended.")


if __name__ == "__main__":
    recognize_face()
