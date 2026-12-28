import pandas as pd
from database import get_connection


def add_transaction(user_id, transaction_type, amount, category,
                   description, transaction_date, payment_method):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            INSERT INTO transactions
            (user_id, transaction_type, amount, category,
             description, transaction_date, payment_method)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            user_id,
            transaction_type,
            amount,
            category,
            description,
            transaction_date,
            payment_method
        )

        cursor.execute(query, values)
        connection.commit()

        return True, "Transaction added successfully."

    except Exception as error:
        connection.rollback()
        return False, str(error)

    finally:
        cursor.close()
        connection.close()


def get_transactions(user_id):
    connection = get_connection()

    try:
        query = """
            SELECT transaction_id, transaction_type, amount,
                   category, description, transaction_date,
                   payment_method
            FROM transactions
            WHERE user_id = %s
            ORDER BY transaction_date DESC, transaction_id DESC
        """

        return pd.read_sql(query, connection, params=(user_id,))

    finally:
        connection.close()


def delete_transaction(transaction_id, user_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            DELETE FROM transactions
            WHERE transaction_id = %s AND user_id = %s
            """,
            (transaction_id, user_id)
        )

        connection.commit()

        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def get_total_income(user_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT COALESCE(SUM(amount), 0)
            FROM transactions
            WHERE user_id = %s AND transaction_type = 'Income'
            """,
            (user_id,)
        )

        return float(cursor.fetchone()[0])

    finally:
        cursor.close()
        connection.close()


def get_total_expenses(user_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT COALESCE(SUM(amount), 0)
            FROM transactions
            WHERE user_id = %s AND transaction_type = 'Expense'
            """,
            (user_id,)
        )

        return float(cursor.fetchone()[0])

    finally:
        cursor.close()
        connection.close()