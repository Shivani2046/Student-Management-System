attendance_records = []

# Mark student attendance
def mark_attendance(roll_no, name, status):
    record = {
        "roll_no": roll_no,
        "name": name,
        "status": status
    }

    attendance_records.append(record)
    print("Attendance marked successfully!")


# Display attendance
def display_attendance():
    for record in attendance_records:
        print(record)