# Student Record Management System

A beginner-friendly command-line project using Python and SQLite.

## Features
- Add a student
- View all students
- Search by name or email
- Update a student's course and email
- Delete a student record with confirmation
- Store records permanently in an SQLite database (`students.db`)

## Requirements
- Windows 10/11
- Python 3.10 or newer
- No extra Python packages are required. SQLite support is included in Python's standard library.

## Run on Windows
1. Extract the ZIP file.
2. Open the extracted `Student_Record_Management` folder in Visual Studio Code.
3. Open Terminal > New Terminal.
4. Run:

   ```powershell
   py main.py
   ```

5. Choose an option from the menu (1 to 6).

The `students.db` file is created automatically in the project folder the first time you run the program.

## Suggested practice
1. Add two sample students using fictional details.
2. View all records.
3. Search for one student.
4. Update that student's course and email.
5. Delete a sample record.
6. Run the program again and check that remaining records are still saved.

## Important learning notes
- `sqlite3.connect()` opens or creates the database file.
- `CREATE TABLE IF NOT EXISTS` creates the table only if it does not already exist.
- `INSERT`, `SELECT`, `UPDATE`, and `DELETE` are SQL operations.
- `?` placeholders safely pass values into SQL queries.
- `commit()` saves database changes.
- `fetchall()` retrieves all rows returned by a query.

## Before adding this to a resume
Run and test every feature yourself. Be ready to explain the code and demonstrate the application. Do not claim features or skills you cannot explain.
