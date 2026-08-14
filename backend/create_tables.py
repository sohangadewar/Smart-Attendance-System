import sqlite3

conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

cursor.executescript("""
CREATE TABLE IF NOT EXISTS students (
    student_id     TEXT PRIMARY KEY,
    roll_number    TEXT UNIQUE NOT NULL,
    full_name      TEXT NOT NULL,
    department     TEXT NOT NULL,
    year           INTEGER NOT NULL,
    phone          TEXT NOT NULL,
    parent_phone   TEXT,
    email          TEXT UNIQUE NOT NULL,
    id_card_number TEXT UNIQUE NOT NULL,
    face_embedding TEXT,
    created_at     DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS teachers (
    teacher_id    TEXT PRIMARY KEY,
    name          TEXT NOT NULL,
    email         TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role          TEXT DEFAULT 'Teacher'
);

CREATE TABLE IF NOT EXISTS attendance (
    attendance_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id      TEXT NOT NULL,
    date            DATE NOT NULL,
    entry_time      TEXT,
    attendance_time TEXT,
    status          TEXT DEFAULT 'Present',
    verification    TEXT DEFAULT 'Face + ID',
    FOREIGN KEY (student_id) REFERENCES students(student_id)
);

CREATE TABLE IF NOT EXISTS attendance_tokens (
    token      TEXT PRIMARY KEY,
    student_id TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    expires_at DATETIME NOT NULL,
    used       INTEGER DEFAULT 0,
    FOREIGN KEY (student_id) REFERENCES students(student_id)
);
""")

conn.commit()
conn.close()
print("✅ attendance.db created with all 4 tables!")