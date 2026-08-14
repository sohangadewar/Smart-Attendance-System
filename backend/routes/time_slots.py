from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, schemas

router = APIRouter(
    prefix="/time-slots",
    tags=["Time Slots"]
)


@router.post("/", response_model=schemas.TimeSlotOut)
def create_slot(
    slot: schemas.TimeSlotCreate,
    db: Session = Depends(get_db)
):
    return crud.create_time_slot(db, slot)


@router.get("/", response_model=list[schemas.TimeSlotOut])
def get_slots(db: Session = Depends(get_db)):
    return crud.get_time_slots(db)