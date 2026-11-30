import os
from functools import wraps

from flask import (
    Flask, render_template, redirect, url_for,
    request, session, flash
)
from werkzeug.security import generate_password_hash, check_password_hash
from pymysql.err import IntegrityError

from db import get_db_connection

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]


# Redirect users according to their role
def dashboard_for_role():
    if session.get("role") == "admin":
        return redirect(url_for("admin"))
    return redirect(url_for("customer"))


# Protect pages based on login and role
def role_required(required_role):
    def decorator(view_function):

        @wraps(view_function)
        def wrapped_view(*args, **kwargs):

            if "user_id" not in session:
                flash("Please log in first.")
                return redirect(url_for("login"))

            if session.get("role") != required_role:
               session.clear()
               flash("Please log in with an authorized account.")
               return redirect(url_for("login"))

            return view_function(*args, **kwargs)

        return wrapped_view
    return decorator


# Home page
@app.route("/")
def home():
    if "user_id" not in session:
        return redirect(url_for("login"))

    return dashboard_for_role()


# Login page
@app.route("/login", methods=["GET", "POST"])
def login():

    if "user_id" in session:
        return dashboard_for_role()

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        connection = get_db_connection()

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, username, password_hash, role "
                    "FROM users WHERE username = %s",
                    (username,)
                )
                user = cursor.fetchone()
        finally:
            connection.close()

        if user and check_password_hash(user["password_hash"], password):

            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]

            flash("Login successful!")
            return dashboard_for_role()

        flash("Invalid username or password.")

    return render_template("login.html")


# Customer registration
@app.route("/register", methods=["GET", "POST"])
def register():

    if "user_id" in session:
        return dashboard_for_role()

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if len(username) < 3 or len(username) > 100:
            flash("Username must be between 3 and 100 characters.")
            return render_template("register.html")

        if len(password) < 8:
            flash("Password must contain at least 8 characters.")
            return render_template("register.html")

        password_hash = generate_password_hash(password)

        connection = get_db_connection()

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO users (username, password_hash, role)
                    VALUES (%s, %s, 'customer')
                    """,
                    (username, password_hash)
                )

            connection.commit()
            flash("Registration successful! Please log in.")
            return redirect(url_for("login"))

        except IntegrityError:
            flash("That username already exists.")

        finally:
            connection.close()

    return render_template("register.html")


# Logout
@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for("login"))


# Customer dashboard
@app.route("/customer")
@role_required("customer")
def customer():

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    COUNT(*) AS total,
                    SUM(status = 'Normal') AS normal_count,
                    SUM(status = 'Flagged') AS flagged_count
                FROM transactions
            """)

            stats = cursor.fetchone()

    finally:
        connection.close()

    return render_template(
        "customer.html",
        total_transactions=stats["total"] or 0,
        normal_transactions=stats["normal_count"] or 0,
        flagged_transactions=stats["flagged_count"] or 0
    )


# Admin dashboard with transaction search
@app.route("/admin")
@role_required("admin")
def admin():

    search_term = request.args.get("search", "").strip()

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:

            if search_term:
                cursor.execute("""
                    SELECT id, customer, account, amount,
                           transaction_type, status, created_at
                    FROM transactions
                    WHERE customer LIKE %s
                       OR account LIKE %s
                    ORDER BY id DESC
                """, (
                    f"%{search_term}%",
                    f"%{search_term}%"
                ))

            else:
                cursor.execute("""
                    SELECT id, customer, account, amount,
                           transaction_type, status, created_at
                    FROM transactions
                    ORDER BY id DESC
                """)

            transactions = cursor.fetchall()

            cursor.execute("""
                SELECT
                    COUNT(*) AS total,
                    SUM(status = 'Normal') AS normal_count,
                    SUM(status = 'Flagged') AS flagged_count
                FROM transactions
            """)

            stats = cursor.fetchone()

    finally:
        connection.close()

    total_transactions = stats["total"] or 0
    normal_transactions = stats["normal_count"] or 0
    flagged_transactions = stats["flagged_count"] or 0

    return render_template(
        "admin.html",
        transactions=transactions,
        total_transactions=total_transactions,
        normal_transactions=normal_transactions,
        flagged_transactions=flagged_transactions,
        pending_reviews=flagged_transactions,
        search_term=search_term
    )


# Check and save customer transaction
@app.route("/check", methods=["POST"])
@role_required("customer")
def check_transaction():

    customer_name = request.form["customer"]
    account = request.form["account"]
    amount = float(request.form["amount"])
    transaction_type = request.form["type"]

    if amount > 10000:
        status = "Flagged"
        message = "Suspicious transaction detected!"
    else:
        status = "Normal"
        message = "Transaction looks normal."

    transaction = {
        "customer": customer_name,
        "account": account,
        "amount": amount,
        "type": transaction_type,
        "status": status
    }

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO transactions
                (customer, account, amount, transaction_type, status)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                customer_name,
                account,
                amount,
                transaction_type,
                status
            ))

        connection.commit()

    finally:
        connection.close()

    return render_template(
        "result.html",
        transaction=transaction,
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)
