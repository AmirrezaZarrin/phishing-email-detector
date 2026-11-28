# ml_model.py - Steps 4 and 5: train three machine learning models.
#
# Supervised learning (AI 1 lecture - its example is "Spam detection"):
# we show the model thousands of emails WITH the right answer (the label),
# and it learns the pattern by itself.
#
# AI 2 lecture - "How Machine Learning Works":
#   Data -> Learning -> Algorithm -> Model -> Prediction
#
# Model 1: Decision Tree - asks yes/no questions like a flowchart
# Model 2: KNN - finds the 9 most similar emails and lets them vote
# Model 3: Naive Bayes - the classic spam filter. It reads EVERY word and
#          learns how likely each word is to appear in phishing vs safe emails.
#
# Models 1 and 2 learn from our 7 feature numbers (features.py).
# Model 3 learns from the words themselves.

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score

import features


def load_data():
    """Load the features table (X), the answers (y) and the email texts."""
    table = pd.read_csv("data/features.csv")
    X = table[features.feature_names]
    y = table["is_phishing"]

    # The same emails, in the same order, as text (for Naive Bayes)
    emails = pd.read_csv("data/Phishing_Email.csv")
    emails = emails.dropna(subset=["Email Text"])
    texts = list(emails["Email Text"])
    return X, y, texts


def scale(X, max_values):
    """Divide every column by its biggest value, so all numbers are 0 to 1.

    KNN measures DISTANCE between emails. Without scaling, word_count
    (thousands) would drown out keyword_count (usually 0-10).
    """
    return X / max_values


def train_models():
    """Split the data, train all 3 models, return them in a dictionary."""
    X, y, texts = load_data()

    # 80% of emails to learn from, 20% kept hidden to test on
    # (projects PDF: "Split the data into training and testing sets").
    # Splitting X, y and texts together keeps every email lined up.
    X_train, X_test, y_train, y_test, texts_train, texts_test = train_test_split(
        X, y, texts, test_size=0.2, random_state=42)

    # Model 1: Decision Tree, at most 8 questions deep (stops overfitting)
    tree = DecisionTreeClassifier(max_depth=8, random_state=42)
    tree.fit(X_train, y_train)

    # Model 2: KNN with k = 9 neighbours, on scaled numbers
    max_values = X_train.max()
    for name in features.feature_names:
        if max_values[name] == 0:
            max_values[name] = 1          # avoid dividing by zero
    knn = KNeighborsClassifier(n_neighbors=9)
    knn.fit(scale(X_train, max_values), y_train)

    # Model 3: Naive Bayes on word counts.
    # CountVectorizer = tokenization (AI 3 lecture) + counting every word.
    # It learns a vocabulary from the training emails, then turns each
    # email into "how many times does each word appear".
    word_counter = CountVectorizer()
    word_counts_train = word_counter.fit_transform(texts_train)
    bayes = MultinomialNB()
    bayes.fit(word_counts_train, y_train)

    models = {
        "Decision Tree": tree,
        "KNN": knn,
        "Naive Bayes": bayes,
        "max_values": max_values,         # needed by KNN
        "word_counter": word_counter,     # needed by Naive Bayes
        "X_test": X_test,
        "y_test": y_test,
        "texts_test": texts_test,
    }
    return models


def predict_test_set(models, model_name):
    """Let one model predict every hidden test email."""
    model = models[model_name]
    if model_name == "KNN":
        return model.predict(scale(models["X_test"], models["max_values"]))
    elif model_name == "Naive Bayes":
        return model.predict(models["word_counter"].transform(models["texts_test"]))
    else:
        return model.predict(models["X_test"])


def test_accuracy(models, model_name):
    """Accuracy = % of the hidden test emails the model got right."""
    predictions = predict_test_set(models, model_name)
    accuracy = accuracy_score(models["y_test"], predictions) * 100
    return round(accuracy, 1)


def predict_email(email_text, models, model_name="Naive Bayes"):
    """Predict ONE new email. Returns (is_phishing, confidence %)."""
    model = models[model_name]

    if model_name == "Naive Bayes":
        row = models["word_counter"].transform([email_text])
    else:
        row = pd.DataFrame([features.email_features(email_text)],
                           columns=features.feature_names)
        if model_name == "KNN":
            row = scale(row, models["max_values"])

    prediction = model.predict(row)[0]
    # predict_proba = how sure the model is, for [safe, phishing]
    phishing_chance = model.predict_proba(row)[0][1] * 100

    if prediction == 1:
        return True, round(phishing_chance, 1)
    else:
        return False, round(100 - phishing_chance, 1)
