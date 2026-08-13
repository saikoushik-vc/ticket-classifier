"""
Shared logic between train.py, app.py and predict_cli.py so the cleaning
and classification rules don't drift between the training script and the
two demo entry points.
"""

import re

# Skipping nltk here on purpose, downloading its stopword corpus needs a
# network call that isn't guaranteed at runtime, and this list covers what
# actually shows up in ticket text.
STOPWORDS = set("""
a an the this that these those is are was were be been being
i you he she it we they me him her us them my your his its our their
and or but if then so because as of at by for with about against between
into through during before after above below to from up down in out on off
over under again further once here there when where why how all any both
each few more most other some such no nor not only own same than too very
s t can will just don should now do does did doing have has had having
""".split())

CONFIDENCE_THRESHOLD = 0.60

# very simple keyword rule for the priority bonus, not ML, deliberately so
URGENT_KEYWORDS = [
    "urgent", "asap", "immediately", "down", "outage", "not working",
    "broken", "crashed", "crashing", "critical", "emergency", "blocked",
    "blocking", "can't access", "cannot access", "stuck",
]


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\.\S+", " ", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    tokens = [t for t in text.split() if t not in STOPWORDS and len(t) > 2]
    return " ".join(tokens)


def tag_priority(raw_text):
    text = raw_text.lower()
    for kw in URGENT_KEYWORDS:
        if kw in text:
            return "Urgent"
    return "Normal"


def classify(raw_text, model, vectorizer):
    """
    Runs the full inference path for one ticket: clean -> vectorize ->
    predict -> confidence -> review flag -> priority tag.
    Returns a dict, this is what app.py and predict_cli.py both render.
    """
    cleaned = clean_text(raw_text)
    X = vectorizer.transform([cleaned])
    proba = model.predict_proba(X)[0]
    classes = model.classes_
    best_idx = proba.argmax()
    predicted = classes[best_idx]
    confidence = float(proba[best_idx])
    needs_review = confidence < CONFIDENCE_THRESHOLD

    return {
        "predicted_category": predicted,
        "confidence": round(confidence, 3),
        "needs_review": needs_review,
        "priority": tag_priority(raw_text),
        "all_scores": {c: round(float(p), 3) for c, p in zip(classes, proba)},
    }
