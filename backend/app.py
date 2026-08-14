from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes.attendance_session import router as attendance_session_router
from backend.routes.departments import router as department_router
from backend.routes.subjects import router as subject_router
from backend.database import engine, Base
from backend.routes.students import router as student_router
from backend.routes.teachers import router as teacher_router
from backend.routes.sessions import router as session_router
from backend.routes.face_registration import router as face_router
from backend.routes.time_slots import router as time_slot_router
from backend.routes.classrooms import router as classroom_router
from backend.routes.academic_years import router as academic_year_router
from backend.routes.attendance import router as attendance_router
from backend.routes.qr import router as qr_router
from fastapi.staticfiles import StaticFiles
import os


app = FastAPI(title="Smart Attendance API")
os.makedirs("uploads/qr_codes", exist_ok=True)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(student_router)
app.include_router(teacher_router)
app.include_router(session_router)
app.include_router(face_router)
app.include_router(department_router)
app.include_router(time_slot_router)
app.include_router(classroom_router)
app.include_router(academic_year_router)
app.include_router(attendance_router)
app.include_router(qr_router)

@app.get("/")
def home():
    return {"message": "Smart Attendance API is Running"}

app.include_router(attendance_session_router)

app.include_router(subject_router)