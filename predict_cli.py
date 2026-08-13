"""
python predict_cli.py

Quick terminal version of the live demo, for when you just want to paste
in a ticket and see the prediction without spinning up Streamlit. Run
train.py first if model.pkl / vectorizer.pkl don't exist yet.
"""

import os
import sys
import joblib

from ticket_utils import classify

MODEL_PATH = "model.pkl"
VECTORIZER_PATH = "vectorizer.pkl"


def load_artifacts():
    if not (os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH)):
        print("model.pkl / vectorizer.pkl not found, run `python train.py` first.")
        sys.exit(1)
    return joblib.load(MODEL_PATH), joblib.load(VECTORIZER_PATH)


def print_result(result):
    print("-" * 50)
    if result["needs_review"]:
        print(f"NEEDS HUMAN REVIEW  (best guess: {result['predicted_category']}, "
              f"confidence {result['confidence']*100:.1f}%, below 60% threshold)")
    else:
        print(f"Category: {result['predicted_category']}  "
              f"(confidence {result['confidence']*100:.1f}%)")
    print(f"Priority: {result['priority']}")
    print("Scores:", ", ".join(f"{k} {v*100:.0f}%" for k, v in result["all_scores"].items()))
    print("-" * 50)


def main():
    model, vectorizer = load_artifacts()
    print("Ticket triage CLI. Paste a ticket subject+body, empty line to quit.\n")
    while True:
        text = input("Ticket text > ").strip()
        if not text:
            print("bye")
            break
        result = classify(text, model, vectorizer)
        print_result(result)


if __name__ == "__main__":
    main()
