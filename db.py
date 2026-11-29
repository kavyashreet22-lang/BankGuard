
import os
import pymysql


def get_server_connection():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        port=3306,
        connect_timeout=10
    )


def get_db_connection():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database="bankguard",
        port=3306,
        connect_timeout=10,
        cursorclass=pymysql.cursors.DictCursor
    )
