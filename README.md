# FaceTrack: Face Recognition Attendance System 👤

**🔴 [Click here to view the Live Dashboard](https://face-attendance-system-web.streamlit.app/)**

A classical computer vision attendance prototype that captures faces from a webcam, recognises registered students and records their attendance in SQLite, with a Streamlit dashboard for viewing records.

> **📌 Note:** Webcam capture, recognition and attendance marking run locally. The hosted dashboard does not use a webcam or receive your local records.

## 🏗️ Architecture & Workflow

1. **Registration:** OpenCV captures up to 20 images and saves the student in SQLite.
2. **Detection:** A Haar Cascade locates the face.
3. **Processing:** The face is converted to grayscale, resized to 100×100 and flattened into a vector.
4. **Recognition:** The closest stored vector is found using Euclidean distance with a threshold.
5. **Attendance:** A recognised student is marked present once per day.
6. **Presentation:** A Streamlit dashboard shows students, today's records and charts.

## 🛠️ Tech Stack

* **Language:** Python 3.10
* **Computer Vision:** OpenCV (Haar Cascade)
* **Matching:** NumPy (Euclidean distance on pixel values)
* **Database:** SQLite
* **Data Handling:** Pandas
* **Frontend:** Streamlit

## 📂 Project Structure

```text
face-attendance-system/
├── app.py                # Streamlit dashboard
├── database.py           # SQLite operations
├── register_face.py      # Captures faces and registers students
├── train_opencv.py       # Builds models/encodings.pkl
├── recognize_opencv.py   # Recognises faces and marks attendance
├── delete_student.py     # Deletes a student's database records
├── requirements.txt      # Project dependencies
├── .gitignore            # Excludes face data and database
├── LICENSE
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/srashta011/face-attendance-system.git
cd face-attendance-system
```

### 2. Create a virtual environment

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
pip install streamlit "opencv-python<5"
```

## 🎯 How to Run

**Step 1: Register a student** (press `s` to capture each image; avoid `_` in the roll number)

```bash
python register_face.py
```

**Step 2: Build the face encodings**

```bash
python train_opencv.py
```

**Step 3: Recognise faces and mark attendance** (press `q` to quit)

```bash
python recognize_opencv.py
```

**Step 4: Launch the dashboard**

```bash
streamlit run app.py
```

**Optional: Delete a student's database records**

```bash
python delete_student.py
```

Face images in `dataset/` and encodings in `models/` must be removed separately.

## 🔒 Privacy

When run locally, face data stays on your computer and is not sent to external services. It is not encrypted.


## 🚀 Future Improvements

* Tune the threshold using test data
* Require several consecutive matches
* Add in-app camera capture
* Compare with face embedding models

## 📄 License

This project is licensed under the MIT License.
