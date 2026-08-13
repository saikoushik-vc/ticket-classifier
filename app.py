"""
streamlit run app.py

Simple live triage demo: paste a ticket, get category + confidence +
review flag + priority. Trains from data/tickets.csv on first launch if
model.pkl / vectorizer.pkl aren't already saved, so this works standalone
without having to run train.py separately first.
"""

import os
import joblib
import streamlit as st

from ticket_utils import classify

st.set_page_config(page_title="Ticket Triage", page_icon="🎫", layout="centered")


@st.cache_resource
def get_model():
    if os.path.exists("model.pkl") and os.path.exists("vectorizer.pkl"):
        return joblib.load("model.pkl"), joblib.load("vectorizer.pkl")

    # no saved artifacts, train on the spot (same steps as train.py)
    import pandas as pd
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from ticket_utils import clean_text

    df = pd.read_csv("data/tickets.csv")
    df["text"] = (df["subject"].fillna("") + " " + df["body"].fillna("")).apply(clean_text)

    vectorizer = TfidfVectorizer(max_features=3000, ngram_range=(1, 2), min_df=2)
    X = vectorizer.fit_transform(df["text"])
    model = LogisticRegression(max_iter=1000)
    model.fit(X, df["category"])

    joblib.dump(model, "model.pkl")
    joblib.dump(vectorizer, "vectorizer.pkl")
    return model, vectorizer


model, vectorizer = get_model()

st.title("Support Ticket Triage")
st.caption("TF-IDF + Logistic Regression classifier over Billing / Technical / HR / General")

example = st.selectbox(
    "Try an example or write your own below",
    [
        "-- pick an example --",
        "My card keeps getting declined every time I try to renew my subscription.",
        "The app crashes every time I open the reports tab, this is really frustrating.",
        "Can I get an update on my leave balance for this quarter?",
        "Just wanted to say the new update looks great, nice work team.",
        "Not sure who handles this but something's wrong with my account.",
    ],
)

default_text = "" if example.startswith("--") else example
ticket_text = st.text_area("Ticket subject + body", value=default_text, height=140,
                            placeholder="Paste or type a support ticket here...")

if st.button("Classify", type="primary") and ticket_text.strip():
    result = classify(ticket_text, model, vectorizer)

    if result["needs_review"]:
        st.warning(f"**Needs human review** — best guess is **{result['predicted_category']}** "
                   f"but confidence is only {result['confidence']*100:.1f}%, below the 60% "
                   f"auto-assign threshold.")
    else:
        st.success(f"**{result['predicted_category']}** — {result['confidence']*100:.1f}% confidence")

    priority_color = "🔴" if result["priority"] == "Urgent" else "🟢"
    st.write(f"Priority: {priority_color} {result['priority']}")

    st.write("Score breakdown:")
    for cat, score in sorted(result["all_scores"].items(), key=lambda x: -x[1]):
        st.progress(score, text=f"{cat}: {score*100:.1f}%")

st.divider()
st.caption("Tickets flagged for review aren't auto-assigned, they'd go to a manual queue in a real system.")
