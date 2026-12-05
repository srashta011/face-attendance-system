import os
import cv2
import numpy as np
from config import DATASET_DIR, MODEL_PATH, VARIANCE_KEPT, FACE_SIZE
from preprocess import load_dataset
from eigenfaces import Eigenfaces


def save_eigenface_grid(model, path="models/eigenfaces.png", n=8):
    def to_tile(vec):
        img = vec.reshape(FACE_SIZE[1], FACE_SIZE[0])
        return cv2.normalize(img, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

    tiles = [to_tile(model.mean)] + [to_tile(c) for c in model.components[:n]]
    cv2.imwrite(path, np.hstack(tiles))


def train_model():
    print("Training eigenfaces model...")
    if not os.path.exists(DATASET_DIR):
        print("dataset folder not found! Run register_face.py first.")
        return

    X, names = load_dataset()
    if len(X) < 2:
        print("Not enough faces found! Re-capture with better lighting.")
        return

    model = Eigenfaces(VARIANCE_KEPT).fit(X, names)
    os.makedirs("models", exist_ok=True)
    model.save(MODEL_PATH)
    save_eigenface_grid(model)

    print(f"Trained on {len(X)} faces of {len(set(names))} people.")
    print(f"Kept {len(model.components)} eigenfaces "
          f"({model.explained:.0%} of the variation).")
    print("Saved models/eigenfaces.npz and models/eigenfaces.png")


if __name__ == "__main__":
    train_model()
