# FaceTrack – Face Recognition Attendance System 👤

**🔴 [Click here to view the Live Dashboard](https://face-attendance-system-web.streamlit.app/)**

A smart, automated attendance system that uses **OpenCV's Haar Cascade classifier** for face detection and **pixel-vector distance matching** for face recognition. It logs attendance to a local SQLite database and visualizes records through an interactive Streamlit dashboard.

This project replaces traditional roll calls with a seamless, camera-based workflow, storing all data locally to ensure privacy.

> **📌 Note on the Live Demo:** The Streamlit Cloud link above showcases the **interactive dashboard, attendance logs, and CSV export**. Because cloud servers do not have access to a local webcam, the real-time face registration and recognition scripts must be run locally (see instructions below).

## 🚀 Features

- **Face Registration:** Easily register new students/users using a webcam.
- **Real-Time Recognition:** Face detection via Haar Cascade, with identity matching using Euclidean distance against stored face encodings.
- **Automated Attendance:** Instantly marks attendance in the database upon recognition.
- **Interactive Dashboard:** A clean Streamlit UI to view attendance stats and records.
- **Data Export:** Export attendance reports directly to CSV.
- **100% Privacy:** All face images and data stay on your local machine (no external APIs used).

## 🛠️ Tech Stack

- **Computer Vision:** OpenCV (Haar Cascade face detection)
- **Recognition:** Pixel-vector comparison using NumPy (Euclidean distance)
- **Frontend/Dashboard:** Streamlit
- **Database:** SQLite
- **Data Handling:** Pandas
- **Language:** Python 3.10

## 📂 Project Structure

```text
face-attendance-system/
├── app.py                  # Streamlit dashboard
├── database.py             # SQLite database operations
├── register_face.py        # Script to capture and register new faces
├── train_opencv.py         # Model training script (builds encodings.pkl)
├── recognize_opencv.py     # Real-time attendance marking script
├── requirements.txt        # Project dependencies
├── README.md               # Documentation
└── .gitignore              # Ignored files (including dataset/)
⚙️ Installation & Setup
1. Clone the repository

bash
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
Run this script to capture face images using your webcam.

bash
python register_face.py
Step 2: Train the Model
Train the recognition model on the newly captured images. This detects faces with Haar Cascade, resizes each face ROI to 100×100, flattens it into a feature vector, and saves all vectors + names to models/encodings.pkl.

bash
python train_opencv.py
Step 3: Mark Attendance
Start the real-time recognition script. Faces are detected via Haar Cascade, matched to the stored encodings using Euclidean distance (with a distance threshold for known/unknown classification), and attendance is automatically logged.

bash
python recognize_opencv.py
Step 4: View the Dashboard
Launch the Streamlit dashboard to view attendance records and export CSVs.

bash
streamlit run app.py
🔒 Privacy & Security
All face images are stored locally in the dataset/ folder.

The dataset/ folder is excluded from Git via .gitignore to protect user privacy.

No biometric data is ever sent to an external server.

🚀 Future Improvements
Replace pixel-distance matching with a deep-learning embedding model (e.g., FaceNet/ArcFace) for higher accuracy.

Implement liveness detection to prevent photo spoofing.

Add multi-camera support for larger classrooms/offices.

Integrate with cloud databases for remote access.

📄 License
This project is licensed under the MIT License.
