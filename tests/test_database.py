import pytest
from database import AttendanceDB


@pytest.fixture
def db(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    database = AttendanceDB()
    yield database
    database.close()


def test_student_can_only_be_marked_once_per_day(db):
    student_id = db.add_student("Asha", "R1", "CSE", 3)
    assert db.mark_attendance(student_id) is True
    assert db.mark_attendance(student_id) is False


def test_duplicate_roll_number_is_rejected(db):
    assert db.add_student("Asha", "R1", None, None) is not None
    assert db.add_student("Someone Else", "R1", None, None) is None


def test_today_report_lists_marked_students(db):
    student_id = db.add_student("Asha", "R1", None, None)
    db.mark_attendance(student_id)
    rows = db.get_attendance_today()
    assert [(r[0], r[1]) for r in rows] == [("Asha", "R1")]
