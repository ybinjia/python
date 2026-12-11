
import sqlite3

# Connect to the database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create the student table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        address TEXT NOT NULL,
        age INTEGER NOT NULL
    )
""")
conn.commit()


# Add student
def add_student(name, address, age):
    sql = "INSERT INTO students (name, address, age) VALUES (?, ?, ?)"
    cursor.execute(sql, (name, address, age))
    conn.commit()
    print("Student added.")


# Search student
def search_student(name):
    sql = "SELECT * FROM students WHERE name = ?"
    cursor.execute(sql, (name,))
    students = cursor.fetchall()

    if students:
        for student in students:
            print(student)
    else:
        print("Student not found.")


# Update student
def update_student(student_id, name, address, age):
    sql = """
        UPDATE students
        SET name = ?, address = ?, age = ?
        WHERE id = ?
    """
    cursor.execute(sql, (name, address, age, student_id))
    conn.commit()

    if cursor.rowcount > 0:
        print("Student updated.")
    else:
        print("Student not found.")


# Delete student
def delete_student(student_id):
    sql = "DELETE FROM students WHERE id = ?"
    cursor.execute(sql, (student_id,))
    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted.")
    else:
        print("Student not found.")


# Test functions
if __name__ == "__main__":

    # add_student("Emily", "Albany", 22)
    # add_student("Jack", "Auckland", 24)

    # search_student("Emily")

    # update_student(1, "Emily", "Glenfield", 23)

    # delete_student(2)

    conn.close()
