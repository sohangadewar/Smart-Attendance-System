from fastapi import APIRouter
from backend.database import SessionLocal
from backend.models import Attendance
from datetime import date

router = APIRouter(prefix="/attendance", tags=["Attendance"])

@router.get("/today")
def today_stats():

    db = SessionLocal()

    present = (
        db.query(Attendance)
        .filter(Attendance.date == date.today())
        .count()
    )

    total = 89

    db.close()

    return {
        "present": present,
        "absent": total - present
    }