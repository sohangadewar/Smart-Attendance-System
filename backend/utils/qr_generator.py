import qrcode
import os
from datetime import datetime

QR_FOLDER = "uploads/qr_codes"
os.makedirs(QR_FOLDER, exist_ok=True)

def generate_qr(session_id):
    attendance_url = f"http://localhost:5173/attendance/{session_id}"

    img = qrcode.make(attendance_url)

    file_name = f"{session_id}.png"
    file_path = os.path.join(QR_FOLDER, file_name)

    img.save(file_path)

    return {
        "session_id": session_id,
        "qr_url": f"http://127.0.0.1:8000/uploads/qr_codes/{file_name}",
        "attendance_url": attendance_url
    }