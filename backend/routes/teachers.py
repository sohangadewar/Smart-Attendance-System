from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, schemas

router = APIRouter(prefix="/teachers", tags=["Teachers"])


@router.post("/", response_model=schemas.TeacherOut)
def create_teacher(teacher: schemas.TeacherCreate, db: Session = Depends(get_db)):
    existing = crud.get_teacher_by_id(db, teacher.teacher_id)
    if existing:
        raise HTTPException(status_code=400, detail="Teacher already exists")
    return crud.create_teacher(db, teacher)


@router.get("/", response_model=list[schemas.TeacherOut])
def get_teachers(db: Session = Depends(get_db)):
    return crud.get_teachers(db)


@router.get("/{teacher_id}", response_model=schemas.TeacherOut)
def get_teacher(teacher_id: str, db: Session = Depends(get_db)):
    teacher = crud.get_teacher_by_id(db, teacher_id)
    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return teacher