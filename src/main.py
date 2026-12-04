
from student import (
    add_student,
    display_students,
    search_student,
    update_student,
    delete_student
)

from attendance import mark_attendance, display_attendance
from database import initialize_database


# Input validation for integer values
def get_integer(message, minimum=None):

    while True:
        try:
            value = int(input(message))

            if minimum is not None and value < minimum:
                print(f"Value must be at least {minimum}!")
                continue

            return value

        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Input validation for decimal values
def get_float(message, minimum=None, maximum=None):

    while True:
        try:
            value = float(input(message))

            if minimum is not None and value < minimum:
                print(f"Value must be at least {minimum}!")
                continue

            if maximum is not None and value > maximum:
                print(f"Value must not exceed {maximum}!")
                continue

            return value

        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Input validation for text
def get_text(message):

    while True:
        value = input(message).strip()

        if value:
            return value

        print("This field cannot be empty!")


# Display menu
def display_menu():

    print("\n================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("================================")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Mark Attendance")
    print("7. Display Attendance")
    print("8. Exit")
    print("================================")


# Main function
def main():

    while True:

        display_menu()

        choice = input("Enter your choice (1-8): ").strip()

        # Add Student
        if choice == "1":

            print("\n--- Add New Student ---")

            roll_no = get_integer("Enter Roll Number: ", 1)
            name = get_text("Enter Student Name: ")
            age = get_integer("Enter Age: ", 1)
            department = get_text("Enter Department: ")
            marks = get_float("Enter Marks (0-100): ", 0, 100)

            add_student(roll_no, name, age, department, marks)

        # Display Students
        elif choice == "2":

            display_students()

        # Search Student
        elif choice == "3":

            roll_no = get_integer("Enter Roll Number to Search: ", 1)
            search_student(roll_no)

        # Update Student
        elif choice == "4":

            print("\n--- Update Student ---")

            roll_no = get_integer("Enter Roll Number: ", 1)
            new_name = get_text("Enter New Name: ")
            new_age = get_integer("Enter New Age: ", 1)
            new_department = get_text("Enter New Department: ")
            new_marks = get_float("Enter New Marks (0-100): ", 0, 100)

            update_student(
                roll_no,
                new_name,
                new_age,
                new_department,
                new_marks
            )

        # Delete Student
        elif choice == "5":

            print("\n--- Delete Student ---")

            roll_no = get_integer("Enter Roll Number to Delete: ", 1)
            delete_student(roll_no)

        # Mark Attendance
        elif choice == "6":

            print("\n--- Mark Attendance ---")

            roll_no = get_integer("Enter Roll Number: ", 1)

            while True:
                status = input(
                    "Enter Attendance (Present/Absent): "
                ).strip().capitalize()

                if status in ("Present", "Absent"):
                    break

                print("Invalid status! Enter Present or Absent.")

            mark_attendance(roll_no, status)

        # Display Attendance
        elif choice == "7":

            display_attendance()

        # Exit
        elif choice == "8":

            print("Thank you for using Student Management System!")
            break

        else:

            print("Invalid choice! Please enter 1 to 8.")


if __name__ == "__main__":

    initialize_database()
    main()
