import os

FACE_SIZE = (100, 100)
DATASET_DIR = "dataset"
MODEL_PATH = os.path.join("models", "eigenfaces.npz")
THRESHOLD_PATH = os.path.join("models", "threshold.txt")
DEFAULT_THRESHOLD = 3000.0
VARIANCE_KEPT = 0.95
CONFIRM_FRAMES = 3


def read_threshold():
    try:
        with open(THRESHOLD_PATH) as f:
            return float(f.read().strip())
    except (OSError, ValueError):
        return DEFAULT_THRESHOLD
