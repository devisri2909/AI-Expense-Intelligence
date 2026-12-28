import pandas as pd
from database import get_connection


def add_budget(user_id, category, monthly_limit, budget_month, budget_year):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT budget_id
            FROM budgets
            WHERE user_id = %s
            AND category = %s
            AND budget_month = %s
            AND budget_year = %s
            """,
            (user_id, category, budget_month, budget_year)
        )

        existing = cursor.fetchone()

        if existing:
            cursor.execute(
                """
                UPDATE budgets
                SET monthly_limit = %s
                WHERE budget_id = %s
                AND user_id = %s
                """,
                (monthly_limit, existing[0], user_id)
            )
        else:
            cursor.execute(
                """
                INSERT INTO budgets
                (
                    user_id,
                    category,
                    monthly_limit,
                    budget_month,
                    budget_year
                )
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    user_id,
                    category,
                    monthly_limit,
                    budget_month,
                    budget_year
                )
            )

        connection.commit()

        return True, "Budget saved successfully."

    except Exception as error:
        connection.rollback()
        return False, str(error)

    finally:
        cursor.close()
        connection.close()


def get_budgets(user_id, budget_month, budget_year):
    connection = get_connection()

    try:
        query = """
            SELECT
                b.budget_id,
                b.category,
                b.monthly_limit,
                COALESCE(t.amount_spent, 0) AS amount_spent
            FROM budgets b
            LEFT JOIN (
                SELECT
                    user_id,
                    category,
                    SUM(amount) AS amount_spent
                FROM transactions
                WHERE transaction_type = 'Expense'
                AND MONTH(transaction_date) = %s
                AND YEAR(transaction_date) = %s
                GROUP BY user_id, category
            ) t
                ON b.user_id = t.user_id
                AND b.category = t.category
            WHERE b.user_id = %s
            AND b.budget_month = %s
            AND b.budget_year = %s
            ORDER BY b.category
        """

        return pd.read_sql(
            query,
            connection,
            params=(
                budget_month,
                budget_year,
                user_id,
                budget_month,
                budget_year
            )
        )

    finally:
        connection.close()


def delete_budget(budget_id, user_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            DELETE FROM budgets
            WHERE budget_id = %s
            AND user_id = %s
            """,
            (budget_id, user_id)
        )

        deleted = cursor.rowcount > 0

        connection.commit()

        return deleted

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()