# FaceTrack – Face Recognition Attendance System 👤

**🔴 [Click here to view the Live Dashboard](https://face-attendance-system-web.streamlit.app/)**

A smart attendance system that uses OpenCV's Haar Cascade classifier for face detection and pixel-vector distance matching for face recognition. It recognizes known and unknown faces in real time from a webcam feed, displaying the identified person on screen. The project is designed around local-only processing: all face images and stored encodings remain on the local machine, with no external APIs used.

This project replaces traditional roll calls with a camera-based recognition workflow, storing all biometric data locally to ensure privacy.

> **📌 Note on the Live Demo:** The Streamlit Cloud link above showcases the interactive dashboard. Because cloud servers do not have access to a local webcam, the real-time face registration and recognition scripts must be run locally (see instructions below).

## 🚀 Features

- **Face Registration:** Register new students/users using a webcam; 20 images are captured per person.
- **Real-Time Recognition:** Face detection via Haar Cascade, with identity matching using Euclidean distance against stored face encodings, and a distance threshold to distinguish known from unknown faces.
- **On-Screen Identification:** Recognized faces are labelled with the person's name; unknown faces are labelled "Unknown".
- **Interactive Dashboard:** A Streamlit UI for viewing registered users and exporting data to CSV.
- **Data Export:** Export records directly to CSV.
- **100% Local Processing:** All face images and encodings stay on your local machine; no external APIs are used.

## 🛠️ Tech Stack

- **Computer Vision:** OpenCV (Haar Cascade face detection)
- **Recognition:** Pixel-vector comparison using NumPy (Euclidean distance)
- **Frontend/Dashboard:** Streamlit
- **Data Handling:** Pandas
- **Language:** Python 3.10

## 📂 Project Structure
face-attendance-system/
├── app.py # Streamlit dashboard
├── register_face.py # Script to capture and register new faces
├── train_opencv.py # Model training script (builds encodings.pkl)
├── recognize_opencv.py # Real-time recognition script
├── requirements.txt # Project dependencies
├── README.md # Documentation
└── .gitignore # Ignored files (including dataset/)

text

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/srashta011/face-attendance-system.git
cd face-attendance-system
2. Create a virtual environment
bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
3. Install dependencies
bash
pip install -r requirements.txt
🎯 How to Use (Locally)
Step 1: Register a Student
Run this script to capture face images using your webcam (20 images are saved to dataset/<name>_<roll>/).

bash
python register_face.py
Step 2: Train the Model
This detects faces with Haar Cascade, resizes each face ROI to 100×100, flattens it into a feature vector, and saves all vectors + names to models/encodings.pkl.

bash
python train_opencv.py
Step 3: Run Recognition
Start the real-time recognition script. Faces are detected via Haar Cascade and matched to the stored encodings using Euclidean distance, with a distance threshold for known/unknown classification. Recognized identities are displayed on screen.

bash
python recognize_opencv.py
Step 4: View the Dashboard
Launch the Streamlit dashboard to view registered users and export data to CSV.

bash
streamlit run app.py
🔒 Privacy & Security
All face images are stored locally in the dataset/ folder.

The dataset/ folder is excluded from Git via .gitignore to protect user privacy.

No biometric data is ever sent to an external server.

🚀 Future Improvements
Persist recognition results to a local SQLite database and display attendance records in the dashboard.

Replace pixel-distance matching with a deep-learning embedding model (e.g., FaceNet/ArcFace) for higher accuracy.

Implement liveness detection to prevent photo spoofing.

Add multi-camera support for larger classrooms/offices.

📄 License
This project is licensed under the MIT License.
