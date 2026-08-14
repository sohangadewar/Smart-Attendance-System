from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from backend import models

from ..database import get_db
from .. import crud, schemas

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

# ---------------------- CREATE STUDENT ----------------------

@router.post("/", response_model=schemas.StudentOut)
def register_student(
    student: schemas.StudentCreate,
    db: Session = Depends(get_db),
):
    existing = crud.get_student_by_id(db, student.student_id)

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Student already exists"
        )

    return crud.create_student(db, student)

# ---------------------- GET ALL STUDENTS ----------------------

@router.get("/", response_model=list[schemas.StudentOut])
def get_students(
    db: Session = Depends(get_db),
):
    return crud.get_students(db)
# ---------------------- GET ALL STUDENTS ----------------------
@router.get("/roll/{roll_number}", response_model=schemas.StudentOut)
def get_student_by_roll(
    roll_number: int,
    db: Session = Depends(get_db)
):
    student = (
        db.query(models.Student)
        .filter(models.Student.roll_number == roll_number)
        .first()
    )

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# ---------------------- GET ONE STUDENT ----------------------

@router.get("/{student_id}", response_model=schemas.StudentOut)
def get_student(
    student_id: str,
    db: Session = Depends(get_db),
):
    student = crud.get_student_by_id(db, student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# ---------------------- UPDATE STUDENT ----------------------

@router.put("/{student_id}", response_model=schemas.StudentOut)
def update_student(
    student_id: str,
    updated: schemas.StudentCreate,
    db: Session = Depends(get_db),
):
    student = crud.update_student(db, student_id, updated)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# ---------------------- DELETE STUDENT ----------------------

@router.delete("/{student_id}")
def delete_student(
    student_id: str,
    db: Session = Depends(get_db),
):
    student = crud.delete_student(db, student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": f"Student {student_id} deleted successfully"
    }