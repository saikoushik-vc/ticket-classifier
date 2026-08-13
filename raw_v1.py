import pandas as pd

df = pd.read_csv("data/tickets.csv")
print(df.shape)
print(df["category"].value_counts())
print(df.head())

import re

STOPWORDS = set("the a an is are was were and or but to of in on for with this that it".split())

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    words = [w for w in text.split() if w not in STOPWORDS and len(w) > 2]
    return " ".join(words)

df["text"] = (df["subject"] + " " + df["body"]).apply(clean_text)
print(df[["subject", "text"]].head(3))

print(df["text"].iloc[0])

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["category"], test_size=0.2, random_state=42
)

vectorizer = TfidfVectorizer(max_features=1000)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

print(X_train_vec.shape)
print(X_test_vec.shape)


from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

model = MultinomialNB()
model.fit(X_train_vec, y_train)

preds = model.predict(X_test_vec)
print("accuracy:", accuracy_score(y_test, preds))
print(classification_report(y_test, preds))

new_tickets = [
    "I was charged twice for my subscription this month",
    "The app keeps crashing every time I log in",
    "How many sick leave days do I have left",
    "Do you offer discounts for students",
    "Not sure who to contact but something seems wrong with my account",
]

new_clean = [clean_text(t) for t in new_tickets]
new_vec = vectorizer.transform(new_clean)
preds = model.predict(new_vec)

for ticket, pred in zip(new_tickets, preds):
    print(f"{pred:12} | {ticket}")


# limitations of this version:
# - stopword list is short and hand-typed, missing a lot of common filler words
# - only unigrams, no bigrams, so phrases like "not working" get split apart
# - no confidence score returned, just the top label, so a wrong guess like
#   the "student discounts" one above would get silently auto-assigned
#   instead of flagged for review
# - didn't compare against Logistic Regression, just went with Naive Bayes
#   as a first pass