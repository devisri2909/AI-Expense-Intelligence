# AI Expense Intelligence & Prediction System

## Project Overview

The AI Expense Intelligence & Prediction System is a smart personal finance management application built using Python, Streamlit, and MySQL.

It helps users manage income and expenses, monitor budgets, analyze financial patterns, detect unusual transactions, and predict future expenses. It also integrates Google's Gemini AI to provide personalized financial insights and recommendations.

## Key Features

- User Registration and Login
- Income and Expense Management
- Monthly Budget Management
- Interactive Financial Dashboard
- Expense Analytics and Visualization
- Monthly Expense Prediction
- Unusual Expense Detection using Machine Learning
- Expense Classification
- Deep Learning-Based Expense Analysis
- Gemini AI Financial Insights
- AI Financial Assistant

## Technologies Used

| Technology       | Purpose                         |
| ---------------- | ------------------------------- |
| Python           | Backend programming             |
| Streamlit        | Web application interface       |
| MySQL            | Database management             |
| Pandas           | Data processing                 |
| NumPy            | Numerical operations            |
| Plotly           | Interactive visualizations      |
| Scikit-learn     | Machine learning                |
| Google Gemini AI | AI-powered financial assistance |

## Project Structure

```text
AI_Expense_Intelligence/
│
├── app.py
├── config.py
├── database.py
├── requirements.txt
│
├── assets/
├── data/
├── models/
│
├── database/
│   └── schema.sql
│
└── modules/
    ├── __init__.py
    ├── authentication.py
    ├── expense_management.py
    ├── budget_management.py
    ├── analytics.py
    ├── anomaly_detection.py
    ├── expense_classification.py
    ├── expense_prediction.py
    ├── deep_learning.py
    └── ai_insights.py
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd AI_Expense_Intelligence
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Database Configuration

1. Install MySQL.
2. Open MySQL Workbench.
3. Execute the SQL script available at `database/schema.sql`.
4. Create the database named `expense_intelligence`.
5. Configure your local MySQL credentials in `config.py`.

Do not upload real database credentials to GitHub.

## Gemini AI Configuration

Set your Gemini API key in PowerShell:

```powershell
$env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

Use your own API key. Never publish it in the repository.

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your default web browser.

## Machine Learning Components

- **Expense Prediction:** Estimates future expenses using historical spending data.
- **Anomaly Detection:** Identifies unusual spending patterns using Isolation Forest.
- **Expense Classification:** Supports categorization of financial transactions.
- **Deep Learning:** Uses a neural network model for expense prediction and pattern analysis.
- **Gemini AI:** Generates personalized financial insights and answers financial questions.

## Project Objective

The primary objective is to develop an intelligent financial management platform that combines data analytics, machine learning, and generative AI to help users understand their spending habits and make better financial decisions.

## Future Enhancements

- Advanced financial forecasting
- Automated savings recommendations
- More interactive financial reports
- Enhanced machine learning models
- Deployment as a cloud-based application

## Author

**Name:** VAKA DEVI SRI
**Project:** AI Expense Intelligence & Prediction System
**Domain:** Artificial Intelligence and Data Science
