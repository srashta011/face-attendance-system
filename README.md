# FaceTrack – Face Recognition Attendance Prototype

**[Live dashboard](https://face-attendance-system-web.streamlit.app/)**

A classical computer vision prototype that detects faces with OpenCV's Haar Cascade and recognises them by comparing grayscale pixel values using Euclidean distance. It includes a Streamlit dashboard backed by SQLite.

> **Status:** Face recognition and the dashboard currently work separately. Recognition results are not yet saved as attendance.

## Features

**Face recognition (local scripts)**
- Captures up to 20 webcam images per person
- Detects faces using Haar Cascade
- Shows the matched name or "Unknown" on screen

**Dashboard**
- Registers student details in SQLite
- Lists students and today's attendance records
- Filters records by student
- Exports today's records to CSV
- Shows summary metrics and charts

## Tech Stack

Python, OpenCV, NumPy, SQLite, Streamlit, Pandas

## Project Structure

```text
face-attendance-system/
├── app.py               # Streamlit dashboard
├── database.py          # SQLite database operations
├── register_face.py     # Captures face images
├── train_opencv.py      # Saves face pixel vectors
├── delete_student.py    # Deletes a student's database records
├── recognize_opencv.py  # Real-time recognition
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Setup

```bash
git clone https://github.com/srashta011/face-attendance-system.git
cd face-attendance-system
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
pip install streamlit "opencv-python<5"
```

## Usage

```bash
python register_face.py       # 1. Press 's' to capture each image
python train_opencv.py        # 2. Build models/encodings.pkl
python recognize_opencv.py    # 3. Recognise faces; press 'q' to quit
streamlit run app.py          # Dashboard
```

## How Recognition Works

Each detected face is converted to grayscale, resized to 100×100 and flattened into 10,000 values. A live face is matched to the stored vector with the smallest Euclidean distance, subject to a threshold. No deep learning is used.

## Privacy

When run locally, face images and pixel data are stored on your computer and are not sent to external services. They are not encrypted. The webcam scripts do not run on the hosted dashboard.

## Limitations

- Recognition is not connected to attendance recording
- The matching threshold and accuracy have not been evaluated
- Raw-pixel matching is sensitive to lighting and pose
- No liveness detection
- The date filter does not yet change the results

## Future Improvements

- Save recognised students' attendance to the database
- Add in-browser camera capture
- Evaluate accuracy and tune the threshold
- Compare with face embedding models

## License

MIT
