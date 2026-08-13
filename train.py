"""
python train.py

Loads data/tickets.csv, trains a TF-IDF + Logistic Regression classifier
(compared against Naive Bayes), evaluates it, and saves model.pkl +
vectorizer.pkl for app.py / predict_cli.py to load.
"""

import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

from ticket_utils import clean_text

DATA_PATH = "data/tickets.csv"
RANDOM_STATE = 42


def load_data():
    df = pd.read_csv(DATA_PATH)
    df["text"] = (df["subject"].fillna("") + " " + df["body"].fillna("")).apply(clean_text)
    return df


def main():
    df = load_data()
    print(f"loaded {len(df)} tickets, classes: {sorted(df['category'].unique())}")

    X_train, X_test, y_train, y_test = train_test_split(
        df["text"], df["category"],
        test_size=0.2, random_state=RANDOM_STATE, stratify=df["category"],
    )

    vectorizer = TfidfVectorizer(max_features=3000, ngram_range=(1, 2), min_df=2)
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # Naive Bayes is the classic baseline for text, it models word counts
    # directly and is fast + hard to beat on small clean datasets.
    # Logistic Regression usually handles overlapping vocabulary a bit
    # better since it learns weighted decision boundaries rather than
    # treating features as conditionally independent, so we compare both
    # instead of assuming one is right.
    nb = MultinomialNB()
    nb.fit(X_train_vec, y_train)
    nb_acc = accuracy_score(y_test, nb.predict(X_test_vec))

    lr = LogisticRegression(max_iter=1000)
    lr.fit(X_train_vec, y_train)
    lr_acc = accuracy_score(y_test, lr.predict(X_test_vec))

    print(f"\nNaive Bayes accuracy:       {nb_acc:.3f}")
    print(f"Logistic Regression accuracy: {lr_acc:.3f}")

    model, model_name = (lr, "LogisticRegression") if lr_acc >= nb_acc else (nb, "MultinomialNB")
    print(f"\nusing {model_name} for the saved model")

    preds = model.predict(X_test_vec)
    print("\n" + classification_report(y_test, preds))
    print("confusion matrix, rows = actual, cols = predicted")
    print("classes:", list(model.classes_))
    print(confusion_matrix(y_test, preds, labels=model.classes_))

    joblib.dump(model, "model.pkl")
    joblib.dump(vectorizer, "vectorizer.pkl")
    print("\nsaved model.pkl and vectorizer.pkl")


if __name__ == "__main__":
    main()
