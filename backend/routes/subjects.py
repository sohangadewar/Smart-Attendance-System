from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, schemas

router = APIRouter(
    prefix="/subjects",
    tags=["Subjects"]
)


@router.post("/", response_model=schemas.SubjectOut)
def create_subject(
    subject: schemas.SubjectCreate,
    db: Session = Depends(get_db)
):

    existing = crud.get_subject_by_code(
        db,
        subject.subject_code
    )

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Subject already exists."
        )

    return crud.create_subject(db, subject)


@router.get("/", response_model=list[schemas.SubjectOut])
def get_subjects(db: Session = Depends(get_db)):
    return crud.get_subjects(db)