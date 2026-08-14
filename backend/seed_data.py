from backend.database import SessionLocal
from backend import models

db = SessionLocal()

departments = [
    {
        "department_name": "Computer Science Engineering",
        "department_code": "CSE",
    },
    {
        "department_name": "Computer Science & Data Science",
        "department_code": "CSE-DS",
    },
    {
        "department_name": "Artificial Intelligence & Machine Learning",
        "department_code": "AIML",
    },
    {
        "department_name": "Information Technology",
        "department_code": "IT",
    },
    {
        "department_name": "Electronics & Communication Engineering",
        "department_code": "ECE",
    },
    {
        "department_name": "Master of Business Administration",
        "department_code": "MBA",
    },
    {
        "department_name": "Bachelor of Business Administration",
        "department_code": "BBA",
    },
]

for dept in departments:

    existing = (
        db.query(models.Department)
        .filter(
            models.Department.department_code == dept["department_code"]
        )
        .first()
    )

    if not existing:
        db.add(models.Department(**dept))

db.commit()
db.close()

print("✅ Departments seeded successfully.")