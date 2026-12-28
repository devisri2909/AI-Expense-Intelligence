import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
import calendar

from modules.authentication import register_user, login_user
from modules.expense_management import add_transaction, get_transactions, delete_transaction
from modules.budget_management import add_budget, get_budgets, delete_budget
from modules.analytics import get_monthly_summary, get_category_expenses, get_monthly_trend
from modules.expense_classification import predict_category
from modules.expense_prediction import predict_next_month
from modules.anomaly_detection import get_unusual_transactions
from modules.ai_insights import generate_financial_insights, ask_financial_assistant


st.set_page_config(
    page_title="Expense Intelligence",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --ink: #17233f;
    --muted: #65728b;
    --blue: #3867e8;
    --purple: #7656e8;
    --green: #159b72;
    --red: #dc5265;
    --line: #e6eaf3;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
    font-size: 16px !important;
}

.stApp {
    background: linear-gradient(135deg, #f5f7ff, #f8f9fd, #f1f4ff);
    color: var(--ink);
}

[data-testid="stAppViewContainer"] .main .block-container {
    max-width: 1500px;
    padding: 2.2rem 3rem 3rem;
}

h1 {
    color: var(--ink) !important;
    font-size: 2.25rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.8px;
}

h2 {
    color: var(--ink) !important;
    font-size: 1.65rem !important;
    font-weight: 750 !important;
}

h3 {
    color: #263653 !important;
    font-size: 1.25rem !important;
    font-weight: 700 !important;
}

p, label, .stMarkdown, [data-testid="stWidgetLabel"] {
    font-size: 16px !important;
    line-height: 1.55 !important;
}

.stCaption {
    color: var(--muted) !important;
    font-size: 14px !important;
}

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid var(--line);
}

[data-testid="stSidebar"] > div:first-child {
    padding: 1.5rem 1rem;
}

[data-testid="stSidebar"] h1 {
    color: var(--purple) !important;
    font-size: 1.65rem !important;
}

[data-testid="stSidebar"] label {
    font-size: 15px !important;
    font-weight: 600 !important;
    padding: 5px 0;
}

.metric-card {
    background: linear-gradient(145deg, #ffffff, #f9faff);
    padding: 25px 24px;
    min-height: 150px;
    border-radius: 20px;
    border: 1px solid #e5e9f4;
    box-shadow: 0 10px 28px rgba(36,55,105,.07);
}

.metric-title {
    color: #66738c;
    font-size: 15px;
    font-weight: 650;
    margin-top: 8px;
}

.metric-value {
    color: var(--ink);
    font-size: 30px;
    font-weight: 800;
    margin-top: 9px;
}

.metric-icon {
    font-size: 28px;
}

div[data-testid="stForm"] {
    background: #ffffff;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid var(--line);
    box-shadow: 0 8px 24px rgba(36,55,105,.045);
    margin: 12px 0 24px;
}

div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input,
div[data-testid="stDateInput"] input {
    min-height: 46px;
    border-radius: 10px;
    font-size: 16px !important;
}

.stButton button,
.stFormSubmitButton button,
.stDownloadButton button {
    min-height: 44px;
    border-radius: 11px;
    font-size: 15px !important;
    font-weight: 700 !important;
}

.stButton button[kind="primary"],
.stFormSubmitButton button[kind="primary"] {
    background: linear-gradient(110deg, #3867e8, #7656e8);
    color: white;
    border: 0;
}

[data-testid="stTabs"] button {
    font-size: 16px !important;
    font-weight: 650 !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--line);
    border-radius: 14px;
    overflow: hidden;
}

[data-testid="stAlert"] {
    border-radius: 12px;
    font-size: 15px;
}

@media (max-width: 900px) {
    [data-testid="stAppViewContainer"] .main .block-container {
        padding: 1.2rem 1rem 2rem;
    }

    h1 {
        font-size: 1.8rem !important;
    }

    .metric-value {
        font-size: 24px;
    }
}
</style>
""", unsafe_allow_html=True)


def money(value):
    return f"₹{value:,.2f}"


def show_metric(title, value, icon):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">{icon}</div>
        <div class="metric-title">{title}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


def login_page():
    st.markdown("<br><br>", unsafe_allow_html=True)

    left, center, right = st.columns([1, 1.5, 1])

    with center:
        st.markdown(
            "<h1 style='text-align:center;color:#5145cd;'>💎 Expense Intelligence</h1>",
            unsafe_allow_html=True
        )

        st.markdown(
            "<p style='text-align:center;color:#858ba1;'>Your personal AI-powered financial companion</p>",
            unsafe_allow_html=True
        )

        tab1, tab2 = st.tabs(["Login", "Create Account"])

        with tab1:
            with st.form("login_form"):
                email = st.text_input("Email Address")
                password = st.text_input("Password", type="password")

                submit = st.form_submit_button(
                    "Login",
                    use_container_width=True
                )

                if submit:
                    if not email or not password:
                        st.error("Enter email and password.")
                    else:
                        user = login_user(email, password)

                        if user:
                            st.session_state.user = user
                            st.rerun()
                        else:
                            st.error("Invalid email or password.")

        with tab2:
            with st.form("register_form"):
                name = st.text_input("Full Name")
                email = st.text_input("Email Address", key="register_email")
                password = st.text_input(
                    "Password",
                    type="password",
                    key="register_password"
                )
                confirm = st.text_input(
                    "Confirm Password",
                    type="password"
                )

                submit = st.form_submit_button(
                    "Create Account",
                    use_container_width=True
                )

                if submit:
                    if not name or not email or not password:
                        st.error("Please fill all fields.")
                    elif len(password) < 8:
                        st.error("Password must contain at least 8 characters.")
                    elif password != confirm:
                        st.error("Passwords do not match.")
                    else:
                        success, message = register_user(
                            name,
                            email,
                            password
                        )

                        if success:
                            st.success(message)
                        else:
                            st.error(message)


def dashboard_page(user_id):
    today = date.today()

    summary = get_monthly_summary(user_id, today.month, today.year)
    transactions = get_transactions(user_id)
    trend = get_monthly_trend(user_id)
    category_data = get_category_expenses(user_id, today.month, today.year)

    income = float(summary["income"])
    expenses = float(summary["expenses"])
    savings = float(summary["savings"])
    savings_rate = (savings / income * 100) if income > 0 else 0

    st.markdown("""
    <style>
    .dashboard-hero {
        background: linear-gradient(115deg, #263b80, #5545b8, #8161d9);
        padding: 34px;
        border-radius: 22px;
        color: white;
        margin-bottom: 28px;
        box-shadow: 0 12px 30px rgba(73, 68, 170, 0.18);
    }
    .dashboard-hero h2 {
        color: white !important;
        font-size: 29px !important;
        font-weight: 800 !important;
        margin-bottom: 8px;
    }
    .dashboard-hero p {
        color: #e6e4ff !important;
        font-size: 16px !important;
        margin-bottom: 0;
    }
    .dashboard-card {
        background: white;
        border: 1px solid #e8eaf3;
        border-radius: 19px;
        padding: 23px;
        min-height: 145px;
        box-shadow: 0 6px 22px rgba(40, 50, 90, 0.055);
    }
    .dashboard-card .icon {
        font-size: 27px;
        margin-bottom: 12px;
    }
    .dashboard-card .label {
        color: #758098;
        font-size: 14px;
        font-weight: 650;
    }
    .dashboard-card .value {
        color: #202b49;
        font-size: 27px;
        font-weight: 800;
        margin-top: 7px;
        letter-spacing: -0.7px;
        overflow-wrap: anywhere;
    }
    .dashboard-section {
        font-size: 21px;
        font-weight: 800;
        color: #202b49;
        margin: 12px 0 5px 0;
    }
    .dashboard-subtitle {
        color: #8290a8;
        font-size: 14px;
        margin-bottom: 18px;
    }
    .savings-box {
        background: linear-gradient(120deg, #eafaf3, #f1fbf7);
        border: 1px solid #d6f1e3;
        border-radius: 17px;
        padding: 22px;
        margin-top: 20px;
    }
    .savings-box .heading {
        color: #16865e;
        font-weight: 750;
        font-size: 15px;
    }
    .savings-box .amount {
        color: #08764d;
        font-size: 27px;
        font-weight: 850;
        margin-top: 7px;
    }
    .savings-box .description {
        color: #5c9279;
        font-size: 14px;
        margin-top: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="dashboard-hero">
        <h2>Welcome Back! 👋</h2>
        <p>Your financial overview for {calendar.month_name[today.month]} {today.year}.
        Track smarter, spend better and save more.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Financial Overview")
    st.caption("A quick look at your money this month.")

    col1, col2, col3, col4 = st.columns(4)

    cards = [
        (col1, "💰", "Monthly Income", money(income)),
        (col2, "💳", "Monthly Expenses", money(expenses)),
        (col3, "📈", "Monthly Savings", money(savings)),
        (col4, "🧾", "Total Transactions", str(len(transactions)))
    ]

    for column, icon, label, value in cards:
        with column:
            st.markdown(f"""
            <div class="dashboard-card">
                <div class="icon">{icon}</div>
                <div class="label">{label}</div>
                <div class="value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="savings-box">
        <div class="heading">✨ Your Savings Performance</div>
        <div class="amount">{savings_rate:.1f}%</div>
        <div class="description">Savings rate based on your monthly income.</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    left, right = st.columns([1.5, 1])

    with left:
        with st.container(border=True):
            st.markdown(
                '<div class="dashboard-section">Income vs Expenses</div>',
                unsafe_allow_html=True
            )
            st.markdown(
                '<div class="dashboard-subtitle">Your monthly financial trend</div>',
                unsafe_allow_html=True
            )

            if not trend.empty:
                fig = px.line(
                    trend,
                    x="month",
                    y=["income", "expenses"],
                    markers=True,
                    color_discrete_map={
                        "income": "#16A779",
                        "expenses": "#EF6477"
                    },
                    labels={
                        "month": "Month",
                        "value": "Amount (₹)",
                        "variable": "Transaction"
                    }
                )

                fig.update_layout(
                    height=350,
                    plot_bgcolor="white",
                    paper_bgcolor="white",
                    font=dict(family="Inter", size=13, color="#52617d"),
                    margin=dict(l=10, r=10, t=20, b=10),
                    legend_title_text="",
                    hovermode="x unified"
                )

                fig.update_xaxes(showgrid=False, title="")
                fig.update_yaxes(gridcolor="#edf0f6", title="")

                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Add transactions to view your monthly trend.")

    with right:
        with st.container(border=True):
            st.markdown(
                '<div class="dashboard-section">Spending Breakdown</div>',
                unsafe_allow_html=True
            )
            st.markdown(
                '<div class="dashboard-subtitle">Where your money goes</div>',
                unsafe_allow_html=True
            )

            if not category_data.empty:
                fig = px.pie(
                    category_data,
                    names="category",
                    values="total",
                    hole=0.68,
                    color_discrete_sequence=px.colors.qualitative.Bold
                )

                fig.update_traces(
                    textposition="outside",
                    textinfo="percent"
                )

                fig.update_layout(
                    height=350,
                    paper_bgcolor="white",
                    font=dict(family="Inter", size=13, color="#52617d"),
                    margin=dict(l=5, r=5, t=15, b=5),
                    showlegend=True,
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=-0.18,
                        xanchor="center",
                        x=0.5
                    )
                )

                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No expenses recorded this month.")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("## Recent Transactions")
    st.caption("Your latest financial activities.")

    if not transactions.empty:
        recent = transactions.head(6).copy()

        st.dataframe(
            recent,
            use_container_width=True,
            hide_index=True,
            column_config={
                "transaction_id": "ID",
                "transaction_type": "Type",
                "amount": st.column_config.NumberColumn(
                    "Amount",
                    format="₹%.2f"
                ),
                "category": "Category",
                "description": "Description",
                "transaction_date": st.column_config.DateColumn(
                    "Date",
                    format="DD MMM YYYY"
                ),
                "payment_method": "Payment Method"
            }
        )
    else:
        st.info("No transactions yet. Add your first transaction to see your financial activity.")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("## 💡 Financial Health")

    health_col1, health_col2 = st.columns(2)

    with health_col1:
        if savings > 0:
            st.success(f"Great! You saved {money(savings)} this month.")
        elif savings == 0:
            st.info("Your income and expenses are currently equal.")
        else:
            st.warning(f"Your expenses exceed your income by {money(abs(savings))}.")

    with health_col2:
        if savings_rate >= 20:
            st.success("Good savings rate! Keep maintaining this habit.")
        elif savings_rate > 0:
            st.info("Try increasing your monthly savings gradually.")
        else:
            st.warning("Review your spending and create a monthly budget.")


def transaction_page(user_id):
    st.title("Income & Expenses")

    tab1, tab2 = st.tabs(["Add Transaction", "Transaction History"])

    with tab1:
        with st.form("transaction_form"):
            transaction_type = st.selectbox(
                "Transaction Type",
                ["Expense", "Income"]
            )

            amount = st.number_input(
                "Amount (₹)",
                min_value=1.0,
                step=100.0
            )

            description = st.text_input("Description")

            categories = [
                "Food",
                "Transport",
                "Shopping",
                "Entertainment",
                "Healthcare",
                "Education",
                "Bills",
                "Housing",
                "Salary",
                "Business",
                "Other"
            ]

            if transaction_type == "Expense":
                category_option = st.selectbox(
                    "Category",
                    ["Automatic Prediction"] + categories
                )
            else:
                category_option = st.selectbox(
                    "Category",
                    ["Salary", "Business", "Investment", "Other"]
                )

            transaction_date = st.date_input(
                "Transaction Date",
                value=date.today()
            )

            payment_method = st.selectbox(
                "Payment Method",
                ["UPI", "Cash", "Debit Card", "Credit Card", "Net Banking"]
            )

            submit = st.form_submit_button(
                "Save Transaction",
                use_container_width=True
            )

            if submit:
                if not description.strip():
                    st.error("Please enter a description.")
                else:
                    if (
                        transaction_type == "Expense"
                        and category_option == "Automatic Prediction"
                    ):
                        category = predict_category(description)
                    else:
                        category = category_option

                    success, message = add_transaction(
                        user_id,
                        transaction_type,
                        amount,
                        category,
                        description,
                        transaction_date,
                        payment_method
                    )

                    if success:
                        st.success(f"{message} Category: {category}")
                        st.rerun()
                    else:
                        st.error(message)

    with tab2:
        transactions = get_transactions(user_id)

        if not transactions.empty:
            st.dataframe(
                transactions,
                use_container_width=True,
                hide_index=True
            )

            selected_id = st.selectbox(
                "Select transaction to delete",
                transactions["transaction_id"].tolist()
            )

            if st.button("Delete Transaction"):
                if delete_transaction(selected_id, user_id):
                    st.success("Transaction deleted.")
                    st.rerun()
                else:
                    st.error("Transaction not found.")
        else:
            st.info("No transactions available.")


def budget_page(user_id):
    st.title("Budget Management")
    st.caption("Plan your monthly spending and stay in control of your money.")

    today = date.today()

    with st.form("budget_form"):
        category = st.selectbox(
            "Expense Category",
            [
                "Food",
                "Transport",
                "Shopping",
                "Entertainment",
                "Healthcare",
                "Education",
                "Bills",
                "Housing",
                "Other"
            ]
        )

        limit = st.number_input(
            "Monthly Budget (₹)",
            min_value=1.0,
            step=500.0
        )

        month = st.selectbox(
            "Month",
            list(range(1, 13)),
            index=today.month - 1,
            format_func=lambda x: calendar.month_name[x]
        )

        year = st.number_input(
            "Year",
            min_value=2020,
            max_value=2100,
            value=today.year
        )

        submit = st.form_submit_button(
            "Save Budget",
            use_container_width=True
        )

        if submit:
            success, message = add_budget(
                user_id,
                category,
                limit,
                month,
                year
            )

            if success:
                st.success(message)
                st.rerun()
            else:
                st.error(message)

    st.divider()
    st.subheader("Your Monthly Budgets")

    budgets = get_budgets(user_id, today.month, today.year)

    if budgets.empty:
        st.info("No budgets created for this month.")
        return

    for _, row in budgets.iterrows():
        spent = float(row["amount_spent"])
        budget = float(row["monthly_limit"])
        remaining = budget - spent
        exceeded = spent > budget

        percentage = spent / budget * 100 if budget > 0 else 0
        progress = min(max(percentage / 100, 0), 1)

        with st.container(border=True):
            header_col, status_col = st.columns([3, 1])

            with header_col:
                st.subheader(str(row["category"]))

            with status_col:
                if exceeded:
                    st.error("Over Budget")
                else:
                    st.success("Within Budget")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Spent", money(spent))

            with col2:
                st.metric("Monthly Limit", money(budget))

            with col3:
                st.metric(
                    "Over by" if exceeded else "Remaining",
                    money(abs(remaining))
                )

            st.progress(progress)
            st.caption(f"{percentage:.1f}% of budget used")

            if exceeded:
                st.warning(
                    f"{row['category']} budget exceeded by {money(spent - budget)}."
                )

            if st.button(
                f"Delete {row['category']} Budget",
                key=f"delete_budget_{row['budget_id']}",
                use_container_width=True
            ):
                success = delete_budget(row["budget_id"], user_id)

                if success is not False:
                    st.success("Budget deleted successfully.")
                    st.rerun()
                else:
                    st.error("Unable to delete budget.")


def analytics_page(user_id):
    st.title("Financial Analytics")
    st.caption("Understand your financial performance with interactive analytics.")

    today = date.today()

    month = st.selectbox(
        "Select Month",
        list(range(1, 13)),
        index=today.month - 1,
        format_func=lambda x: calendar.month_name[x]
    )

    year = st.number_input(
        "Select Year",
        min_value=2020,
        max_value=2100,
        value=today.year
    )

    summary = get_monthly_summary(user_id, month, year)

    col1, col2, col3 = st.columns(3)

    with col1:
        show_metric("Income", money(summary["income"]), "💰")

    with col2:
        show_metric("Expenses", money(summary["expenses"]), "💳")

    with col3:
        show_metric("Savings", money(summary["savings"]), "📊")

    category_data = get_category_expenses(user_id, month, year)

    st.subheader("Category Analysis")

    if not category_data.empty:
        fig = px.bar(
            category_data,
            x="category",
            y="total",
            color="category",
            text_auto=".2s",
            labels={
                "total": "Amount (₹)",
                "category": "Category"
            }
        )

        fig.update_layout(
            height=420,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(family="Inter", size=14),
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No expense data for selected month.")

    transactions = get_transactions(user_id)

    st.subheader("Download Report")

    if not transactions.empty:
        csv = transactions.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Transactions CSV",
            data=csv,
            file_name="expense_report.csv",
            mime="text/csv"
        )


def prediction_page(user_id):
    st.title("AI Expense Prediction")
    st.caption("Forecast upcoming expenses and identify unusual spending.")

    transactions = get_transactions(user_id)

    if transactions.empty:
        st.info("Add expenses to generate predictions.")
        return

    result = predict_next_month(transactions)

    if result["prediction"] is not None:
        show_metric(
            "Predicted Next Month Expense",
            money(result["prediction"]),
            "🔮"
        )

        st.success(result["message"])
    else:
        st.warning(result["message"])

    st.divider()
    st.subheader("Unusual Expense Detection")

    anomalies = get_unusual_transactions(transactions)

    if anomalies.empty:
        st.success("No unusual expenses detected.")
    else:
        st.warning("Unusual expenses found.")

        st.dataframe(
            anomalies,
            use_container_width=True,
            hide_index=True
        )


def ai_page(user_id):
    st.title("AI Financial Assistant")
    st.caption("Get AI-powered insights into your personal finances.")

    today = date.today()

    summary = get_monthly_summary(
        user_id,
        today.month,
        today.year
    )

    transactions = get_transactions(user_id)

    st.subheader("Financial Insights")

    if st.button("Generate AI Financial Insights"):
        with st.spinner("AI is analyzing your finances..."):
            insights = generate_financial_insights(
                summary["income"],
                summary["expenses"],
                summary["savings"],
                transactions.head(10).to_string(index=False)
            )

            st.markdown(insights)

    st.divider()
    st.subheader("Ask Your AI Assistant")

    question = st.text_input("Ask a financial question")

    if st.button("Ask AI"):
        if question.strip():
            context = (
                f"Monthly Income: {summary['income']}, "
                f"Monthly Expenses: {summary['expenses']}, "
                f"Monthly Savings: {summary['savings']}"
            )

            with st.spinner("Generating answer..."):
                answer = ask_financial_assistant(question, context)

            st.markdown(answer)
        else:
            st.warning("Please enter a question.")


def main():
    if "user" not in st.session_state:
        login_page()
        return

    user = st.session_state.user

    with st.sidebar:
        st.markdown("# 💎 Expense AI")
        st.caption("Personal Finance Intelligence")

        st.divider()

        st.write(f"Welcome, **{user['full_name']}**")

        page = st.radio(
            "Navigation",
            [
                "Dashboard",
                "Income & Expenses",
                "Budget Management",
                "Analytics",
                "AI Predictions",
                "AI Assistant"
            ]
        )

        st.divider()

        if st.button("Logout", use_container_width=True):
            del st.session_state.user
            st.rerun()

    user_id = user["user_id"]

    if page == "Dashboard":
        dashboard_page(user_id)

    elif page == "Income & Expenses":
        transaction_page(user_id)

    elif page == "Budget Management":
        budget_page(user_id)

    elif page == "Analytics":
        analytics_page(user_id)

    elif page == "AI Predictions":
        prediction_page(user_id)

    elif page == "AI Assistant":
        ai_page(user_id)


if __name__ == "__main__":
    main()