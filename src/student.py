students = []

# Add student
def add_student(roll_no, name, age):
    student = {
        "roll_no": roll_no,
        "name": name,
        "age": age
    }

    students.append(student)
    print("Student added successfully!")


# Display students
def display_students():
    for student in students:
        print(student)


# Update student
def update_student(roll_no, new_name):
    for student in students:
        if student["roll_no"] == roll_no:
            student["name"] = new_name
            print("Student updated successfully!")
            return

    print("Student not found!")


# Delete student
def delete_student(roll_no):
    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")
    
    # Search student by roll number
def search_student(roll_no):
    for student in students:
        if student["roll_no"] == roll_no:
            print("Student found:", student)
            return

    print("Student not found!")