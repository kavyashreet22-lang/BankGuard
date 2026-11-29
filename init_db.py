from db import get_server_connection

connection = get_server_connection()

try:
    with connection.cursor() as cursor:
        cursor.execute("CREATE DATABASE IF NOT EXISTS bankguard")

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

    connection.commit()
    print("BankGuard database and table created successfully!")

finally:
    connection.close()