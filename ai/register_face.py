from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from backend.database import SessionLocal
from backend.models import Student


from backend.utils.face_utils import register_face

import numpy as np
import os

router = APIRouter(prefix="/face", tags=["Face Registration"])


class FaceRegisterRequest(BaseModel):
    student_id: str
    image: str


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/register")
def register_student_face(data: FaceRegisterRequest, db: Session = Depends(get_db)):
    try:
        student = (
            db.query(Student)
            .filter(Student.student_id == data.student_id)
            .first()
        )

        if student is None:
            return {"success": False, "message": "Student not found"}

        result = register_face(data.student_id, data.image)

        print("Register Face Result:", result)

        if result["success"] is False:
            return result

        embedding_path = f"ai/embeddings/{data.student_id}.npy"

        print("Embedding Exists:", os.path.exists(embedding_path))
        print("Embedding Path:", embedding_path)

        embedding = np.load(embedding_path)

        db.commit()

        return {
            "success": True,
            "student_id": student.student_id,
            "name": student.full_name,
            "department": student.department_id,
            "semester": student.semester,
            "section": student.section,
            "message": "Face Registered Successfully",
        }

    except Exception as e:
        db.rollback()
        return {"success": False, "message": str(e)}