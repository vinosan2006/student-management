from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret"

# -----------------------------
# Singleton Pattern
# -----------------------------

class SystemSingleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("System Initialized")
            cls._instance = super(SystemSingleton, cls).__new__(cls)
        return cls._instance

system = SystemSingleton()

# -----------------------------
# Database Connection
# -----------------------------

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_table():

    conn = get_db()

    # Create table if it does not exist
    conn.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        attendance TEXT,
        marks INTEGER
    )
    """)

    # Check existing columns
    columns = conn.execute("PRAGMA table_info(students)").fetchall()
    column_names = [col[1] for col in columns]

    # Add dept column if missing
    if "dept" not in column_names:
        conn.execute("ALTER TABLE students ADD COLUMN dept TEXT")

    conn.commit()
    conn.close()

create_table()

# -----------------------------
# MVC Pattern (Model)
# -----------------------------

class StudentModel:

    def add_student(self, name, dept, attendance, marks):

        conn = get_db()

        conn.execute(
        "INSERT INTO students(name,dept,attendance,marks) VALUES(?,?,?,?)",
        (name, dept, attendance, marks))

        conn.commit()
        conn.close()


    def get_students(self):

        conn = get_db()

        data = conn.execute(
        "SELECT * FROM students").fetchall()

        conn.close()

        return data


    def get_student(self, id):

        conn = get_db()

        data = conn.execute(
        "SELECT * FROM students WHERE id=?", (id,)
        ).fetchone()

        conn.close()

        return data


    def update_student(self, id, name, dept, attendance, marks):

        conn = get_db()

        conn.execute("""
        UPDATE students
        SET name=?, dept=?, attendance=?, marks=?
        WHERE id=?
        """, (name, dept, attendance, marks, id))

        conn.commit()
        conn.close()


    def delete_student(self, id):

        conn = get_db()

        conn.execute(
        "DELETE FROM students WHERE id=?", (id,)
        )

        conn.commit()
        conn.close()


student_model = StudentModel()

# -----------------------------
# Factory Pattern
# -----------------------------

class User:
    pass


class Admin(User):

    def role(self):
        return "Admin"


class UserFactory:

    def create_user(self, role):

        if role == "admin":
            return Admin()


factory = UserFactory()

# -----------------------------
# Login Page
# -----------------------------

@app.route("/")
def login_page():
    return render_template("login.html")


# -----------------------------
# Login Check
# -----------------------------

@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    if username == "admin" and password == "1234":

        session["user"] = username
        factory.create_user("admin")

        return redirect(url_for("dashboard"))

    return "Invalid Login"


# -----------------------------
# Logout
# -----------------------------

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# -----------------------------
# Dashboard
# -----------------------------

@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    return render_template("dashboard.html", user=session["user"])


# -----------------------------
# Students Table
# -----------------------------

@app.route("/students")
def students():

    if "user" not in session:
        return redirect("/")

    data = student_model.get_students()

    return render_template(
        "students.html",
        students=data,
        user=session["user"]
    )


# -----------------------------
# Add Student
# -----------------------------

@app.route("/add_student", methods=["GET", "POST"])
def add_student():

    if "user" not in session:
        return redirect("/")

    if request.method == "POST":

        name = request.form["name"]
        dept = request.form["dept"]
        attendance = request.form["attendance"]
        marks = request.form["marks"]

        student_model.add_student(
            name, dept, attendance, marks
        )

        return redirect(url_for("students"))

    return render_template("add_student.html", user=session["user"])


# -----------------------------
# Update Student
# -----------------------------

@app.route("/update/<int:id>", methods=["GET", "POST"])
def update_student(id):

    if "user" not in session:
        return redirect("/")

    if request.method == "POST":

        name = request.form["name"]
        dept = request.form["dept"]
        attendance = request.form["attendance"]
        marks = request.form["marks"]

        student_model.update_student(
            id, name, dept, attendance, marks
        )

        return redirect(url_for("students"))

    student = student_model.get_student(id)

    return render_template(
        "update_student.html",
        student=student,
        user=session["user"]
    )


# -----------------------------
# Delete Student
# -----------------------------

@app.route("/delete/<int:id>")
def delete_student(id):

    if "user" not in session:
        return redirect("/")

    student_model.delete_student(id)

    return redirect(url_for("students"))


# -----------------------------
# Run Server
# -----------------------------

if __name__ == "__main__":
    app.run(debug=True)