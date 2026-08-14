from fastapi import APIRouter
from backend.database import SessionLocal
from backend.models import Attendance, Student
from datetime import date, datetime

router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)


@router.post("/mark/{student_id}")
def mark_attendance(student_id: str):

    db = SessionLocal()

    # Check if already marked
    already = (
        db.query(Attendance)
        .filter(
            Attendance.student_id == student_id,
            Attendance.date == date.today(),
        )
        .first()
    )

    if already:
        db.close()
        return {
            "success": False,
            "message": "Already marked"
        }

    # Get student details
    student = db.query(Student).filter(
        Student.student_id == student_id
    ).first()

    if student is None:
        db.close()
        return {
            "success": False,
            "message": "Student not found"
        }

    # Save attendance
    attendance = Attendance(
        student_id=student_id,
        date=date.today(),
        attendance_time=datetime.now().strftime("%H:%M:%S"),
        status="Present"
    )

    db.add(attendance)
    db.commit()

    response = {
        "success": True,
        "success": True,
        "student": {
            "student_id": student.student_id,
            "full_name": student.full_name,
            "class_name": student.class_name,
            "section": student.section,
            "college": student.college
        },
        "confidence": 100,
        "message": "Attendance Marked Successfully"
    }

    db.close()

    return response


@router.get("/today")
def today_attendance():

    db = SessionLocal()

    total_students = db.query(Student).count()

    present = (
        db.query(Attendance)
        .filter(Attendance.date == date.today())
        .count()
    )

    absent = total_students - present

    db.close()

    return {
        "present": present,
        "absent": absent
    }