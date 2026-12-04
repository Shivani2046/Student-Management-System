
from database import get_connection


# Add student
def add_student(roll_no, name, age, department, marks):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO students
            (roll_no, name, age, department, marks)
            VALUES (?, ?, ?, ?, ?)
        """, (roll_no, name, age, department, marks))

        connection.commit()
        print("Student added successfully!")

    except Exception as e:
        print("Error adding student:", e)

    finally:
        connection.close()


# Display all students
def display_students():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if not students:
        print("No students found!")
    else:
        print("\n========== STUDENT RECORDS ==========")

        for student in students:
            print("--------------------------------")
            print("Roll Number:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Department:", student[3])
            print("Marks:", student[4])

        print("=====================================")

    connection.close()


# Search student
def search_student(roll_no):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE roll_no = ?",
        (roll_no,)
    )

    student = cursor.fetchone()

    if student:
        print("\nStudent found!")
        print("Roll Number:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Department:", student[3])
        print("Marks:", student[4])
    else:
        print("Student not found!")

    connection.close()


# Update student
def update_student(roll_no, new_name, new_age, new_department, new_marks):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, department = ?, marks = ?
        WHERE roll_no = ?
    """, (new_name, new_age, new_department, new_marks, roll_no))

    connection.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found!")

    connection.close()


# Delete student
def delete_student(roll_no):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE roll_no = ?",
        (roll_no,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")

    connection.close()
