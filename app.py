import streamlit as st
import pandas as pd
from database import AttendanceDB
from datetime import datetime

db = AttendanceDB()

st.set_page_config(
    page_title="FaceTrack",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    .block-container {
        padding-top: 0rem !important;
        padding-bottom: 0rem !important;
        max-width: 100% !important;
    }
    
    .top-bar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.8rem 2.5rem;
        background: #f0f9ff;
        border-bottom: 2px solid #d4edda;
    }
    
    .logo {
        font-size: 1.3rem;
        font-weight: 700;
        color: #1a3c34;
    }
    
    .logo span {
        color: #2e7d32;
    }
    
    .nav-items {
        display: flex;
        gap: 1.5rem;
        align-items: center;
    }
    
    .nav-item {
        color: #4a7c6f;
        text-decoration: none;
        font-size: 0.9rem;
        font-weight: 500;
        padding: 0.4rem 0;
        border-bottom: 3px solid transparent;
        cursor: pointer;
        transition: all 0.2s ease;
    }
    
    .nav-item:hover {
        color: #1a3c34;
    }
    
    .nav-item.active {
        color: #1a3c34;
        border-bottom-color: #2e7d32;
    }
    
    .page {
        padding: 2rem 2.5rem 2.5rem 2.5rem;
        background: #f5fbfa;
        min-height: 70vh;
    }
    
    .page-title {
        font-size: 1.6rem;
        font-weight: 600;
        color: #1a3c34;
        margin: 0;
    }
    
    .page-desc {
        color: #6b9b8e;
        font-size: 0.9rem;
        margin-top: 0.2rem;
    }
    
    .row {
        display: flex;
        gap: 1rem;
        margin: 1.5rem 0;
        flex-wrap: wrap;
    }
    
    .box {
        background: white;
        border-radius: 14px;
        padding: 1.2rem 1.5rem;
        border: 1px solid #d4edda;
        flex: 1;
        min-width: 150px;
        box-shadow: 0 2px 8px rgba(46, 125, 50, 0.06);
    }
    
    .box-number {
        font-size: 1.8rem;
        font-weight: 700;
        color: #1a3c34;
    }
    
    .box-label {
        font-size: 0.8rem;
        color: #6b9b8e;
        margin-top: 0.1rem;
    }
    
    .card {
        background: white;
        border-radius: 14px;
        padding: 1.5rem;
        border: 1px solid #d4edda;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 8px rgba(46, 125, 50, 0.06);
    }
    
    .card-title {
        font-size: 0.95rem;
        font-weight: 600;
        color: #1a3c34;
        margin-bottom: 1rem;
    }
    
    .empty {
        text-align: center;
        padding: 2.5rem 1rem;
        color: #8ab3a6;
    }
    
    .empty-icon {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    .empty-text {
        font-size: 0.9rem;
    }
    
    .stButton > button {
        background: #2e7d32 !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.6rem 1.8rem !important;
        font-weight: 500 !important;
        font-size: 0.9rem !important;
        width: 100% !important;
        transition: all 0.2s ease !important;
    }
    
    .stButton > button:hover {
        background: #1b5e20 !important;
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(46, 125, 50, 0.25);
    }
    
    .stTextInput > div > div > input {
        border-radius: 10px !important;
        border: 1.5px solid #d4edda !important;
        padding: 0.6rem 1rem !important;
        font-size: 0.9rem !important;
        background: #fafffe !important;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #2e7d32 !important;
        box-shadow: 0 0 0 3px rgba(46, 125, 50, 0.12) !important;
    }
    
    .stSelectbox > div > div > div {
        border-radius: 10px !important;
        border: 1.5px solid #d4edda !important;
        background: #fafffe !important;
    }
    
    .stSuccess {
        background: #e8f5e9 !important;
        color: #1b5e20 !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.8rem 1rem !important;
        font-size: 0.9rem !important;
        border-left: 4px solid #2e7d32 !important;
    }
    
    .stInfo {
        background: #e3f2fd !important;
        color: #0d47a1 !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.8rem 1rem !important;
        font-size: 0.9rem !important;
        border-left: 4px solid #42a5f5 !important;
    }
    
    .stWarning {
        background: #fff8e1 !important;
        color: #e65100 !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.8rem 1rem !important;
        font-size: 0.9rem !important;
        border-left: 4px solid #ffb300 !important;
    }
    
    .stError {
        background: #ffebee !important;
        color: #c62828 !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.8rem 1rem !important;
        font-size: 0.9rem !important;
        border-left: 4px solid #e53935 !important;
    }
    
    .stDataFrame {
        border: 1px solid #d4edda !important;
        border-radius: 14px !important;
    }
    
    .footer {
        text-align: center;
        padding: 1.2rem;
        color: #8ab3a6;
        font-size: 0.75rem;
        border-top: 2px solid #d4edda;
        background: #f0f9ff;
    }
    
    .steps {
        font-size: 0.9rem;
        color: #4a7c6f;
        line-height: 2.2rem;
    }
    
    .steps code {
        background: #e8f5e9;
        padding: 2px 10px;
        border-radius: 6px;
        font-size: 0.8rem;
        color: #1b5e20;
    }
    
    .badge-pill {
        background: #d4edda;
        padding: 0.2rem 1rem;
        border-radius: 20px;
        font-size: 0.75rem;
        color: #1a3c34;
    }
    
    .start-card {
        text-align: center;
        padding: 2.5rem 1.5rem;
    }
    
    .start-icon {
        font-size: 3.5rem;
        margin-bottom: 0.5rem;
    }
    
    .start-title {
        font-size: 1.1rem;
        font-weight: 600;
        color: #1a3c34;
    }
    
    .start-desc {
        color: #6b9b8e;
        font-size: 0.9rem;
        margin-top: 0.2rem;
    }
    
    .stDateInput > div > div > input {
        border-radius: 10px !important;
        border: 1.5px solid #d4edda !important;
        padding: 0.6rem 1rem !important;
        background: #fafffe !important;
    }
    
    .stDownloadButton > button {
        background: #1a6b8a !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.6rem 1.8rem !important;
        font-weight: 500 !important;
        font-size: 0.9rem !important;
        width: 100% !important;
        transition: all 0.2s ease !important;
    }
    
    .stDownloadButton > button:hover {
        background: #0d4a6b !important;
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(26, 107, 138, 0.25);
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="top-bar">
    <div class="logo">🌿 Face<span>Track</span></div>
    <div class="nav-items">
        <span class="nav-item active">Dashboard</span>
        <span class="nav-item">Register</span>
        <span class="nav-item">Attendance</span>
        <span class="nav-item">Reports</span>
    </div>
</div>
""", unsafe_allow_html=True)

menu = st.radio("", ["Dashboard", "Register", "Attendance", "Reports"], index=0, label_visibility="collapsed", horizontal=True)

st.markdown('<div class="page">', unsafe_allow_html=True)

if menu == "Dashboard":
    students = db.get_all_students()
    today = db.get_attendance_today()
    total = len(students)
    present = len(today)
    rate = (present / total * 100) if total > 0 else 0

    st.markdown("""
    <div>
        <div class="page-title">Dashboard</div>
        <div class="page-desc">Overview of attendance and students</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="row">
        <div class="box">
            <div class="box-number">{total}</div>
            <div class="box-label">Total Students</div>
        </div>
        <div class="box">
            <div class="box-number" style="color:#2e7d32;">{present}</div>
            <div class="box-label">Present Today</div>
        </div>
        <div class="box">
            <div class="box-number" style="color:#1a6b8a;">{rate:.1f}%</div>
            <div class="box-label">Attendance Rate</div>
        </div>
        <div class="box">
            <div class="box-number" style="color:#b5654a;">{total - present}</div>
            <div class="box-label">Absent Today</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if today:
        st.markdown('<div class="card"><div class="card-title">Today\'s Attendance</div>', unsafe_allow_html=True)
        df = pd.DataFrame(today, columns=["Name", "Roll", "Time"])
        st.dataframe(df, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="card">
            <div class="empty">
                <div class="empty-icon">📋</div>
                <div class="empty-text">No attendance recorded today</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

elif menu == "Register":
    st.markdown("""
    <div>
        <div class="page-title">Register Student</div>
        <div class="page-desc">Add a new student to the system</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="card-title">Student Details</div>', unsafe_allow_html=True)
        
        name = st.text_input("Full Name", placeholder="Enter student name")
        roll = st.text_input("Roll Number", placeholder="Enter roll number")
        branch = st.selectbox("Branch", ["CSE", "ECE", "ME", "CE", "AI/ML", "DS"])
        year = st.selectbox("Year", [1, 2, 3, 4])
        
        if st.button("Register Student"):
            if name and roll:
                sid = db.add_student(name, roll, branch, year)
                if sid:
                    st.success(f"Student {name} registered successfully")
                    st.info("Run: python register_face.py to capture face images")
                else:
                    st.error("Student with this roll number already exists")
            else:
                st.warning("Please fill all fields")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-title">Registration Steps</div>
            <div class="steps">
                1. Fill student details<br>
                2. Click Register Student<br>
                3. Run <code>python register_face.py</code><br>
                4. Capture 20 face images<br>
                5. Run <code>python train_opencv.py</code>
            </div>
            <div style="margin-top:1rem;padding-top:1rem;border-top:1px solid #d4edda;">
                <div style="font-size:0.8rem;color:#6b9b8e;">Already have students?</div>
                <div style="font-size:0.8rem;color:#6b9b8e;">View them in the Dashboard</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

elif menu == "Attendance":
    st.markdown("""
    <div>
        <div class="page-title">Mark Attendance</div>
        <div class="page-desc">Real-time face recognition</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("""
        <div class="card start-card">
            <div class="start-icon">👤</div>
            <div class="start-title">Face Recognition</div>
            <div class="start-desc">Camera will open and recognize faces</div>
            <div style="margin-top:1rem;">
                <span class="badge-pill">Press 'q' to quit</span>
            </div>
            <div style="margin-top:1rem;font-size:0.8rem;color:#6b9b8e;">
                Make sure your face is clearly visible
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="card-title">Start Recognition</div>', unsafe_allow_html=True)
        
        if st.button("Start Recognition"):
            st.success("Recognition running...")
            st.info("Execute: python recognize_opencv.py")
        
        st.caption("Ensure good lighting for better results")
        st.markdown('</div>', unsafe_allow_html=True)

elif menu == "Reports":
    st.markdown("""
    <div>
        <div class="page-title">Reports</div>
        <div class="page-desc">View and download attendance data</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">Attendance Report</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        selected_date = st.date_input("Select Date", datetime.now())
    
    with col2:
        students = db.get_all_students()
        student_names = ["All"] + [s[2] for s in students]
        filter_student = st.selectbox("Filter by Student", student_names)

    if st.button("Generate Report"):
        data = db.get_attendance_today()
        if data:
            df = pd.DataFrame(data, columns=["Name", "Roll Number", "Time"])
            
            if filter_student != "All":
                df = df[df["Name"] == filter_student]
            
            st.markdown(f"### Found {len(df)} records")
            st.dataframe(df, use_container_width=True)
            
            csv = df.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name=f"attendance_{selected_date}.csv",
                mime="text/csv"
            )
        else:
            st.info("No attendance records found for this date")
    
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    FaceTrack · Face Recognition Attendance System
</div>
""", unsafe_allow_html=True)

db.close()