"""
Student Record Management System
MCA-415 Python Programming Mini Project

Concepts demonstrated:
- Python basics, variables, operators, conditions and loops
- Functions, classes, constructors, inheritance-style OOP structure
- Lists, tuples, dictionaries and string operations
- File handling and CSV import/export
- Regular expressions and exception handling
- Tkinter GUI programming
- SQLite database connectivity and SQL CRUD operations
"""

import csv
import re
import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox, filedialog


DB_NAME = "students.db"


class DatabaseManager:
    """Handles SQLite database creation and student records."""

    def __init__(self, db_name=DB_NAME):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                roll_no TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                course TEXT NOT NULL,
                semester TEXT NOT NULL,
                phone TEXT NOT NULL,
                email TEXT NOT NULL
            )
        """)
        self.connection.commit()

    def add_student(self, student):
        self.cursor.execute("""
            INSERT INTO students (roll_no, name, course, semester, phone, email)
            VALUES (?, ?, ?, ?, ?, ?)
        """, student)
        self.connection.commit()

    def update_student(self, student):
        self.cursor.execute("""
            UPDATE students
            SET name=?, course=?, semester=?, phone=?, email=?
            WHERE roll_no=?
        """, (student[1], student[2], student[3], student[4], student[5], student[0]))
        self.connection.commit()
        return self.cursor.rowcount

    def delete_student(self, roll_no):
        self.cursor.execute("DELETE FROM students WHERE roll_no=?", (roll_no,))
        self.connection.commit()
        return self.cursor.rowcount

    def get_all_students(self):
        self.cursor.execute("""
            SELECT roll_no, name, course, semester, phone, email
            FROM students ORDER BY roll_no
        """)
        return self.cursor.fetchall()

    def search_students(self, keyword):
        pattern = f"%{keyword}%"
        self.cursor.execute("""
            SELECT roll_no, name, course, semester, phone, email
            FROM students
            WHERE roll_no LIKE ? OR name LIKE ? OR course LIKE ?
               OR semester LIKE ? OR phone LIKE ? OR email LIKE ?
            ORDER BY roll_no
        """, (pattern, pattern, pattern, pattern, pattern, pattern))
        return self.cursor.fetchall()

    def import_students(self, rows):
        count = 0
        for row in rows:
            self.cursor.execute("""
                INSERT OR REPLACE INTO students
                (roll_no, name, course, semester, phone, email)
                VALUES (?, ?, ?, ?, ?, ?)
            """, row)
            count += 1
        self.connection.commit()
        return count

    def close(self):
        self.connection.close()


class StudentRecordApp:
    """Main Tkinter application."""

    def __init__(self, root):
        self.root = root
        self.root.title("Student Record Management System")
        self.root.geometry("1050x650")
        self.root.minsize(900, 580)

        self.database = DatabaseManager()
        self.selected_roll_no = None

        self.roll_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.course_var = tk.StringVar()
        self.semester_var = tk.StringVar()
        self.phone_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.search_var = tk.StringVar()

        self.create_widgets()
        self.load_students()
        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

    def create_widgets(self):
        title = ttk.Label(
            self.root,
            text="STUDENT RECORD MANAGEMENT SYSTEM",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=12)

        form = ttk.LabelFrame(self.root, text="Student Details", padding=12)
        form.pack(fill="x", padx=15, pady=5)

        fields = [
            ("Roll Number", self.roll_var),
            ("Student Name", self.name_var),
            ("Course", self.course_var),
            ("Semester", self.semester_var),
            ("Phone Number", self.phone_var),
            ("Email Address", self.email_var),
        ]

        for index, (label, variable) in enumerate(fields):
            row, col = divmod(index, 3)
            ttk.Label(form, text=label).grid(
                row=row * 2, column=col, sticky="w", padx=8, pady=(4, 0)
            )
            ttk.Entry(form, textvariable=variable, width=30).grid(
                row=row * 2 + 1, column=col, sticky="ew", padx=8, pady=(0, 8)
            )

        for col in range(3):
            form.columnconfigure(col, weight=1)

        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill="x", padx=15, pady=8)

        ttk.Button(button_frame, text="Add Student", command=self.add_student).pack(side="left", padx=4)
        ttk.Button(button_frame, text="Update Selected", command=self.update_student).pack(side="left", padx=4)
        ttk.Button(button_frame, text="Delete Selected", command=self.delete_student).pack(side="left", padx=4)
        ttk.Button(button_frame, text="Clear Form", command=self.clear_form).pack(side="left", padx=4)
        ttk.Button(button_frame, text="Export CSV", command=self.export_csv).pack(side="right", padx=4)
        ttk.Button(button_frame, text="Import CSV", command=self.import_csv).pack(side="right", padx=4)

        search_frame = ttk.Frame(self.root)
        search_frame.pack(fill="x", padx=15, pady=8)
        ttk.Label(search_frame, text="Search records:").pack(side="left", padx=(0, 8))
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=40)
        search_entry.pack(side="left", padx=4)
        search_entry.bind("<KeyRelease>", lambda event: self.search_students())
        ttk.Button(search_frame, text="Show All", command=self.load_students).pack(side="left", padx=5)

        table_frame = ttk.Frame(self.root)
        table_frame.pack(fill="both", expand=True, padx=15, pady=5)

        columns = ("roll_no", "name", "course", "semester", "phone", "email")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=14)

        headings = {
            "roll_no": "Roll Number",
            "name": "Student Name",
            "course": "Course",
            "semester": "Semester",
            "phone": "Phone",
            "email": "Email",
        }
        widths = {"roll_no": 100, "name": 180, "course": 130,
                  "semester": 100, "phone": 130, "email": 220}

        for column in columns:
            self.tree.heading(column, text=headings[column])
            self.tree.column(column, width=widths[column], anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.tree.bind("<<TreeviewSelect>>", self.select_record)

        self.status_var = tk.StringVar(value="Ready")
        ttk.Label(self.root, textvariable=self.status_var, relief="sunken", anchor="w").pack(
            fill="x", side="bottom"
        )

    def validate_form(self):
        roll = self.roll_var.get().strip()
        name = self.name_var.get().strip()
        course = self.course_var.get().strip()
        semester = self.semester_var.get().strip()
        phone = self.phone_var.get().strip()
        email = self.email_var.get().strip()

        if not all([roll, name, course, semester, phone, email]):
            messagebox.showwarning("Missing Details", "Please fill in all fields.")
            return None

        if not re.fullmatch(r"[A-Za-z0-9-]{1,15}", roll):
            messagebox.showwarning("Invalid Roll Number", "Use letters, numbers or hyphens (maximum 15 characters).")
            return None

        if not re.fullmatch(r"[A-Za-z .'-]{2,60}", name):
            messagebox.showwarning("Invalid Name", "Enter a valid name using letters and basic punctuation.")
            return None

        if not re.fullmatch(r"[0-9]{10}", phone):
            messagebox.showwarning("Invalid Phone", "Phone number must contain exactly 10 digits.")
            return None

        email_pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
        if not re.fullmatch(email_pattern, email):
            messagebox.showwarning("Invalid Email", "Please enter a valid email address.")
            return None

        # A tuple is used to keep the record in a fixed order.
        return (roll, name, course, semester, phone, email)

    def add_student(self):
        student = self.validate_form()
        if student is None:
            return
        try:
            self.database.add_student(student)
            messagebox.showinfo("Success", "Student record added successfully.")
            self.clear_form()
            self.load_students()
        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate Roll Number", "This roll number already exists.")
        except sqlite3.Error as error:
            messagebox.showerror("Database Error", str(error))

    def update_student(self):
        if not self.selected_roll_no:
            messagebox.showwarning("Select Record", "Select a student record from the table first.")
            return
        student = self.validate_form()
        if student is None:
            return
        if student[0] != self.selected_roll_no:
            messagebox.showwarning("Roll Number", "The selected record's roll number cannot be changed.")
            return
        try:
            changed = self.database.update_student(student)
            if changed:
                messagebox.showinfo("Success", "Student record updated.")
            else:
                messagebox.showinfo("Not Found", "No matching student record was found.")
            self.clear_form()
            self.load_students()
        except sqlite3.Error as error:
            messagebox.showerror("Database Error", str(error))

    def delete_student(self):
        if not self.selected_roll_no:
            messagebox.showwarning("Select Record", "Select a student record from the table first.")
            return
        confirm = messagebox.askyesno("Confirm Delete", "Delete the selected student record?")
        if confirm:
            try:
                self.database.delete_student(self.selected_roll_no)
                self.clear_form()
                self.load_students()
                messagebox.showinfo("Success", "Student record deleted.")
            except sqlite3.Error as error:
                messagebox.showerror("Database Error", str(error))

    def load_students(self):
        self.search_var.set("")
        self.display_rows(self.database.get_all_students())

    def search_students(self):
        keyword = self.search_var.get().strip()
        rows = self.database.search_students(keyword)
        self.display_rows(rows)

    def display_rows(self, rows):
        # Clear old rows, then insert the latest list of tuples.
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in rows:
            self.tree.insert("", "end", values=row)
        self.status_var.set(f"Total records displayed: {len(rows)}")

    def select_record(self, event=None):
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0], "values")
        self.selected_roll_no = values[0]
        variables = [
            self.roll_var, self.name_var, self.course_var,
            self.semester_var, self.phone_var, self.email_var
        ]
        for variable, value in zip(variables, values):
            variable.set(value)

    def clear_form(self):
        for variable in [
            self.roll_var, self.name_var, self.course_var,
            self.semester_var, self.phone_var, self.email_var
        ]:
            variable.set("")
        self.selected_roll_no = None
        for item in self.tree.selection():
            self.tree.selection_remove(item)

    def export_csv(self):
        rows = self.database.get_all_students()
        if not rows:
            messagebox.showinfo("No Data", "There are no records to export.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            title="Save student records"
        )
        if not path:
            return
        try:
            with open(path, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["Roll Number", "Name", "Course", "Semester", "Phone", "Email"])
                writer.writerows(rows)
            messagebox.showinfo("Export Complete", f"Records exported to:\n{path}")
        except OSError as error:
            messagebox.showerror("File Error", str(error))

    def import_csv(self):
        path = filedialog.askopenfilename(
            filetypes=[("CSV files", "*.csv")],
            title="Select student CSV file"
        )
        if not path:
            return
        try:
            with open(path, "r", newline="", encoding="utf-8-sig") as file:
                reader = csv.reader(file)
                rows = list(reader)  # list data structure
            if rows and rows[0][0].strip().lower() in ("roll number", "roll_no"):
                rows = rows[1:]  # skip heading row

            valid_rows = []
            for row in rows:
                if len(row) == 6:
                    valid_rows.append(tuple(value.strip() for value in row))

            if not valid_rows:
                messagebox.showwarning("No Valid Data", "The selected CSV contains no valid six-column records.")
                return

            count = self.database.import_students(valid_rows)
            self.load_students()
            messagebox.showinfo("Import Complete", f"{count} record(s) imported.")
        except (OSError, csv.Error, sqlite3.Error) as error:
            messagebox.showerror("Import Error", str(error))

    def close_app(self):
        self.database.close()
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    app = StudentRecordApp(window)
    window.mainloop()
