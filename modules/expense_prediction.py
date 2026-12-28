import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression


def prepare_monthly_data(transactions):
    if transactions.empty:
        return pd.DataFrame()

    df = transactions.copy()

    df["transaction_date"] = pd.to_datetime(df["transaction_date"])

    expenses = df[df["transaction_type"] == "Expense"].copy()

    if expenses.empty:
        return pd.DataFrame()

    expenses["month"] = expenses["transaction_date"].dt.to_period("M")

    monthly = expenses.groupby("month")["amount"].sum().reset_index()

    monthly["month_number"] = np.arange(len(monthly))

    return monthly


def predict_next_month(transactions):
    monthly = prepare_monthly_data(transactions)

    if len(monthly) < 3:
        return {
            "prediction": None,
            "message": "At least 3 months of expense history is required."
        }

    X = monthly[["month_number"]]
    y = monthly["amount"].astype(float)

    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42
    )

    model.fit(X, y)

    next_month = [[len(monthly)]]

    prediction = float(model.predict(next_month)[0])

    return {
        "prediction": round(max(0, prediction), 2),
        "message": "Next month expense prediction generated successfully."
    }


def get_expense_trend(transactions):
    monthly = prepare_monthly_data(transactions)

    if monthly.empty:
        return monthly

    monthly["predicted"] = monthly["amount"]

    return monthly


def calculate_spending_growth(transactions):
    monthly = prepare_monthly_data(transactions)

    if len(monthly) < 2:
        return 0.0

    previous = float(monthly.iloc[-2]["amount"])
    current = float(monthly.iloc[-1]["amount"])

    if previous == 0:
        return 0.0

    growth = ((current - previous) / previous) * 100

    return round(growth, 2)