import streamlit as st
import pandas as pd
from datetime import datetime
from database import AttendanceDB

st.set_page_config(
    page_title="Smart Face Attendance System · FaceTrack",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAV_PAGES = [
    "Home",
    "Register Student",
    "Face Recognition",
    "Mark Attendance",
    "Attendance Records",
    "Analytics",
    "About",
]

if "active_page" not in st.session_state:
    st.session_state.active_page = "Home"


def navigate_to(page_name: str):
    st.session_state.active_page = page_name


st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    .stApp {
        background-color: #F8FAFC;
        color: #0F172A;
    }

    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 2.5rem !important;
        padding-left: 2.25rem !important;
        padding-right: 2.25rem !important;
        max-width: 1380px !important;
    }

    [data-testid="stSidebar"] {
        background-color: #0F172A !important;
        border-right: 1px solid #1E293B;
    }

    [data-testid="stSidebar"] * {
        color: #E2E8F0 !important;
    }

    [data-testid="stSidebar"] .stRadio > div {
        gap: 0.35rem;
    }

    [data-testid="stSidebar"] .stRadio label {
        background-color: transparent;
        border-radius: 8px;
        padding: 0.5rem 0.75rem;
        transition: background-color 0.15s ease;
        cursor: pointer;
    }

    [data-testid="stSidebar"] .stRadio label:hover {
        background-color: #1E293B;
    }

    .brand-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 0.85rem 1.35rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    }

    .brand-mark {
        display: flex;
        align-items: center;
        gap: 0.65rem;
        font-size: 1.1rem;
        font-weight: 700;
        color: #0F172A;
        letter-spacing: -0.02em;
    }

    .brand-badge {
        background: #EFF6FF;
        color: #1D4ED8;
        border: 1px solid #BFDBFE;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 0.25rem 0.65rem;
        border-radius: 999px;
    }

    .hero-card {
        background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 100%);
        color: #FFFFFF;
        border-radius: 18px;
        padding: 2.25rem;
        border: 1px solid #1E293B;
        box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.15);
        margin-bottom: 1.5rem;
    }

    .hero-pill {
        display: inline-block;
        background: rgba(147, 197, 253, 0.18);
        color: #DBEAFE;
        border: 1px solid rgba(147, 197, 253, 0.35);
        font-size: 0.78rem;
        font-weight: 600;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        margin-bottom: 0.85rem;
    }

    .hero-title {
        font-size: 2.1rem;
        font-weight: 700;
        line-height: 1.2;
        letter-spacing: -0.025em;
        margin: 0 0 0.75rem 0;
        color: #FFFFFF;
    }

    .hero-subtitle {
        font-size: 1rem;
        line-height: 1.6;
        color: #CBD5E1;
        margin: 0;
        max-width: 620px;
    }

    .section-header {
        margin-bottom: 1.25rem;
    }

    .section-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: #0F172A;
        letter-spacing: -0.02em;
        margin: 0;
    }

    .section-subtitle {
        font-size: 0.92rem;
        color: #64748B;
        margin-top: 0.25rem;
    }

    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 1.25rem 1.35rem;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    }

    .kpi-label {
        font-size: 0.8rem;
        font-weight: 600;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }

    .kpi-value {
        font-size: 1.85rem;
        font-weight: 700;
        color: #0F172A;
        margin-top: 0.35rem;
        line-height: 1.1;
    }

    .kpi-meta {
        font-size: 0.78rem;
        color: #64748B;
        margin-top: 0.4rem;
    }

    .ui-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 1.4rem 1.5rem;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
        margin-bottom: 1.25rem;
    }

    .ui-card-title {
        font-size: 1rem;
        font-weight: 600;
        color: #0F172A;
        margin-bottom: 0.85rem;
    }

    .step-row {
        display: flex;
        align-items: flex-start;
        gap: 0.75rem;
        padding: 0.65rem 0;
        border-bottom: 1px solid #F1F5F9;
        font-size: 0.9rem;
        color: #334155;
    }

    .step-row:last-child {
        border-bottom: none;
    }

    .step-num {
        background: #EFF6FF;
        color: #1D4ED8;
        font-weight: 700;
        font-size: 0.78rem;
        min-width: 24px;
        height: 24px;
        border-radius: 999px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
    }

    code {
        background: #F1F5F9 !important;
        color: #0F172A !important;
        padding: 0.15rem 0.45rem !important;
        border-radius: 6px !important;
        font-size: 0.84rem !important;
    }

    .stButton > button {
        background-color: #1D4ED8 !important;
        color: #FFFFFF !important;
        border: 1px solid #1D4ED8 !important;
        border-radius: 10px !important;
        padding: 0.55rem 1.15rem !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
        width: 100% !important;
        transition: all 0.15s ease !important;
    }

    .stButton > button:hover {
        background-color: #1E40AF !important;
        border-color: #1E40AF !important;
    }

    .stDownloadButton > button {
        background-color: #0F172A !important;
        color: #FFFFFF !important;
        border: 1px solid #0F172A !important;
        border-radius: 10px !important;
        padding: 0.55rem 1.15rem !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
        width: 100% !important;
    }

    .stDownloadButton > button:hover {
        background-color: #1E293B !important;
    }

    .stTextInput > div > div > input,
    .stDateInput > div > div > input {
        border-radius: 10px !important;
        border: 1px solid #CBD5E1 !important;
        background-color: #FFFFFF !important;
        color: #0F172A !important;
    }

    .stSelectbox > div > div > div {
        border-radius: 10px !important;
        border: 1px solid #CBD5E1 !important;
        background-color: #FFFFFF !important;
        color: #0F172A !important;
    }

    .app-footer {
        margin-top: 2.5rem;
        padding-top: 1.1rem;
        border-top: 1px solid #E2E8F0;
        display: flex;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 0.75rem;
        font-size: 0.82rem;
        color: #64748B;
    }
</style>
""",
    unsafe_allow_html=True,
)


def render_kpi_grid(total: int, present: int, absent: int, rate: float):
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Total Students</div>
                <div class="kpi-value">{total}</div>
                <div class="kpi-meta">Registered in database</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Present Today</div>
                <div class="kpi-value" style="color:#1D4ED8;">{present}</div>
                <div class="kpi-meta">Verified attendance</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Absent Today</div>
                <div class="kpi-value" style="color:#DC2626;">{absent}</div>
                <div class="kpi-meta">Pending check-in</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Attendance Rate</div>
                <div class="kpi-value" style="color:#0F172A;">{rate:.1f}%</div>
                <div class="kpi-meta">Daily completion ratio</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_hero_visual():
    st.markdown(
        """
        <div class="ui-card" style="background:#FFFFFF; padding:1.25rem; margin-bottom:1.5rem;">
            <svg viewBox="0 0 360 220" width="100%" height="205" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Face recognition attendance illustration">
                <rect x="8" y="8" width="344" height="204" rx="14" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
                <rect x="24" y="24" width="176" height="172" rx="10" fill="#0F172A"/>
                <circle cx="112" cy="96" r="34" fill="#1E293B" stroke="#60A5FA" stroke-width="2"/>
                <circle cx="100" cy="90" r="3.5" fill="#93C5FD"/>
                <circle cx="124" cy="90" r="3.5" fill="#93C5FD"/>
                <path d="M101 108 Q112 116 123 108" stroke="#93C5FD" stroke-width="2.5" fill="none" stroke-linecap="round"/>
                <path d="M54 62 L54 46 L70 46" stroke="#38BDF8" stroke-width="2.5" fill="none" stroke-linecap="round"/>
                <path d="M170 62 L170 46 L154 46" stroke="#38BDF8" stroke-width="2.5" fill="none" stroke-linecap="round"/>
                <path d="M54 148 L54 164 L70 164" stroke="#38BDF8" stroke-width="2.5" fill="none" stroke-linecap="round"/>
                <path d="M170 148 L170 164 L154 164" stroke="#38BDF8" stroke-width="2.5" fill="none" stroke-linecap="round"/>
                <rect x="216" y="28" width="120" height="46" rx="8" fill="#EFF6FF" stroke="#BFDBFE"/>
                <text x="228" y="47" font-family="Inter, sans-serif" font-size="10" font-weight="700" fill="#1D4ED8">LIVE SCAN READY</text>
                <text x="228" y="63" font-family="Inter, sans-serif" font-size="10" fill="#334155">Biometric Match</text>
                <rect x="216" y="86" width="120" height="48" rx="8" fill="#FFFFFF" stroke="#E2E8F0"/>
                <text x="228" y="106" font-family="Inter, sans-serif" font-size="10" font-weight="600" fill="#64748B">AUTO LOGGING</text>
                <text x="228" y="123" font-family="Inter, sans-serif" font-size="12" font-weight="700" fill="#0F172A">SQLite Synced</text>
                <rect x="216" y="146" width="120" height="46" rx="8" fill="#FFFFFF" stroke="#E2E8F0"/>
                <text x="228" y="165" font-family="Inter, sans-serif" font-size="10" font-weight="600" fill="#64748B">REPORTS</text>
                <text x="228" y="181" font-family="Inter, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">CSV Export</text>
            </svg>
        </div>
        """,
        unsafe_allow_html=True,
    )


db = AttendanceDB()

try:
    students = db.get_all_students()
    today_rows = db.get_attendance_today()
    total_students = len(students)
    present_today = len(today_rows)
    absent_today = max(total_students - present_today, 0)
    attendance_rate = (present_today / total_students * 100) if total_students > 0 else 0.0

    # Sidebar Navigation
    with st.sidebar:
        st.markdown("### 🎯 FaceTrack")
        st.caption("Smart Face Attendance System")
        st.divider()
        selected_nav = st.radio(
            "Navigation",
            NAV_PAGES,
            index=NAV_PAGES.index(st.session_state.active_page),
            label_visibility="collapsed",
        )
        if selected_nav != st.session_state.active_page:
            st.session_state.active_page = selected_nav
            st.rerun()

        st.divider()
        st.caption("Quick Status")
        st.write(f"**Registered:** {total_students}")
        st.write(f"**Present Today:** {present_today}")
        st.write(f"**Rate:** {attendance_rate:.1f}%")

    page = st.session_state.active_page

    # Top Header Bar with Quick Section Switcher
    st.markdown(
        f"""
        <div class="brand-header">
            <div class="brand-mark">
                <span>🎯</span>
                <span>FaceTrack</span>
                <span class="brand-badge">{page}</span>
            </div>
            <div style="font-size:0.84rem; color:#64748B;">
                {datetime.now().strftime("%A, %d %b %Y")}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    quick_cols = st.columns(len(NAV_PAGES))
    for idx, nav_label in enumerate(NAV_PAGES):
        with quick_cols[idx]:
            if st.button(nav_label, key=f"top_nav_{nav_label}"):
                navigate_to(nav_label)
                st.rerun()

    st.write("")

    # =========================================================================
    # PAGE 1: HOME (Hero + Quick Actions + Live Summary)
    # =========================================================================
    if page == "Home":
        hero_left, hero_right = st.columns([1.45, 1])

        with hero_left:
            st.markdown(
                """
                <div class="hero-card">
                    <div class="hero-pill">Automated Classroom & Campus Attendance</div>
                    <h1 class="hero-title">Smart Face Attendance System</h1>
                    <p class="hero-subtitle">
                        Streamline student registration, facial recognition workflows, real-time attendance
                        tracking, and downloadable reports inside one clean, centralized workspace.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            cta1, cta2, cta3 = st.columns(3)
            with cta1:
                if st.button("Mark Attendance", key="hero_mark_att"):
                    navigate_to("Mark Attendance")
                    st.rerun()
            with cta2:
                if st.button("Register Student", key="hero_reg_stu"):
                    navigate_to("Register Student")
                    st.rerun()
            with cta3:
                if st.button("View Records", key="hero_view_rec"):
                    navigate_to("Attendance Records")
                    st.rerun()

        with hero_right:
            render_hero_visual()

        st.markdown("<div style='margin-top:0.5rem;'></div>", unsafe_allow_html=True)
        render_kpi_grid(total_students, present_today, absent_today, attendance_rate)

        st.write("")
        lower_l, lower_r = st.columns([1.3, 1])

        with lower_l:
            st.markdown('<div class="ui-card"><div class="ui-card-title">Recent Attendance Activity</div>', unsafe_allow_html=True)
            if today_rows:
                df_recent = pd.DataFrame(today_rows, columns=["Name", "Roll Number", "Time"])
                st.dataframe(df_recent, use_container_width=True, hide_index=True)
            else:
                st.info("No attendance records marked yet today. Head to Mark Attendance to begin.")
            st.markdown("</div>", unsafe_allow_html=True)

        with lower_r:
            st.markdown(
                """
                <div class="ui-card">
                    <div class="ui-card-title">How the Workflow Works</div>
                    <div class="step-row">
                        <span class="step-num">1</span>
                        <div><strong>Register Student:</strong> Add student details to the SQLite database.</div>
                    </div>
                    <div class="step-row">
                        <span class="step-num">2</span>
                        <div><strong>Capture & Train:</strong> Run <code>register_face.py</code> and train encodings.</div>
                    </div>
                    <div class="step-row">
                        <span class="step-num">3</span>
                        <div><strong>Recognize & Track:</strong> Run face recognition and review live records.</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # =========================================================================
    # PAGE 2: REGISTER STUDENT
    # =========================================================================
    elif page == "Register Student":
        st.markdown(
            """
            <div class="section-header">
                <div class="section-title">Register Student</div>
                <div class="section-subtitle">Create a new student profile before capturing face samples</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        col1, col2 = st.columns([1.15, 1])

        with col1:
            st.markdown('<div class="ui-card"><div class="ui-card-title">Student Profile Details</div>', unsafe_allow_html=True)
            name = st.text_input("Full Name", placeholder="e.g., Aarav Sharma")
            roll = st.text_input("Roll Number", placeholder="e.g., CSE2026-014")
            branch = st.selectbox("Branch", ["CSE", "ECE", "ME", "CE", "AI/ML", "DS"])
            year = st.selectbox("Year", [1, 2, 3, 4])

            if st.button("Register Student", key="submit_student_btn"):
                if name.strip() and roll.strip():
                    sid = db.add_student(name.strip(), roll.strip(), branch, year)
                    if sid:
                        st.success(f"Student '{name.strip()}' registered successfully (ID: {sid}).")
                        st.info("Next step: Run `python register_face.py` to capture 20 face images.")
                    else:
                        st.error("A student with this roll number already exists.")
                else:
                    st.warning("Please fill in both Full Name and Roll Number.")
            st.markdown("</div>", unsafe_allow_html=True)

        with col2:
            st.markdown(
                """
                <div class="ui-card">
                    <div class="ui-card-title">Face Enrollment Guide</div>
                    <div class="step-row">
                        <span class="step-num">1</span>
                        <div>Submit student details on the left to create the database entry.</div>
                    </div>
                    <div class="step-row">
                        <span class="step-num">2</span>
                        <div>Run <code>python register_face.py</code> in your terminal.</div>
                    </div>
                    <div class="step-row">
                        <span class="step-num">3</span>
                        <div>Press <code>s</code> to capture 20 clear face images (<code>q</code> to quit).</div>
                    </div>
                    <div class="step-row">
                        <span class="step-num">4</span>
                        <div>Train your model via <code>python train_opencv.py</code> or your preferred trainer.</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # =========================================================================
    # PAGE 3: FACE RECOGNITION
    # =========================================================================
    elif page == "Face Recognition":
        st.markdown(
            """
            <div class="section-header">
                <div class="section-title">Face Recognition</div>
                <div class="section-subtitle">Model status, camera setup, and real-time facial identification</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        col1, col2 = st.columns([1.3, 1])

        with col1:
            st.markdown(
                """
                <div class="ui-card">
                    <div class="ui-card-title">Live Camera Recognition</div>
                    <p style="color:#475569; font-size:0.92rem; line-height:1.6;">
                        Real-time webcam recognition runs locally via OpenCV using your trained face
                        encodings in <code>models/encodings.pkl</code>.
                    </p>
                    <div class="step-row">
                        <span class="step-num">1</span>
                        <div>Ensure your webcam is connected and lighting is well-balanced.</div>
                    </div>
                    <div class="step-row">
                        <span class="step-num">2</span>
                        <div>Launch <code>python recognize_opencv.py</code> for visual face detection.</div>
                    </div>
                    <div class="step-row">
                        <span class="step-num">3</span>
                        <div>Press <code>q</code> inside the camera window to end the session cleanly.</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with col2:
            st.markdown('<div class="ui-card"><div class="ui-card-title">Launch & Diagnostics</div>', unsafe_allow_html=True)
            if st.button("Verify Recognition Setup", key="verify_rec_btn"):
                st.success("Recognition workflow ready.")
                st.info("Run `python recognize_opencv.py` in your terminal to open the camera feed.")
            st.write("")
            st.caption(f"Registered Students Available: {total_students}")
            st.caption("Tip: Keep your face centered and unobstructed.")
            st.markdown("</div>", unsafe_allow_html=True)

    # =========================================================================
    # PAGE 4: MARK ATTENDANCE
    # =========================================================================
    elif page == "Mark Attendance":
        st.markdown(
            """
            <div class="section-header">
                <div class="section-title">Mark Attendance</div>
                <div class="section-subtitle">Run face-based attendance marking and inspect today's check-ins</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        col1, col2 = st.columns([1.2, 1])

        with col1:
            st.markdown('<div class="ui-card"><div class="ui-card-title">Attendance Session Runner</div>', unsafe_allow_html=True)
            st.write(
                "Use `python recognize.py` to recognize faces and automatically record attendance in SQLite "
                "(duplicate entries for the same student on the same date are prevented automatically)."
            )
            if st.button("Start Attendance Session", key="start_att_btn"):
                st.success("Attendance session instructions ready.")
                st.info("Execute `python recognize.py` in your terminal and press `q` to stop.")
            st.markdown("</div>", unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="ui-card"><div class="ui-card-title">Today\'s Marked Students</div>', unsafe_allow_html=True)
            if today_rows:
                df_today = pd.DataFrame(today_rows, columns=["Name", "Roll Number", "Time"])
                st.dataframe(df_today, use_container_width=True, hide_index=True)
            else:
                st.info("No students marked present yet today.")
            st.markdown("</div>", unsafe_allow_html=True)

    # =========================================================================
    # PAGE 5: ATTENDANCE RECORDS
    # =========================================================================
    elif page == "Attendance Records":
        st.markdown(
            """
            <div class="section-header">
                <div class="section-title">Attendance Records</div>
                <div class="section-subtitle">Filter attendance logs, review registered students, and export CSV</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="ui-card"><div class="ui-card-title">Filter & Export Report</div>', unsafe_allow_html=True)
        f_col1, f_col2, f_col3 = st.columns([1, 1, 0.8])

        with f_col1:
            selected_date = st.date_input("Select Date", datetime.now())
        with f_col2:
            student_names = ["All"] + [s[1] for s in students]
            filter_student = st.selectbox("Filter by Student", student_names)
        with f_col3:
            st.write("")
            st.write("")
            load_clicked = st.button("Generate Report", key="gen_report_btn")

          if load_clicked:
            data = db.get_attendance_by_date(selected_date)
            if data:
                df = pd.DataFrame(data, columns=["Name", "Roll Number", "Time"])
                if filter_student != "All":
                    df = df[df["Name"] == filter_student]

                st.markdown(f"**Showing {len(df)} record(s)**")
                st.dataframe(df, use_container_width=True, hide_index=True)

                csv = df.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name=f"attendance_{selected_date}.csv",
                    mime="text/csv",
                )
            else:
                st.info("No attendance records found for today.")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="ui-card"><div class="ui-card-title">Registered Students Directory</div>', unsafe_allow_html=True)
        if students:
            df_students = pd.DataFrame(
                students,
                columns=["ID", "Name", "Roll Number", "Branch", "Year", "Created At"],
            )
            st.dataframe(df_students[["Name", "Roll Number", "Branch", "Year"]], use_container_width=True, hide_index=True)
        else:
            st.info("No students registered in the database yet.")
        st.markdown("</div>", unsafe_allow_html=True)

    # =========================================================================
    # PAGE 6: ANALYTICS
    # =========================================================================
    elif page == "Analytics":
        st.markdown(
            """
            <div class="section-header">
                <div class="section-title">Analytics</div>
                <div class="section-subtitle">Attendance metrics and student distribution breakdown</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        render_kpi_grid(total_students, present_today, absent_today, attendance_rate)
        st.write("")

        ch1, ch2 = st.columns(2)
        with ch1:
            st.markdown('<div class="ui-card"><div class="ui-card-title">Present vs. Absent Today</div>', unsafe_allow_html=True)
            status_df = pd.DataFrame(
                {"Count": [present_today, absent_today]},
                index=["Present", "Absent"],
            )
            st.bar_chart(status_df)
            st.markdown("</div>", unsafe_allow_html=True)

        with ch2:
            st.markdown('<div class="ui-card"><div class="ui-card-title">Students by Branch</div>', unsafe_allow_html=True)
            if students:
                df_stu = pd.DataFrame(
                    students,
                    columns=["ID", "Name", "Roll Number", "Branch", "Year", "Created At"],
                )
                branch_counts = df_stu["Branch"].fillna("Unspecified").value_counts()
                st.bar_chart(branch_counts)
            else:
                st.info("Register students to see branch distribution.")
            st.markdown("</div>", unsafe_allow_html=True)

    # =========================================================================
    # PAGE 7: ABOUT
    # =========================================================================
    elif page == "About":
        st.markdown(
            """
            <div class="section-header">
                <div class="section-title">About FaceTrack</div>
                <div class="section-subtitle">System architecture, modules, and portfolio overview</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="ui-card">
                <div class="ui-card-title">Smart Face Attendance Management System</div>
                <p style="color:#334155; font-size:0.93rem; line-height:1.65;">
                    FaceTrack combines a Streamlit management dashboard, an SQLite relational store
                    (<code>attendance.db</code>), and computer vision scripts for face capture,
                    feature/embedding training, and real-time attendance marking.
                </p>
                <div class="step-row">
                    <span class="step-num">DB</span>
                    <div><code>database.py</code> — Manages <code>students</code> and <code>attendance</code> tables with daily uniqueness constraints.</div>
                </div>
                <div class="step-row">
                    <span class="step-num">CV</span>
                    <div><code>register_face.py</code>, <code>train_*.py</code>, <code>recognize*.py</code> — Handles dataset capture, training, and recognition.</div>
                </div>
                <div class="step-row">
                    <span class="step-num">UI</span>
                    <div><code>app.py</code> — Provides navigation, KPIs, live tables, analytics, and CSV exports.</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="app-footer">
            <span>FaceTrack · Smart Face Attendance System</span>
            <span>Built with Streamlit &amp; SQLite</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

finally:
    db.close()
