from pydantic import BaseModel
from typing import Optional
from datetime import datetime, date
from datetime import time

# ---------------- Student Schemas ----------------


class StudentCreate(BaseModel):
    student_id: str
    roll_number: int
    full_name: str
    department_id: int
    semester: int
    section: str
    email: str | None = None
    student_phone: str
    parent_name: str
    parent_phone: str


class StudentOut(StudentCreate):
    face_registered: bool
    face_embedding: str | None = None
    status: str
    created_at: datetime | None = None

    class Config:
        from_attributes = True


class DepartmentCreate(BaseModel):
    department_name: str
    department_code: str


class DepartmentOut(DepartmentCreate):
    department_id: int

    class Config:
        from_attributes = True


class TeacherCreate(BaseModel):
    teacher_id: str
    staff_code: str
    full_name: str
    department_id: int
    designation: str | None = None
    email: str
    phone: str
    password: str


class TeacherOut(TeacherCreate):
    status: str
    created_at: datetime | None = None

    class Config:
        from_attributes = True



# ---------------- Attendance Session Schemas ----------------


class AttendanceSessionCreate(BaseModel):
    teacher_id: str
    subject: str
    class_name: str
    section: str
    duration: int


class AttendanceSessionOut(BaseModel):
    session_id: str
    session_code: str
    teacher_id: str
    subject: str
    class_name: str
    section: str
    duration: int
    status: str
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class AttendanceSessionOut(AttendanceSessionCreate):
    session_id: int
    status: str

    class Config:
        from_attributes = True

class SubjectCreate(BaseModel):
    subject_code: str
    subject_name: str
    department_id: int
    semester: int
    credits: int
    hours_per_week: int


class SubjectOut(SubjectCreate):
    created_at: datetime | None = None

    class Config:
        from_attributes = True
        
class TimeSlotCreate(BaseModel):
    period: str
    start_time: time
    end_time: time
    slot_type: str


class TimeSlotOut(TimeSlotCreate):
    slot_id: int

    class Config:
        from_attributes = True

class ClassroomCreate(BaseModel):
    room_name: str
    room_type: str
    capacity: int


class ClassroomOut(ClassroomCreate):
    classroom_id: int

    class Config:
        from_attributes = True
        


class AcademicYearCreate(BaseModel):
    year_name: str


class AcademicYearOut(AcademicYearCreate):
    year_id: int

    class Config:
        from_attributes = True