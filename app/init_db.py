from db import get_connection

conn = get_connection()
cur = conn.cursor()

# Create TABLES
cur.execute("""
CREATE TABLE IF NOT EXISTS subjects(
    subject_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    hours_per_semester INTEGER NOT NULL CHECK(hours_per_semester > 0),
    semesters_count INTEGER NOT NULL CHECK(semesters_count > 0)
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS students(
    student_id SERIAL PRIMARY KEY,
    last_name VARCHAR(100) NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    patronymic VARCHAR(100),
    address TEXT,
    phone VARCHAR(20) NOT NULL,
    course INTEGER NOT NULL CHECK(course BETWEEN 1 AND 4),
    faculty VARCHAR(100) NOT NULL CHECK(faculty IN('аграрного менеджменту','економіки','інформаційних технологій')),
    group_name VARCHAR(20),
    is_head BOOLEAN DEFAULT FALSE
);
""")

cur.execute("""
DO $$
BEGIN
    IF NOT EXISTS(
        SELECT 1 FROM information_schema.table_constraints
        WHERE constraint_name='phone_mask_check'
    ) THEN
        ALTER TABLE students
        ADD CONSTRAINT phone_mask_check CHECK(phone ~ '^\\+380\\d{9}$');
    END IF;
END $$;
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS exams(
    exam_id SERIAL PRIMARY KEY,
    exam_date DATE NOT NULL,
    student_id INTEGER REFERENCES students(student_id) ON DELETE CASCADE,
    subject_id INTEGER REFERENCES subjects(subject_id) ON DELETE CASCADE,
    grade INTEGER NOT NULL CHECK(grade BETWEEN 2 AND 5)
);
""")

conn.commit()
cur.close()
conn.close()
print("Tables created.")
