import os
import sys
from pathlib import Path

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, PROJECT_ROOT)

from backend.database import SessionLocal
from backend import models

import re

db = SessionLocal()

with open(
    Path(__file__).resolve().parents[1] / "ds_b_students.txt", "r", encoding="utf-8"
) as f:
    raw = f.read()
    print(raw[:500])

pattern = r"^\s*(\d+)\s+(25EU08R\d+)\s+(.+?)\s+CSE DS-B\s*$"

added = 0
skipped = 0

for i, line in enumerate(raw.splitlines(), start=1):

    line = line.strip()

    if not line:
        continue

    if "PAGE" in line:
        continue

    m = re.match(
        r"(25EU08R\d+)\s+(.+?)\s+CSE DS-B",
        line,
    )

    if not m:
        print("NO MATCH ->", line)
        continue

    student_id = m.group(1)
    full_name = m.group(2).strip()

    exists = (
        db.query(models.Student).filter(models.Student.student_id == student_id).first()
    )

    if exists:
        skipped += 1
        continue

    db.add(
        models.Student(
            student_id=student_id,
            roll_number=900 + i,
            full_name=full_name,
            department_id=2,
            semester=3,
            section="B",
            email="",
            student_phone="",
            parent_name="",
            parent_phone="",
            face_registered=False,
            face_embedding=None,
            status="ACTIVE",
        )
    )

    added += 1

db.commit()

print(f"Added: {added}")
print(f"Skipped: {skipped}")

db.close()
