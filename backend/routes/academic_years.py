from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, schemas

router = APIRouter(
    prefix="/academic-years",
    tags=["Academic Years"]
)


@router.post("/", response_model=schemas.AcademicYearOut)
def create_year(
    year: schemas.AcademicYearCreate,
    db: Session = Depends(get_db)
):
    return crud.create_academic_year(db, year)


@router.get("/", response_model=list[schemas.AcademicYearOut])
def get_years(db: Session = Depends(get_db)):
    return crud.get_academic_years(db)