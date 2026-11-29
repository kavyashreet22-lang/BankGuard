
from db import get_server_connection

connection = get_server_connection()

try:
    with connection.cursor() as cursor:

        # Create BankGuard database
        cursor.execute("""
            CREATE DATABASE IF NOT EXISTS bankguard
        """)

        # Create transactions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS bankguard.transactions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                customer VARCHAR(100) NOT NULL,
                account VARCHAR(50) NOT NULL,
                amount DECIMAL(12,2) NOT NULL,
                transaction_type VARCHAR(50) NOT NULL,
                status VARCHAR(20) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create users table for login authentication
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS bankguard.users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(100) NOT NULL UNIQUE,
                password_hash VARCHAR(255) NOT NULL,
                role ENUM('customer', 'admin') NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

    connection.commit()

    print("BankGuard database created successfully!")
    print("Transactions table ready!")
    print("Users table ready!")

finally:
    connection.close()
