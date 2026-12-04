
from database import get_connection
from datetime import date


# Mark student attendance
def mark_attendance(roll_no, status):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT name FROM students WHERE roll_no = ?",
        (roll_no,)
    )

    student = cursor.fetchone()

    if student is None:
        print("Student not found!")
        connection.close()
        return

    student_name = student[0]
    today = str(date.today())

    # Prevent duplicate attendance on the same day
    cursor.execute("""
        SELECT * FROM attendance
        WHERE roll_no = ? AND date = ?
    """, (roll_no, today))

    existing_record = cursor.fetchone()

    if existing_record:
        print("Attendance already marked for today!")
    else:
        cursor.execute("""
            INSERT INTO attendance (roll_no, name, date, status)
            VALUES (?, ?, ?, ?)
        """, (roll_no, student_name, today, status))

        connection.commit()
        print("Attendance marked successfully!")

    connection.close()


# Display attendance
def display_attendance():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM attendance")
    records = cursor.fetchall()

    if not records:
        print("No attendance records found!")
    else:
        print("\n========== ATTENDANCE RECORDS ==========")

        for record in records:
            print("--------------------------------")
            print("Roll Number:", record[1])
            print("Name:", record[2])
            print("Date:", record[3])
       
from database import get_connection
from datetime import date


# Mark student attendance
def mark_attendance(roll_no, status):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT name FROM students WHERE roll_no = ?",
        (roll_no,)
    )

    student = cursor.fetchone()

    if student is None:
        print("Student not found!")
        connection.close()
        return

    student_name = student[0]
    today = str(date.today())

    # Prevent duplicate attendance on the same day
    cursor.execute("""
        SELECT * FROM attendance
        WHERE roll_no = ? AND date = ?
    """, (roll_no, today))

    existing_record = cursor.fetchone()

    if existing_record:
        print("Attendance already marked for today!")
    else:
        cursor.execute("""
            INSERT INTO attendance (roll_no, name, date, status)
            VALUES (?, ?, ?, ?)
        """, (roll_no, student_name, today, status))

        connection.commit()
        print("Attendance marked successfully!")

    connection.close()


# Display attendance
def display_attendance():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM attendance")
    records = cursor.fetchall()

    if not records:
        print("No attendance records found!")
    else:
        print("\n========== ATTENDANCE RECORDS ==========")

        for record in records:
            print("--------------------------------")
            print("Roll Number:", record[1])
            print("Name:", record[2])
            print("Date:", record[3])
            print("Status:", record[4])

        print("=======================================")

    connection.close()
    print("Status:", record[4])

    print("=======================================")

    connection.close()
