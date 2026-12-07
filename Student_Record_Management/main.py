"""
Student Record Management System
A beginner-friendly Python + SQLite command-line project.

Run:
    py main.py
"""

import sqlite3

DATABASE_NAME = "students.db"


def connect_database():
    """Open the SQLite database and create the students table if needed."""
    connection = sqlite3.connect(DATABASE_NAME)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            course TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
        """
    )
    connection.commit()
    return connection


def add_student(connection):
    """Collect student details and save one new record."""
    print("\n--- Add Student ---")
    name = input("Enter student name: ").strip()
    age_text = input("Enter age: ").strip()
    course = input("Enter course: ").strip()
    email = input("Enter email: ").strip()

    if not name or not age_text or not course or not email:
        print("All fields are required.")
        return

    if not age_text.isdigit() or int(age_text) <= 0:
        print("Age must be a positive whole number.")
        return

    try:
        connection.execute(
            "INSERT INTO students (name, age, course, email) VALUES (?, ?, ?, ?)",
            (name, int(age_text), course, email),
        )
        connection.commit()
        print("Student added successfully.")
    except sqlite3.IntegrityError:
        print("That email address is already in the records.")


def view_students(connection):
    """Display all student records."""
    print("\n--- All Students ---")
    cursor = connection.execute(
        "SELECT student_id, name, age, course, email FROM students ORDER BY student_id"
    )
    students = cursor.fetchall()

    if not students:
        print("No student records found.")
        return

    print("-" * 78)
    print(f"{'ID':<5} {'NAME':<20} {'AGE':<6} {'COURSE':<18} EMAIL")
    print("-" * 78)
    for student in students:
        student_id, name, age, course, email = student
        print(f"{student_id:<5} {name:<20} {age:<6} {course:<18} {email}")
    print("-" * 78)


def search_student(connection):
    """Search for students by name or email."""
    print("\n--- Search Student ---")
    keyword = input("Enter a name or email to search: ").strip()

    if not keyword:
        print("Please enter a search value.")
        return

    cursor = connection.execute(
        """
        SELECT student_id, name, age, course, email
        FROM students
        WHERE name LIKE ? OR email LIKE ?
        ORDER BY student_id
        """,
        (f"%{keyword}%", f"%{keyword}%"),
    )
    results = cursor.fetchall()

    if not results:
        print("No matching student found.")
        return

    for student in results:
        print(
            f"ID: {student[0]} | Name: {student[1]} | Age: {student[2]} "
            f"| Course: {student[3]} | Email: {student[4]}"
        )


def update_student(connection):
    """Update the course and email for an existing student."""
    print("\n--- Update Student ---")
    student_id_text = input("Enter the student ID to update: ").strip()

    if not student_id_text.isdigit():
        print("Student ID must be a number.")
        return

    student_id = int(student_id_text)
    existing = connection.execute(
        "SELECT student_id FROM students WHERE student_id = ?", (student_id,)
    ).fetchone()

    if existing is None:
        print("Student ID not found.")
        return

    new_course = input("Enter new course: ").strip()
    new_email = input("Enter new email: ").strip()

    if not new_course or not new_email:
        print("Course and email cannot be empty.")
        return

    try:
        connection.execute(
            "UPDATE students SET course = ?, email = ? WHERE student_id = ?",
            (new_course, new_email, student_id),
        )
        connection.commit()
        print("Student record updated successfully.")
    except sqlite3.IntegrityError:
        print("That email address is already used by another student.")


def delete_student(connection):
    """Delete a student record after confirmation."""
    print("\n--- Delete Student ---")
    student_id_text = input("Enter the student ID to delete: ").strip()

    if not student_id_text.isdigit():
        print("Student ID must be a number.")
        return

    student_id = int(student_id_text)
    existing = connection.execute(
        "SELECT name FROM students WHERE student_id = ?", (student_id,)
    ).fetchone()

    if existing is None:
        print("Student ID not found.")
        return

    confirmation = input(
        f"Delete {existing[0]}'s record? Type YES to confirm: "
    ).strip()

    if confirmation == "YES":
        connection.execute(
            "DELETE FROM students WHERE student_id = ?", (student_id,)
        )
        connection.commit()
        print("Student record deleted.")
    else:
        print("Delete cancelled.")


def show_menu():
    """Print the application menu."""
    print("\n========== STUDENT RECORD MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    print("======================================================")


def main():
    """Start the application and keep showing the menu until Exit."""
    connection = connect_database()
    print("Welcome to Student Record Management System!")

    try:
        while True:
            show_menu()
            choice = input("Choose an option (1-6): ").strip()

            if choice == "1":
                add_student(connection)
            elif choice == "2":
                view_students(connection)
            elif choice == "3":
                search_student(connection)
            elif choice == "4":
                update_student(connection)
            elif choice == "5":
                delete_student(connection)
            elif choice == "6":
                print("Thank you for using the application. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 6.")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
