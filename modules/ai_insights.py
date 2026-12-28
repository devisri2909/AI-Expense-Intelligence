import os
from google import genai


def get_ai_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return None

    return genai.Client(api_key=api_key)


def generate_financial_insights(income, expenses, savings, transactions):

    client = get_ai_client()

    if client is None:
        return "Gemini API key not configured. Please add GEMINI_API_KEY."

    prompt = f"""
    You are an intelligent personal finance assistant.

    Analyze the following financial information:

    Total Income: ₹{income}
    Total Expenses: ₹{expenses}
    Total Savings: ₹{savings}

    Recent Transactions:
    {transactions}

    Provide:
    1. Spending behaviour analysis.
    2. Major spending observations.
    3. Practical money-saving suggestions.
    4. Budget improvement recommendations.
    5. Financial health summary.

    Keep the response clear, practical and concise.
    Do not invent transaction details.
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as error:
        return f"AI insight generation failed: {error}"


def generate_saving_suggestions(income, expenses):

    client = get_ai_client()

    if client is None:
        return "Please configure your Gemini API key."

    prompt = f"""
    My monthly income is ₹{income}.
    My monthly expenses are ₹{expenses}.

    Suggest five practical ways to save money.
    Include a realistic monthly saving target.
    Keep the answer beginner-friendly.
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as error:
        return f"Unable to generate suggestions: {error}"


def ask_financial_assistant(question, financial_context=""):

    client = get_ai_client()

    if client is None:
        return "Please configure your Gemini API key."

    prompt = f"""
    You are an AI personal finance assistant.

    Financial Context:
    {financial_context}

    User Question:
    {question}

    Answer in simple language with practical suggestions.
    Do not pretend to be a certified financial advisor.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as error:
        return f"Unable to answer: {error}"