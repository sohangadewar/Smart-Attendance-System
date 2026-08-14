from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Time
from sqlalchemy.sql import func
from .database import Base
import uuid


# ── Students Table ─────────────────────────────────────────────────────────────
class Student(Base):
    __tablename__ = "students"

    student_id = Column(String, primary_key=True, index=True)

    roll_number = Column(Integer, unique=True, nullable=False)

    full_name = Column(String, nullable=False)

    department_id = Column(Integer, nullable=False)

    semester = Column(Integer, nullable=False)

    section = Column(String, nullable=False)

    email = Column(String, nullable=True)

    student_phone = Column(String, nullable=False)

    parent_name = Column(String, nullable=False)

    parent_phone = Column(String, nullable=False)

    face_registered = Column(Boolean, default=False)

    face_embedding = Column(String, nullable=True)

    status = Column(String, default="ACTIVE")

    created_at = Column(DateTime, server_default=func.now())


# ── Task 1: Attendance Table ───────────────────────────────────────────────────
class Attendance(Base):
    __tablename__ = "attendance"

    attendance_id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(String, nullable=False)
    date = Column(Date, nullable=False)
    entry_time = Column(String)
    attendance_time = Column(String)
    status = Column(String, default="Present")


# ── Task 2: Attendance Token Table ────────────────────────────────────────────
class AttendanceToken(Base):
    __tablename__ = "attendance_tokens"

    token = Column(String, primary_key=True)
    student_id = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    expires_at = Column(DateTime, nullable=False)
    used = Column(Boolean, default=False)


class Teacher(Base):
    __tablename__ = "teachers"

    teacher_id = Column(String, primary_key=True, index=True)

    staff_code = Column(String, unique=True, nullable=False)

    full_name = Column(String, nullable=False)

    department_id = Column(Integer, nullable=False)

    designation = Column(String, nullable=True)

    email = Column(String, unique=True, nullable=False)

    phone = Column(String, nullable=False)

    password = Column(String, nullable=False)

    status = Column(String, default="ACTIVE")

    created_at = Column(DateTime, server_default=func.now())


class AttendanceSession(Base):
    __tablename__ = "attendance_sessions"

    session_id = Column(
        String, primary_key=True, default=lambda: uuid.uuid4().hex[:8].upper()
    )

    session_code = Column(String, unique=True, nullable=False)

    teacher_id = Column(String, nullable=False)

    subject = Column(String, nullable=False)

    class_name = Column(String, nullable=False)

    section = Column(String, nullable=False)

    duration = Column(Integer, nullable=False)

    status = Column(String, default="OPEN")

    created_at = Column(DateTime, server_default=func.now())


class Subject(Base):
    __tablename__ = "subjects"

    subject_code = Column(String, primary_key=True, index=True)

    subject_name = Column(String, nullable=False)

    department_id = Column(Integer, nullable=False)

    semester = Column(Integer, nullable=False)

    credits = Column(Integer, default=0)

    hours_per_week = Column(Integer, default=0)

    created_at = Column(DateTime, server_default=func.now())


class Department(Base):
    __tablename__ = "departments"

    department_id = Column(Integer, primary_key=True, autoincrement=True)

    department_name = Column(String, nullable=False, unique=True)

    department_code = Column(String, nullable=False, unique=True)

class TimeSlot(Base):
    __tablename__ = "time_slots"

    slot_id = Column(Integer, primary_key=True, index=True)

    period = Column(String, nullable=False)

    start_time = Column(Time, nullable=False)

    end_time = Column(Time, nullable=False)

    slot_type = Column(String, nullable=False)   # PERIOD / BREAK / LUNCH
    
class Classroom(Base):
    __tablename__ = "classrooms"

    classroom_id = Column(Integer, primary_key=True, index=True)

    room_name = Column(String, unique=True, nullable=False)

    room_type = Column(String, nullable=False)  # CLASSROOM / LAB / SEMINAR

    capacity = Column(Integer, nullable=False)
    
class AcademicYear(Base):
    __tablename__ = "academic_years"

    year_id = Column(Integer, primary_key=True, index=True)

    year_name = Column(String, unique=True, nullable=False)