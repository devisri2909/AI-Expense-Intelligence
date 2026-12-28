import numpy as np
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler


def predict_expenses(expense_history):

    if expense_history is None or len(expense_history) < 6:
        return {
            "prediction": None,
            "message": "At least 6 months of expense data is required."
        }

    data = np.array(expense_history, dtype=float)

    if not np.isfinite(data).all() or np.any(data < 0):
        return {
            "prediction": None,
            "message": "Invalid expense data."
        }

    X = []
    y = []

    for i in range(len(data) - 3):
        X.append(data[i:i + 3])
        y.append(data[i + 3])

    X = np.array(X)
    y = np.array(y)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = MLPRegressor(
        hidden_layer_sizes=(32, 16),
        activation="relu",
        solver="adam",
        max_iter=1000,
        random_state=42,
        early_stopping=False
    )

    model.fit(X_scaled, y)

    latest_data = data[-3:].reshape(1, -1)
    latest_scaled = scaler.transform(latest_data)

    prediction = model.predict(latest_scaled)[0]

    return {
        "prediction": round(max(0, float(prediction)), 2),
        "message": "Neural network prediction generated successfully."
    }


def analyze_expense_pattern(expense_history):

    if expense_history is None or len(expense_history) < 3:
        return "Insufficient expense history."

    data = np.array(expense_history, dtype=float)

    if not np.isfinite(data).all() or np.any(data < 0):
        return "Invalid expense data."

    return {
        "average_expense": round(float(np.mean(data)), 2),
        "highest_expense": round(float(np.max(data)), 2),
        "lowest_expense": round(float(np.min(data)), 2)
    }