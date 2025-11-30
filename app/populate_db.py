from db import get_connection
from faker import Faker
import random
from datetime import date
fake = Faker("uk_UA")

conn = get_connection()
cur = conn.cursor()

# SUBJECTS
subjects = [
    ("Програмування", 90, 2),
    ("Математика", 60, 3),
    ("Бази даних", 80, 2)
]

cur.executemany("""
INSERT INTO subjects(name,hours_per_semester,semesters_count)
VALUES (%s,%s,%s)
ON CONFLICT DO NOTHING;
""", subjects)

# STUDENTS
faculties = ['аграрного менеджменту', 'економіки', 'інформаційних технологій']
students = []

for _ in range(11):
    students.append((
        fake.last_name(),
        fake.first_name(),
        fake.first_name() + "ович",
        fake.address().replace("\n", ", "),
        "+380" + "".join(str(random.randint(0, 9)) for _ in range(9)),
        random.randint(1, 4),
        random.choice(faculties),
        f"{random.randint(1, 4)}{random.choice(['А', 'Б', 'В'])}",
        False
    ))

cur.executemany("""
INSERT INTO students(last_name, first_name, patronymic, address, phone, course, faculty, group_name, is_head)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s);
""", students)

# EXAMS
cur.execute("SELECT student_id FROM students;")
student_ids = [s[0] for s in cur.fetchall()]

cur.execute("SELECT subject_id FROM subjects;")
subject_ids = [s[0] for s in cur.fetchall()]

for sid in student_ids:
    for pid in subject_ids:
        cur.execute("""
        INSERT INTO exams(exam_date, student_id, subject_id, grade)
        VALUES (%s,%s,%s,%s)
        """, (fake.date_between(start_date='-1y', end_date='today'), sid, pid, random.randint(2, 5)))

conn.commit()
cur.close()
conn.close()
print("Data inserted.")
