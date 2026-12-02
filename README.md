# Student Management System

A menu-driven command-line application to manage student records, built with Python and SQLite.

## Features
- Add a student (roll number, name, department, CGPA)
- View all students in a formatted table
- Search by roll number or name
- Update student details
- Delete a student, with confirmation
- Statistics: total students, average, highest and lowest CGPA, topper(s) and department-wise summary
- Input validation and duplicate roll number handling

## Tech stack
Python 3, SQLite (sqlite3 module, built into Python)

## How to run
1. Install Python 3
2. Download `main.py`
3. Run: `python main.py`

The database file `students.db` is created automatically on the first run.

## What I learned
- SQL operations: INSERT, SELECT, UPDATE, DELETE, GROUP BY and aggregate functions
- Parameterised queries to prevent SQL injection
- Input validation and error handling in Python

## Future improvements
- Web interface using Streamlit
- Export student data to CSV
- Marks and attendance tracking