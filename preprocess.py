import os
import cv2
import numpy as np
from config import FACE_SIZE, DATASET_DIR

_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


def detect_faces(gray):
    return _cascade.detectMultiScale(gray, 1.3, 5)


def face_vector(gray, box):
    x, y, w, h = box
    roi = cv2.resize(gray[y:y + h, x:x + w], FACE_SIZE)
    roi = cv2.equalizeHist(roi)
    return roi.flatten().astype(np.float32)


def _sort_key(filename):
    stem = os.path.splitext(filename)[0]
    return (0, int(stem)) if stem.isdigit() else (1, stem)


def load_dataset(dataset_dir=DATASET_DIR):
    X, names = [], []
    for person in sorted(os.listdir(dataset_dir)):
        folder = os.path.join(dataset_dir, person)
        if not os.path.isdir(folder):
            continue
        for img_file in sorted(os.listdir(folder), key=_sort_key):
            if not img_file.lower().endswith((".jpg", ".jpeg", ".png")):
                continue
            image = cv2.imread(os.path.join(folder, img_file))
            if image is None:
                continue
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            faces = detect_faces(gray)
            if len(faces) == 0:
                print(f"  no face: {person}/{img_file}")
                continue
            X.append(face_vector(gray, faces[0]))
            names.append(person)
    return np.array(X, dtype=np.float32), names
