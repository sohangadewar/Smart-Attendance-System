from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, schemas

router = APIRouter(
    prefix="/classrooms",
    tags=["Classrooms"]
)


@router.post("/", response_model=schemas.ClassroomOut)
def create_classroom(
    classroom: schemas.ClassroomCreate,
    db: Session = Depends(get_db)
):
    return crud.create_classroom(db, classroom)


@router.get("/", response_model=list[schemas.ClassroomOut])
def get_classrooms(db: Session = Depends(get_db)):
    return crud.get_classrooms(db)