import pandas as pd

df = pd.read_csv(
    r"C:\Users\DELL\Downloads\archive (11)\2019-Oct.csv",
    nrows=1_000_000
)

df.to_csv("events_sample.csv", index=False)

print("events_sample.csv created")
