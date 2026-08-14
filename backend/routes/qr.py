from fastapi import APIRouter
from backend.utils.qr_generator import generate_qr
import uuid

router = APIRouter(prefix="/qr", tags=["QR"])

@router.get("/generate")
def create_qr():
    session_id = str(uuid.uuid4())
    return generate_qr(session_id)