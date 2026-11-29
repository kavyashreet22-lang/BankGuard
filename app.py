
from flask import Flask, render_template, redirect, url_for, request
from db import get_db_connection

app = Flask(__name__)


@app.route("/")
def home():
    return redirect(url_for("customer"))


@app.route("/customer")
def customer():
    return render_template("customer.html")


@app.route("/admin")
def admin():

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:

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
        pending_reviews=flagged_transactions
    )


@app.route("/check", methods=["POST"])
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
