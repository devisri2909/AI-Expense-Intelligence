import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


def get_connection():
    try:
        return mysql.connector.connect(**DB_CONFIG)

    except Error as error:
        raise RuntimeError(f"MySQL connection failed: {error}") from error


def test_connection():
    connection = get_connection()

    try:
        cursor = connection.cursor()
        cursor.execute("SHOW TABLES")

        tables = [row[0] for row in cursor.fetchall()]

        cursor.close()

        return tables

    finally:
        connection.close()


if __name__ == "__main__":
    print("Connected Tables:", test_connection())