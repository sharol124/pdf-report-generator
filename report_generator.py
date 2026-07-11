import sqlite3
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf():

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id,name,cgpa,attendance
    FROM students
    """)

    students = cursor.fetchall()

    conn.close()

    pdf_path = "reports/student_report.pdf"

    doc = SimpleDocTemplate(pdf_path)

    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph(
        "Student Performance Report",
        styles["Title"]
    )

    elements.append(title)
    elements.append(Spacer(1, 20))

    data = [
        ["ID", "Name", "CGPA", "Attendance"]
    ]

    for student in students:
        data.append(list(student))

    table = Table(data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.grey),
        ("TEXTCOLOR", (0,0), (-1,0), colors.whitesmoke),
        ("GRID", (0,0), (-1,-1), 1, colors.black)
    ]))

    elements.append(table)

    doc.build(elements)

    return pdf_path