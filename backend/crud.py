from sqlalchemy.orm import Session
from . import models, schemas
import random
# ==========================================================
# STUDENT CRUD
# ==========================================================

# ==========================================================
# STUDENT CRUD
# ==========================================================

def create_student(db: Session, student: schemas.StudentCreate):
    new_student = models.Student(
        student_id=student.student_id,
        roll_number=student.roll_number,
        full_name=student.full_name,
        department_id=student.department_id,
        semester=student.semester,
        section=student.section,
        email=student.email,
        student_phone=student.student_phone,
        parent_name=student.parent_name,
        parent_phone=student.parent_phone,
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


def get_students(db: Session, skip: int = 0, limit: int = 100):
    return (
        db.query(models.Student)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_student_by_id(db: Session, student_id: str):
    return (
        db.query(models.Student)
        .filter(models.Student.student_id == student_id)
        .first()
    )


def update_student(
    db: Session,
    student_id: str,
    updated: schemas.StudentCreate,
):
    student = get_student_by_id(db, student_id)

    if not student:
        return None

    student.roll_number = updated.roll_number
    student.full_name = updated.full_name
    student.department_id = updated.department_id
    student.semester = updated.semester
    student.section = updated.section
    student.email = updated.email
    student.student_phone = updated.student_phone
    student.parent_name = updated.parent_name
    student.parent_phone = updated.parent_phone

    db.commit()
    db.refresh(student)

    return student


def delete_student(db: Session, student_id: str):
    student = get_student_by_id(db, student_id)

    if not student:
        return None

    db.delete(student)
    db.commit()

    return student


def update_face_registration(db: Session, student_id: str, embedding_path: str):
    student = get_student_by_id(db, student_id)

    if not student:
        return None

    student.face_registered = True
    student.face_embedding = embedding_path

    db.commit()
    db.refresh(student)

    return student


def student_exists(db: Session, student_id: str):
    return get_student_by_id(db, student_id)



# ==========================================================
# ATTENDANCE SESSION CRUD
# ==========================================================

def create_session(db: Session, session):
    session_code = str(random.randint(100000, 999999))

    new_session = models.AttendanceSession(
        session_code=session_code,
        teacher_id=session.teacher_id,
        subject=session.subject,
        class_name=session.class_name,
        section=session.section,
        duration=session.duration,
        status="OPEN",
    )

    db.add(new_session)
    db.commit()
    db.refresh(new_session)

    return new_session


def get_active_session(db: Session):
    return (
        db.query(models.AttendanceSession)
        .filter(models.AttendanceSession.status == "OPEN")
        .first()
    )


def close_session(db: Session, session_id: str):
    session = (
        db.query(models.AttendanceSession)
        .filter(models.AttendanceSession.session_id == session_id)
        .first()
    )

    if not session:
        return None

    session.status = "CLOSED"

    db.commit()
    db.refresh(session)

    return session

# ==========================================================
# TEACHER CRUD
# ==========================================================

def create_teacher(db: Session, teacher: schemas.TeacherCreate):
    new_teacher = models.Teacher(
        teacher_id=teacher.teacher_id,
        staff_code=teacher.staff_code,
        full_name=teacher.full_name,
        department_id=teacher.department_id,
        designation=teacher.designation,
        email=teacher.email,
        phone=teacher.phone,
        password=teacher.password,
    )

    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)

    return new_teacher


def get_teachers(db: Session):
    return db.query(models.Teacher).all()


def get_teacher_by_id(db: Session, teacher_id: str):
    return (
        db.query(models.Teacher)
        .filter(models.Teacher.teacher_id == teacher_id)
        .first()
    )
    
# ==========================================================
# DEPARTMENT CRUD
# ==========================================================

def create_department(db: Session, department):
    new_department = models.Department(**department.model_dump())
    db.add(new_department)
    db.commit()
    db.refresh(new_department)
    return new_department


def get_departments(db: Session):
    return db.query(models.Department).all()


def get_department_by_id(db: Session, department_id: int):
    return (
        db.query(models.Department)
        .filter(models.Department.department_id == department_id)
        .first()
    )
    
# ==========================================================
# SUBJECT CRUD
# ==========================================================

def create_subject(db: Session, subject: schemas.SubjectCreate):
    new_subject = models.Subject(**subject.model_dump())

    db.add(new_subject)
    db.commit()
    db.refresh(new_subject)

    return new_subject


def get_subjects(db: Session):
    return db.query(models.Subject).all()


def get_subject_by_code(db: Session, subject_code: str):
    return (
        db.query(models.Subject)
        .filter(models.Subject.subject_code == subject_code)
        .first()
    )
    
# ==========================================================
# TIME SLOT CRUD
# ==========================================================

def create_time_slot(db: Session, slot: schemas.TimeSlotCreate):
    new_slot = models.TimeSlot(**slot.model_dump())

    db.add(new_slot)
    db.commit()
    db.refresh(new_slot)

    return new_slot


def get_time_slots(db: Session):
    return (
        db.query(models.TimeSlot)
        .order_by(models.TimeSlot.start_time)
        .all()
    )
    
# ==========================================================
# CLASSROOM CRUD
# ==========================================================

def create_classroom(db: Session, classroom: schemas.ClassroomCreate):
    new_room = models.Classroom(**classroom.model_dump())
    db.add(new_room)
    db.commit()
    db.refresh(new_room)
    return new_room


def get_classrooms(db: Session):
    return db.query(models.Classroom).all()

# ==========================================================
# ACADEMIC YEAR CRUD
# ==========================================================

def create_academic_year(db: Session, year: schemas.AcademicYearCreate):
    new_year = models.AcademicYear(**year.model_dump())

    db.add(new_year)
    db.commit()
    db.refresh(new_year)

    return new_year


def get_academic_years(db: Session):
    return db.query(models.AcademicYear).all()