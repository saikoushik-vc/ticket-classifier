import pandas as pd

df = pd.read_csv("data/tickets.csv")
print(df.shape)
print(df["category"].value_counts())
print(df.head())