# FaceTrack - Face Recognition Attendance System

A smart attendance system using facial recognition technology. Built with Python, OpenCV, DeepFace, and Streamlit.

## Features

- Face registration using webcam
- Real-time face recognition
- Automatic attendance marking
- Interactive dashboard
- Attendance reports with CSV export
- SQLite database storage

## Tech Stack

- Python 3.10
- OpenCV - Face detection
- DeepFace - Face recognition
- Streamlit - Web dashboard
- SQLite - Database
- Pandas - Data handling

## Installation

1. Clone the repository
2. Create virtual environment:
   python -m venv venv
   venv\Scripts\activate
3. Install dependencies:
   pip install -r requirements.txt

## Usage

1. Register a student:
   python register_face.py
2. Train the model:
   python train_opencv.py
3. Mark attendance:
   python recognize_opencv.py
4. View dashboard:
   streamlit run app.py

## Project Structure

Face-Attendance-System/
├── app.py              # Dashboard
├── database.py         # Database operations
├── register_face.py    # Face registration
├── train_opencv.py     # Model training
├── recognize_opencv.py # Attendance marking
├── requirements.txt    # Dependencies
├── README.md           # Documentation
└── .gitignore          # Ignored files

## Privacy

- All face images stay on your local machine
- dataset/ folder is ignored by Git
- No data is sent to any external server

## License

MIT
