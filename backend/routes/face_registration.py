import traceback
import cv2
import base64
import numpy as np
import os

from fastapi import APIRouter
from pydantic import BaseModel

from backend.services import face_recognition
from backend.database import SessionLocal
from backend.models import Student, Attendance
from backend.services.face_recognition import recognize_face
from backend.services.face_engine import get_face_embedding


from datetime import date, datetime

router = APIRouter(prefix="/face", tags=["Face Registration"])

UPLOAD_FOLDER = "backend/uploads/faces"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


class FaceData(BaseModel):
    student_id: str = ""
    image: str


# -------------------------------
# FACE REGISTRATION
# -------------------------------
@router.post("/register")
def register_face(data: FaceData):

    image_data = data.image.split(",")[1]
    image_bytes = base64.b64decode(image_data)

    image_array = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

    save_path = os.path.join(UPLOAD_FOLDER, f"{data.student_id}.jpg")

    cv2.imwrite(save_path, image)

    db = SessionLocal()

    student = db.query(Student).filter(Student.student_id == data.student_id).first()

    if student is None:
        db.close()
        return {"success": False, "message": "Student not found"}

    embedding = get_face_embedding(save_path)

    if embedding is None:
        db.close()
        return {"success": False, "message": "Exactly one face must be visible."}

    student.face_registered = True
    student.face_embedding = str(embedding)

    os.makedirs("ai/embeddings", exist_ok=True)

    np.save(
        f"ai/embeddings/{data.student_id}.npy", np.array(embedding, dtype=np.float32)
    )
    face_recognition.EMBEDDINGS[data.student_id] = embedding
    db.commit()
    db.close()

    return {"success": True, "message": "Face Registered Successfully"}


# ----------------------------------
# LIVE RECOGNITION
# ----------------------------------
@router.post("/recognize")
def recognize(data: FaceData):

    try:

        image_data = data.image.split(",")[1]

        image_bytes = base64.b64decode(image_data)

        image_array = np.frombuffer(image_bytes, np.uint8)

        image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

        image = cv2.resize(image, (640, 480))

        save_path = os.path.join(UPLOAD_FOLDER, "live.jpg")

        cv2.imwrite(save_path, image)

        result = recognize_face(save_path)

        if result is None:
            return {"success": False, "message": "Face not recognized"}

        db = SessionLocal()

        student = (
            db.query(Student).filter(Student.student_id == result["student_id"]).first()
        )

        if student is None:
            db.close()
            return {"success": False, "message": "Student not found"}

        # Attendance check

        attendance = (
            db.query(Attendance)
            .filter(
                Attendance.student_id == student.student_id,
                Attendance.date == date.today(),
            )
            .first()
        )

        if attendance is None:

            attendance = Attendance(
                student_id=student.student_id,
                date=date.today(),
                attendance_time=datetime.now().strftime("%H:%M:%S"),
                status="Present",
            )

            db.add(attendance)
            db.commit()

            attendance_message = "Attendance Marked Successfully"

        else:

            attendance_message = "Attendance Already Marked"

        db.close()

        return {
            "success": True,
            "student_id": student.student_id,
            "name": student.full_name,
            "semester": student.semester,
            "section": student.section,
            "department_id": student.department_id,
            "score": round(result["score"], 3),
            "attendanceMessage": attendance_message,
        }

    except Exception as e:

        traceback.print_exc()

        return {"success": False, "message": str(e)}
