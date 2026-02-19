import sqlite3
from random import randint, choice, sample

# Connect to SQLite (in memory for testing)
conn = sqlite3.connect(':memory:')

# this is important because foreign keys are OFF by default in SQLite
conn.execute("PRAGMA foreign_keys = ON;")

cursor = conn.cursor()

# Helper function to inspect table contents
def print_table(cursor, table_name):
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]

    print(f"\nTable: {table_name}")
    print(" | ".join(columns))
    print("-" * 30)

    for row in rows:
        print(" | ".join(str(value) for value in row))

# Create tables
cursor.execute("""
CREATE TABLE student (
    student_id INT PRIMARY KEY,
    name TEXT NOT NULL,
    age INT
)
""")

cursor.execute("""
CREATE TABLE registered_courses (
    student_id INT,
    course_id INT,
    PRIMARY KEY (student_id, course_id)
    FOREIGN KEY(student_id)
    REFRENCES students(student_id))
""")

cursor.execute("""
CREATE TABLE grades (
    student_id INT,
    course_id INT,
    grades INT,
    PRIMARY KEY (student_id, course_id)
    FOREIGN KEY(student_id, course_id)
    REFRENCES registered_courses(student_id, course_id))
""")

# Generate fake data for 20 students
names = ["Alex", "Sam", "Jordan", "Taylor", "Morgan", "Casey", "Jamie", "Riley", "Drew", "Cameron", "Avery", "Skyler", "Peyton", "Quinn", "Reese", "Rowan", "Sawyer", "Emerson", "Finley", "Harper"]
course_ids = [101, 102, 103, 104, 105]

for student_id in range(1, 21):
    # pick a name from the list (use index student_id-1 to avoid IndexError)
    sname = names[student_id - 1]
    age = randint(18, 25)
    cursor.execute("INSERT INTO student (student_id, name, age) VALUES (?, ?, ?)", (student_id, sname, age))
    # register each student to 3 distinct courses
    courses = sample(course_ids, 3)
    for course_id in courses:
        cursor.execute("INSERT INTO registered_courses (student_id, course_id) VALUES (?, ?)", (student_id, course_id))
        grade = randint(50, 100)
        cursor.execute("INSERT INTO grades (student_id, course_id, grades) VALUES (?, ?, ?)", (student_id, course_id, grade))

conn.commit()

# Print the tables to verify the data
# print_table(cursor, "student")
# print_table(cursor, "registered_courses")
# print_table(cursor, "grades")


def get_max_grade_from_course(course_id):
    cursor.execute(f"SELECT * FROM {"grades"}")
    rows = cursor.fetchall()
    max_grade = 0
    student = 0
    for row in rows:
        if row[1] == course_id:
         if max_grade < row[2]:
             max_grade = row[2]
             student = row[0]
    print("==============================================")
    for row in rows:
        if row[1] == course_id:
            print(row)
    print("==============================================")
    return(student, max_grade)




def get_avg_of_student(student_id):
    cursor.execute("SELECT grades FROM grades WHERE student_id = ?", (student_id,))
    rows = cursor.fetchall()
    total = sum(r[0] for r in rows)
    return total / len(rows)
            
print(get_max_grade_from_course(105))
print(get_avg_of_student(5))