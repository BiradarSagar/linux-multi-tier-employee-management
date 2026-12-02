
import os
from pathlib import Path

import pymysql
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv

from database import get_db_connection

# Load environment variables
load_dotenv(Path(__file__).resolve().parent / ".env")

# Initialize Flask application
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")


# 1. DASHBOARD - Display all employees
@app.route("/")
def dashboard():
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM employees ORDER BY id DESC")
            employees = cursor.fetchall()

            cursor.execute("SELECT COUNT(*) AS total FROM employees")
            total = cursor.fetchone()["total"]

        return render_template(
            "dashboard.html",
            employees=employees,
            total=total
        )
    finally:
        connection.close()


# 2. ADD EMPLOYEE
@app.route("/employees/add", methods=["GET", "POST"])
def add_employee():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        department = request.form.get("department", "").strip()
        salary = request.form.get("salary") or None

        if not name or not email:
            flash("Name and email are required.", "error")
            return redirect(url_for("add_employee"))

        connection = get_db_connection()

        try:
            with connection.cursor() as cursor:
                sql = """
                    INSERT INTO employees
                    (name, email, department, salary)
                    VALUES (%s, %s, %s, %s)
                """
                cursor.execute(
                    sql,
                    (name, email, department or None, salary)
                )

            connection.commit()

        except pymysql.err.IntegrityError:
            connection.rollback()
            flash(
                "This email address is already registered!",
                "error"
            )
            return redirect(url_for("add_employee"))

        finally:
            connection.close()

        flash("Employee added successfully!", "success")
        return redirect(url_for("dashboard"))

    return render_template("add_employee.html")


# 3. EDIT EMPLOYEE
@app.route("/employees/<int:employee_id>/edit", methods=["GET", "POST"])
def edit_employee(employee_id):
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            if request.method == "POST":
                name = request.form.get("name", "").strip()
                email = request.form.get("email", "").strip()
                department = request.form.get("department", "").strip()
                salary = request.form.get("salary") or None

                if not name or not email:
                    flash("Name and email are required.", "error")
                    return redirect(
                        url_for("edit_employee", employee_id=employee_id)
                    )

                cursor.execute(
                    """
                    UPDATE employees
                    SET name=%s, email=%s, department=%s, salary=%s
                    WHERE id=%s
                    """,
                    (name, email, department or None, salary, employee_id)
                )

                connection.commit()
                flash("Employee updated successfully!", "success")
                return redirect(url_for("dashboard"))

            cursor.execute(
                "SELECT * FROM employees WHERE id=%s",
                (employee_id,)
            )
            employee = cursor.fetchone()

            if employee is None:
                flash("Employee not found.", "error")
                return redirect(url_for("dashboard"))

            return render_template(
                "edit_employee.html",
                employee=employee
            )
    finally:
        connection.close()


# 4. DELETE EMPLOYEE
@app.route("/employees/<int:employee_id>/delete", methods=["POST"])
def delete_employee(employee_id):
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM employees WHERE id=%s",
                (employee_id,)
            )

        connection.commit()
    finally:
        connection.close()

    flash("Employee deleted successfully!", "success")
    return redirect(url_for("dashboard"))


# Run Flask development server
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

