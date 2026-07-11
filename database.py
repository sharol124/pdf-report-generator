import sqlite3

conn = sqlite3.connect("students.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    cgpa REAL,
    attendance INTEGER
)
""")

cursor.execute("DELETE FROM students")

students = [
    ("John", 8.5, 95),
    ("Alice", 9.1, 98),
    ("Bob", 7.8, 90),
    ("Emma", 8.9, 96),
    ("David", 8.0, 92)
]

cursor.executemany(
    "INSERT INTO students(name,cgpa,attendance) VALUES(?,?,?)",
    students
)

conn.commit()
conn.close()

print("Database created")