from database import AttendanceDB

roll = input("Roll number to delete: ").strip()
db = AttendanceDB()

student = next((s for s in db.get_all_students() if s[2] == roll), None)

if student is None:
    print("No student with that roll number.")
else:
    answer = input(f"Delete {student[1]} and their attendance? (yes/no): ")
    if answer.lower() == "yes":
        db.cursor.execute("DELETE FROM attendance WHERE student_id = ?", (student[0],))
        db.cursor.execute("DELETE FROM students WHERE id = ?", (student[0],))
        db.conn.commit()
        print("Deleted from database.")

db.close()
