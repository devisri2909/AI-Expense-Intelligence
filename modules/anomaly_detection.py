import pandas as pd
from sklearn.ensemble import IsolationForest


def detect_anomalies(transactions):

    if transactions is None or transactions.empty:
        return pd.DataFrame()

    expenses = transactions[
        transactions["transaction_type"] == "Expense"
    ].copy()

    if expenses.empty:
        return pd.DataFrame()

    expenses["amount"] = pd.to_numeric(
        expenses["amount"],
        errors="coerce"
    )

    expenses = expenses.dropna(subset=["amount"])

    if len(expenses) < 5:
        expenses["is_anomaly"] = False
        expenses["anomaly_status"] = "Insufficient Data"
        return expenses

    model = IsolationForest(
        n_estimators=100,
        contamination=0.10,
        random_state=42
    )

    predictions = model.fit_predict(
        expenses[["amount"]]
    )

    expenses["is_anomaly"] = predictions == -1

    expenses["anomaly_status"] = expenses[
        "is_anomaly"
    ].map({
        True: "Unusual Expense",
        False: "Normal Expense"
    })

    return expenses


def get_unusual_transactions(transactions):

    results = detect_anomalies(transactions)

    if results.empty:
        return results

    return results[
        results["is_anomaly"]
    ]


def get_anomaly_count(transactions):

    results = detect_anomalies(transactions)

    if results.empty:
        return 0

    return int(results["is_anomaly"].sum())