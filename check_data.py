import pandas as pd

df = pd.read_csv("events_sample.csv")

print("Rows:", len(df))
print("Columns:", df.columns.tolist())
print(df.head())
