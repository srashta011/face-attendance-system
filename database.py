import sqlite3
from datetime import datetime

class AttendanceDB:
    def __init__(self):
        self.conn = sqlite3.connect('attendance.db', check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create_tables()
    
    def create_tables(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                roll TEXT UNIQUE NOT NULL,
                branch TEXT,
                year INTEGER,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS attendance (
                attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                date DATE DEFAULT CURRENT_DATE,
                time TIME DEFAULT CURRENT_TIME,
                status TEXT DEFAULT 'present',
                FOREIGN KEY (student_id) REFERENCES students(id),
                UNIQUE(student_id, date)
            )
        ''')
        self.conn.commit()
    
    def add_student(self, name, roll, branch, year):
        try:
            self.cursor.execute(
                "INSERT INTO students (name, roll, branch, year) VALUES (?, ?, ?, ?)",
                (name, roll, branch, year)
            )
            self.conn.commit()
            return self.cursor.lastrowid
        except sqlite3.IntegrityError:
            return None
    
    def get_all_students(self):
        self.cursor.execute("SELECT * FROM students ORDER BY name")
        return self.cursor.fetchall()
    
    def get_student_by_name(self, name):
        self.cursor.execute("SELECT * FROM students WHERE name = ?", (name,))
        return self.cursor.fetchone()
    
    def mark_attendance(self, student_id):
        today = datetime.now().date()
        try:
            self.cursor.execute(
                "INSERT INTO attendance (student_id, date) VALUES (?, ?)",
                (student_id, today)
            )
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
    
    def get_attendance_today(self):
        today = datetime.now().date()
        self.cursor.execute('''
            SELECT s.name, s.roll, time(a.time, 'localtime') 
            FROM attendance a
            JOIN students s ON a.student_id = s.id
            WHERE a.date = ?
        ''', (today,))
        return self.cursor.fetchall()
    
    def close(self):
        self.conn.close()
