from getpass import getpass
from werkzeug.security import generate_password_hash
from pymysql.err import IntegrityError
from db import get_db_connection

print("=== BankGuard Admin Account Creation ===")

username = input("Enter admin username: ").strip()

if len(username) < 3 or len(username) > 100:
    print("Username must be between 3 and 100 characters.")
    raise SystemExit

password = getpass("Enter admin password: ")
confirm_password = getpass("Confirm admin password: ")

if len(password) < 8:
    print("Password must contain at least 8 characters.")
    raise SystemExit

if password != confirm_password:
    print("Passwords do not match.")
    raise SystemExit

password_hash = generate_password_hash(password)

connection = get_db_connection()

try:
    with connection.cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO users (username, password_hash, role)
            VALUES (%s, %s, 'admin')
            """,
            (username, password_hash)
        )

    connection.commit()
    print("Admin account created successfully!")

except IntegrityError:
    print("This username already exists.")

finally:
    connection.close()
