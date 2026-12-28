import pandas as pd
from database import get_connection


def get_monthly_summary(user_id, month, year):
    connection = get_connection()

    try:
        query = """
            SELECT
                transaction_type,
                COALESCE(SUM(amount), 0) AS total
            FROM transactions
            WHERE user_id = %s
            AND MONTH(transaction_date) = %s
            AND YEAR(transaction_date) = %s
            GROUP BY transaction_type
        """

        df = pd.read_sql(
            query,
            connection,
            params=(user_id, month, year)
        )

        income = 0
        expenses = 0

        for _, row in df.iterrows():
            if row["transaction_type"] == "Income":
                income = float(row["total"])
            elif row["transaction_type"] == "Expense":
                expenses = float(row["total"])

        return {
            "income": income,
            "expenses": expenses,
            "savings": income - expenses
        }

    finally:
        connection.close()


def get_category_expenses(user_id, month, year):
    connection = get_connection()

    try:
        query = """
            SELECT
                category,
                SUM(amount) AS total
            FROM transactions
            WHERE user_id = %s
            AND transaction_type = 'Expense'
            AND MONTH(transaction_date) = %s
            AND YEAR(transaction_date) = %s
            GROUP BY category
            ORDER BY total DESC
        """

        return pd.read_sql(
            query,
            connection,
            params=(user_id, month, year)
        )

    finally:
        connection.close()


def get_monthly_trend(user_id):
    connection = get_connection()

    try:
        query = """
            SELECT
                DATE_FORMAT(transaction_date, '%Y-%m') AS month,
                SUM(
                    CASE
                        WHEN transaction_type = 'Income'
                        THEN amount ELSE 0
                    END
                ) AS income,
                SUM(
                    CASE
                        WHEN transaction_type = 'Expense'
                        THEN amount ELSE 0
                    END
                ) AS expenses
            FROM transactions
            WHERE user_id = %s
            GROUP BY DATE_FORMAT(transaction_date, '%Y-%m')
            ORDER BY month
        """

        df = pd.read_sql(
            query,
            connection,
            params=(user_id,)
        )

        if not df.empty:
            df["savings"] = df["income"] - df["expenses"]

        return df

    finally:
        connection.close()


def get_recent_transactions(user_id, limit=5):
    connection = get_connection()

    try:
        query = """
            SELECT
                transaction_id,
                transaction_type,
                amount,
                category,
                description,
                transaction_date,
                payment_method
            FROM transactions
            WHERE user_id = %s
            ORDER BY transaction_date DESC, transaction_id DESC
            LIMIT %s
        """

        return pd.read_sql(
            query,
            connection,
            params=(user_id, limit)
        )

    finally:
        connection.close()


def get_total_summary(user_id):
    connection = get_connection()

    try:
        query = """
            SELECT
                COALESCE(
                    SUM(CASE WHEN transaction_type = 'Income'
                    THEN amount ELSE 0 END), 0
                ) AS total_income,
                COALESCE(
                    SUM(CASE WHEN transaction_type = 'Expense'
                    THEN amount ELSE 0 END), 0
                ) AS total_expenses
            FROM transactions
            WHERE user_id = %s
        """

        df = pd.read_sql(
            query,
            connection,
            params=(user_id,)
        )

        income = float(df.iloc[0]["total_income"])
        expenses = float(df.iloc[0]["total_expenses"])

        return {
            "income": income,
            "expenses": expenses,
            "balance": income - expenses
        }

    finally:
        connection.close()