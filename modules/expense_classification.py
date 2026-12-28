import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


TRAINING_DATA = {
    "Food": [
        "restaurant dinner lunch breakfast pizza burger biryani",
        "swiggy zomato food groceries snacks cafe",
        "hotel meal coffee tea",
        "food delivery supermarket vegetables fruits"
    ],
    "Transport": [
        "uber ola taxi cab auto bus train metro",
        "petrol diesel fuel car bike",
        "flight ticket railway ticket",
        "transport travel fare parking"
    ],
    "Shopping": [
        "clothes shoes shopping amazon flipkart",
        "electronics mobile laptop accessories",
        "fashion dress watch cosmetics",
        "online shopping purchase"
    ],
    "Entertainment": [
        "movie cinema netflix spotify games",
        "concert music subscription",
        "entertainment amusement park",
        "gaming theatre"
    ],
    "Healthcare": [
        "hospital doctor medicine pharmacy",
        "medical treatment health checkup",
        "clinic dentist laboratory",
        "health insurance"
    ],
    "Education": [
        "school college university fees",
        "course online learning books",
        "tuition examination training",
        "education certification"
    ],
    "Bills": [
        "electricity water gas bill",
        "internet wifi mobile recharge",
        "telephone broadband payment",
        "monthly utility bill"
    ],
    "Housing": [
        "house rent apartment maintenance",
        "home furniture repair",
        "property mortgage",
        "household expenses"
    ]
}


def train_classifier():
    texts = []
    labels = []

    for category, descriptions in TRAINING_DATA.items():
        for description in descriptions:
            words = description.split()

            for word in words:
                texts.append(word + " " + description)
                labels.append(category)

    model = Pipeline([
        ("vectorizer", TfidfVectorizer(ngram_range=(1, 2))),
        ("classifier", LogisticRegression(max_iter=1000))
    ])

    model.fit(texts, labels)

    return model


MODEL = train_classifier()


def predict_category(description):
    if not description or not description.strip():
        return "Other"

    prediction = MODEL.predict([description.strip()])[0]

    return prediction


def predict_category_with_confidence(description):
    if not description or not description.strip():
        return "Other", 0.0

    probabilities = MODEL.predict_proba([description.strip()])[0]
    index = probabilities.argmax()

    category = MODEL.classes_[index]
    confidence = float(probabilities[index])

    return category, round(confidence * 100, 2)


def categorize_transactions(descriptions):
    return [predict_category(description) for description in descriptions]