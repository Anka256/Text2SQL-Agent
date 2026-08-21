import sqlite3

con = sqlite3.connect("my.db")

cur = con.cursor()

cur.executescript("""
PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS enrollments;
DROP TABLE IF EXISTS exams;
DROP TABLE IF EXISTS courses;
DROP TABLE IF EXISTS students;

CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    department TEXT,
    gpa REAL,
    passed INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT,
    credits INTEGER NOT NULL
);

CREATE TABLE exams (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL,
    midterm REAL,
    final REAL,
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (course_id) REFERENCES courses(id)
);

CREATE TABLE enrollments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL,
    semester TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (course_id) REFERENCES courses(id)
);


-- Students
INSERT INTO students (name, age, department, gpa, passed) VALUES
('Alice Johnson', 21, 'Computer Engineering', 3.72, 1),
('Bob Smith', 22, 'Electrical Engineering', 2.81, 1),
('Charlie Brown', 20, 'Computer Engineering', 1.94, 0),
('Diana Wilson', 23, 'Mathematics', 3.45, 1),
('Ethan Davis', 21, 'Computer Engineering', 2.35, 1),
('Fiona Miller', 22, 'Physics', 1.72, 0),
('George Moore', 24, 'Electrical Engineering', 2.98, 1),
('Hannah Taylor', 20, 'Mathematics', 3.88, 1),
('Ian Anderson', 21, 'Computer Engineering', 2.10, 0),
('Julia Thomas', 22, 'Physics', 3.21, 1);


-- Courses
INSERT INTO courses (name, department, credits) VALUES
('Database Systems', 'Computer Engineering', 4),
('Algorithms', 'Computer Engineering', 4),
('Computer Networks', 'Computer Engineering', 3),
('Circuit Analysis', 'Electrical Engineering', 4),
('Linear Algebra', 'Mathematics', 3),
('Calculus II', 'Mathematics', 4),
('Quantum Physics', 'Physics', 4),
('Classical Mechanics', 'Physics', 3);


-- Exams
INSERT INTO exams (student_id, course_id, midterm, final) VALUES
(1, 1, 85, 92),
(1, 2, 90, 88),
(1, 3, 78, 84),

(2, 4, 72, 81),
(2, 1, 68, 74),

(3, 1, 45, 52),
(3, 2, 38, 41),

(4, 5, 88, 94),
(4, 6, 82, 90),

(5, 1, 65, 71),
(5, 3, 72, 68),

(6, 7, 42, 48),
(6, 8, 51, 44),

(7, 4, 79, 85),
(7, 1, 74, 76),

(8, 5, 95, 97),
(8, 6, 91, 94),

(9, 2, 48, 55),
(9, 3, 52, 49),

(10, 7, 81, 87),
(10, 8, 76, 82);


-- Enrollments
INSERT INTO enrollments (student_id, course_id, semester) VALUES
(1, 1, 'Fall 2025'),
(1, 2, 'Fall 2025'),
(1, 3, 'Spring 2026'),

(2, 4, 'Fall 2025'),
(2, 1, 'Spring 2026'),

(3, 1, 'Fall 2025'),
(3, 2, 'Fall 2025'),

(4, 5, 'Fall 2025'),
(4, 6, 'Spring 2026'),

(5, 1, 'Fall 2025'),
(5, 3, 'Spring 2026'),

(6, 7, 'Fall 2025'),
(6, 8, 'Spring 2026'),

(7, 4, 'Fall 2025'),
(7, 1, 'Spring 2026'),

(8, 5, 'Fall 2025'),
(8, 6, 'Spring 2026'),

(9, 2, 'Fall 2025'),
(9, 3, 'Spring 2026'),

(10, 7, 'Fall 2025'),
(10, 8, 'Spring 2026');
""")

con.commit()
con.close()
