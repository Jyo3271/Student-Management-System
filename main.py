import sqlite3

DB_NAME = "students.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            cgpa REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def get_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")

def get_cgpa():
    while True:
        try:
            cgpa = float(input("Enter CGPA (0 to 10): "))
            if 0 <= cgpa <= 10:
                return cgpa
            print("CGPA must be between 0 and 10.")
        except ValueError:
            print("Please enter a valid number.")

def add_student():
    print("\n--- Add Student ---")
    roll_no = get_text("Enter roll number: ")
    name = get_text("Enter name: ")
    department = get_text("Enter department: ")
    cgpa = get_cgpa()

    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO students (roll_no, name, department, cgpa) VALUES (?, ?, ?, ?)",
            (roll_no, name, department, cgpa),
        )
        conn.commit()
        print("Student added successfully.")
    except sqlite3.IntegrityError:
        print("A student with this roll number already exists.")
    finally:
        conn.close()

def print_students(rows):
    if not rows:
        print("No students found.")
        return
    print(f"\n{'ID':<5}{'Roll No':<12}{'Name':<22}{'Department':<14}{'CGPA':<6}")
    print("-" * 59)
    for row in rows:
        print(f"{row[0]:<5}{row[1]:<12}{row[2]:<22}{row[3]:<14}{row[4]:<6}")

def view_students():
    print("\n--- All Students ---")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, roll_no, name, department, cgpa FROM students ORDER BY roll_no"
    )
    rows = cur.fetchall()
    conn.close()
    print_students(rows)

def search_student():
    print("\n--- Search Student ---")
    keyword = get_text("Enter roll number or name to search: ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, roll_no, name, department, cgpa FROM students "
        "WHERE roll_no = ? OR name LIKE ?",
        (keyword, f"%{keyword}%"),
    )
    rows = cur.fetchall()
    conn.close()
    print_students(rows)

def get_student_by_roll(roll_no):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, roll_no, name, department, cgpa FROM students WHERE roll_no = ?",
        (roll_no,),
    )
    row = cur.fetchone()
    conn.close()
    return row

def update_student():
    print("\n--- Update Student ---")
    roll_no = get_text("Enter roll number of the student to update: ")
    student = get_student_by_roll(roll_no)
    if student is None:
        print("No student found with that roll number.")
        return

    print_students([student])
    print("Press Enter to keep the current value.")

    new_name = input(f"New name [{student[2]}]: ").strip() or student[2]
    new_department = input(f"New department [{student[3]}]: ").strip() or student[3]

    while True:
        cgpa_text = input(f"New CGPA [{student[4]}]: ").strip()
        if cgpa_text == "":
            new_cgpa = student[4]
            break
        try:
            new_cgpa = float(cgpa_text)
            if 0 <= new_cgpa <= 10:
                break
            print("CGPA must be between 0 and 10.")
        except ValueError:
            print("Please enter a valid number.")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE students SET name = ?, department = ?, cgpa = ? WHERE roll_no = ?",
        (new_name, new_department, new_cgpa, roll_no),
    )
    conn.commit()
    conn.close()
    print("Student updated successfully.")

def delete_student():
    print("\n--- Delete Student ---")
    roll_no = get_text("Enter roll number of the student to delete: ")
    student = get_student_by_roll(roll_no)
    if student is None:
        print("No student found with that roll number.")
        return

    print_students([student])
    confirm = input("Are you sure you want to delete this student? (y/n): ")
    if confirm.strip().lower() != "y":
        print("Delete cancelled.")
        return

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE roll_no = ?", (roll_no,))
    conn.commit()
    conn.close()
    print("Student deleted successfully.")

def show_statistics():
    print("\n--- Statistics ---")
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*), AVG(cgpa), MAX(cgpa), MIN(cgpa) FROM students")
    total, avg_cgpa, max_cgpa, min_cgpa = cur.fetchone()

    if total == 0:
        print("No students in the database yet.")
        conn.close()
        return

    print(f"Total students : {total}")
    print(f"Average CGPA   : {avg_cgpa:.2f}")
    print(f"Highest CGPA   : {max_cgpa}")
    print(f"Lowest CGPA    : {min_cgpa}")

    cur.execute(
        "SELECT roll_no, name, department, cgpa FROM students "
        "WHERE cgpa = (SELECT MAX(cgpa) FROM students)"
    )
    print("\nTopper(s):")
    for roll_no, name, department, cgpa in cur.fetchall():
        print(f"  {name} ({roll_no}, {department}) - {cgpa}")

    cur.execute(
        "SELECT department, COUNT(*), AVG(cgpa) FROM students "
        "GROUP BY department ORDER BY department"
    )
    print("\nDepartment-wise:")
    for department, count, avg in cur.fetchall():
        print(f"  {department:<12} students: {count:<3} avg CGPA: {avg:.2f}")

    conn.close()

def main():
    create_table()
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Statistics")
        print("7. Exit")
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            show_statistics()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-7.")

if __name__ == "__main__":
    main()