# Student Record Management System (Python Mini Project)

**Course:** MCA-415 Python Programming  
**University:** Kavayitri Bahinabai Chaudhari North Maharashtra University, Jalgaon  
**Academic Year:** 2024-25 (as shown in the supplied syllabus)

## 1. Project overview
The Student Record Management System is a desktop application built with Python Tkinter and SQLite. It helps a user store, view, search, update, and delete student details. Records can also be imported from and exported to CSV files.

## 2. Main features
- Add a student record
- View all student records in a table
- Search by roll number, name, course, semester, phone, or email
- Update a selected record
- Delete a selected record
- Import records from a CSV file
- Export records to a CSV file
- Validate roll number, name, phone number, and email
- Store data permanently in an SQLite database

## 3. Technologies
- Python 3
- Tkinter and ttk (GUI)
- SQLite (`sqlite3`)
- CSV file handling
- Regular expressions (`re`)

## 4. Requirements
- Python 3.9 or later recommended
- Tkinter (usually included with standard Python installations)
- No third-party Python packages are required

## 5. How to run
1. Extract the ZIP file.
2. Open the extracted folder in VS Code, PyCharm, IDLE, or a terminal.
3. Run:

   `python main.py`

4. The application creates `students.db` automatically in the current working directory.
5. Fill all six fields and click **Add Student**.
6. Select a row to update or delete it.
7. Use the search box to filter records.

## 6. CSV format
The CSV file should contain six columns in this order:

`Roll Number, Name, Course, Semester, Phone, Email`

The import function accepts a heading row. Example:

`101, Rahul Patil, MCA, 1, 9876543210, rahul@example.com`

## 7. Syllabus mapping (MCA-415)
| Syllabus unit/topic | Where it is used |
|---|---|
| Unit 1: Variables, data types, operators, conditions, loops | Form values, validation, loops, and application logic |
| Unit 2: Functions, classes, constructors, methods, modules, OOP | `DatabaseManager` and `StudentRecordApp` classes and their methods |
| Unit 3: Strings, lists, tuples, dictionaries | String validation/search, list of rows, tuple records, dictionaries for labels and widths |
| Unit 4: Files, directories, OS/path concepts, exceptions, regular expressions | CSV import/export, file dialogs, `try/except`, regex validation |
| Unit 5: Python GUI programming, Tkinter widgets, layouts, buttons | Labels, entries, buttons, frames, Treeview, scrollbar |
| Unit 6: Text processing, file searching, database, SQL, transactions | Search function, SQLite table, SQL INSERT/SELECT/UPDATE/DELETE, commits |

## 8. Database table
Table name: `students`

| Field | Type | Description |
|---|---|---|
| roll_no | TEXT | Primary key |
| name | TEXT | Student name |
| course | TEXT | Course name |
| semester | TEXT | Semester |
| phone | TEXT | 10-digit phone |
| email | TEXT | Email address |

## 9. Testing
1. Add a valid student and confirm it appears in the table.
2. Try adding the same roll number again; the application should show a duplicate warning.
3. Enter an invalid phone number; the application should reject it.
4. Search using part of a student's name.
5. Select a record, change its course, and update it.
6. Select a record and delete it after confirmation.
7. Export records to CSV and open the CSV file.
8. Import a correctly formatted CSV file.

## 10. Conclusion
This project demonstrates how Python can be used to create a simple database-driven desktop application. It combines object-oriented programming, Python data structures, file handling, regular expressions, exception handling, Tkinter GUI development, and SQLite database connectivity.
