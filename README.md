
# Student Management System

A Python-based Student Management System that allows users to manage student records and attendance using an SQLite database.

## Features

- Add new students
- Display all student records
- Search students by roll number
- Update student details
- Delete student records
- Mark student attendance
- Display attendance records
- Input validation
- SQLite database integration
- Automated testing using Pytest

## Technologies Used

- Python
- SQLite
- Pytest
- Git and GitHub

## Project Structure

```text
Student-Management-System/
├── config/
├── docs/
├── src/
│   ├── main.py
│   ├── student.py
│   ├── attendance.py
│   └── database.py
├── tests/
│   └── test_student.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Shivani2046/Student-Management-System.git
```

### 2. Open the project folder

```bash
cd Student-Management-System
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python src/main.py
```

The SQLite database will be created automatically when the application starts.

## Run Automated Tests

```bash
python -m pytest -v
```

## Testing

The project currently includes 8 automated tests covering student operations and attendance management.

## Author

Shivani Mahurkar

## Application Screenshots

### 1. Main Menu
![Main Menu](ScreenShots/Main%20menu.png)

### 2. Student Records
![Student Records](ScreenShots/Student%20Records.png)

### 3. Attendance Records
![Attendance Records](ScreenShots/Attendance-Records.png)
