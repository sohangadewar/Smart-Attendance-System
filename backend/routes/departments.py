from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, schemas

router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)


@router.post("/", response_model=schemas.DepartmentOut)
def create_department(
    department: schemas.DepartmentCreate,
    db: Session = Depends(get_db)
):
    return crud.create_department(db, department)


@router.get("/", response_model=list[schemas.DepartmentOut])
def get_departments(db: Session = Depends(get_db)):
    return crud.get_departments(db)