from backend.database import SessionLocal
from backend.models import Student

db = SessionLocal()

students = db.query(Student).all()

print("Total students:", len(students))

for student in students:
    print(student.student_id, student.full_name)