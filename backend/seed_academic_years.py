from backend.database import SessionLocal
from backend.models import AcademicYear

db = SessionLocal()

years = ["I", "II", "III", "IV"]

for year in years:
    db.add(AcademicYear(year_name=year))

db.commit()

print("Academic years inserted successfully!")