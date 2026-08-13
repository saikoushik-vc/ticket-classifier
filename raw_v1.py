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