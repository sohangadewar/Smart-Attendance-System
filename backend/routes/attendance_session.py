from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, schemas

router = APIRouter(
    prefix="/sessions",
    tags=["Attendance Sessions"]
)


@router.post("/start", response_model=schemas.AttendanceSessionOut)
def start_session(
    session: schemas.AttendanceSessionCreate,
    db: Session = Depends(get_db)
):
    active = crud.get_active_session(db)

    if active:
        raise HTTPException(
            status_code=400,
            detail="An attendance session is already active."
        )

    return crud.create_session(db, session)


@router.get("/active", response_model=schemas.AttendanceSessionOut)
def active_session(db: Session = Depends(get_db)):
    session = crud.get_active_session(db)

    if not session:
        raise HTTPException(
            status_code=404,
            detail="No active attendance session."
        )

    return session


@router.post("/close/{session_id}")
def close_session(
    session_id: str,
    db: Session = Depends(get_db)
):
    session = crud.close_session(db, session_id)

    if not session:
        raise HTTPException(
            status_code=404,
            detail="Session not found."
        )

    return {
        "message": "Attendance session closed successfully."
    }