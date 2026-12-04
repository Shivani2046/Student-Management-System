
import sys
from pathlib import Path

import pytest

# Add src folder to Python path
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

import database

from student import (
    add_student,
    display_students,
    search_student,
    update_student,
    delete_student
)
from attendance import mark_attendance, display_attendance



# Create a separate temporary database for every test
@pytest.fixture(autouse=True)
def setup_test_database(tmp_path, monkeypatch):

    test_db = tmp_path / "test_students.db"

    monkeypatch.setattr(database, "DATABASE_PATH", test_db)

    database.initialize_database()


# Test 1: Add student
def test_add_student(capsys):

    add_student(101, "Rahul", 21, "IT", 95)

    display_students()

    output = capsys.readouterr().out

    assert "Student added successfully!" in output
    assert "Rahul" in output


# Test 2: Duplicate roll number
def test_duplicate_student(capsys):

    add_student(101, "Rahul", 21, "IT", 95)
    add_student(101, "Amit", 22, "CS", 85)

    output = capsys.readouterr().out

    assert "Error adding student:" in output


# Test 3: Search student
def test_search_student(capsys):

    add_student(102, "Amit", 22, "CS", 85)

    search_student(102)

    output = capsys.readouterr().out

    assert "Student found!" in output
    assert "Amit" in output


# Test 4: Update student
def test_update_student(capsys):

    add_student(103, "Riya", 20, "IT", 90)

    update_student(103, "Priya", 21, "CS", 95)

    display_students()

    output = capsys.readouterr().out

    assert "Student updated successfully!" in output
    assert "Priya" in output


# Test 5: Delete student
def test_delete_student(capsys):

    add_student(104, "Neha", 21, "IT", 88)

    delete_student(104)

    display_students()

    output = capsys.readouterr().out

    assert "Student deleted successfully!" in output
    assert "No students found!" in output
    


# Test 6: Mark attendance
def test_mark_attendance(capsys):

    add_student(105, "Sneha", 21, "IT", 90)

    mark_attendance(105, "Present")

    output = capsys.readouterr().out

    assert "Attendance marked successfully!" in output


# Test 7: Prevent duplicate attendance
def test_duplicate_attendance(capsys):

    add_student(106, "Karan", 22, "CS", 85)

    mark_attendance(106, "Present")
    mark_attendance(106, "Absent")

    output = capsys.readouterr().out

    assert "Attendance already marked for today!" in output


# Test 8: Display attendance
def test_display_attendance(capsys):

    add_student(107, "Priya", 20, "IT", 95)

    mark_attendance(107, "Present")
    display_attendance()

    output = capsys.readouterr().out

    assert "Priya" in output
    assert "Present" in output
