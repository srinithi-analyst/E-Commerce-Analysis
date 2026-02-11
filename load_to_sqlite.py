import pandas as pd
import sqlite3

# read sampled data
df = pd.read_csv("events_sample.csv")

# create sqlite database
conn = sqlite3.connect("ecommerce.db")

# load data into table
df.to_sql("events", conn, if_exists="replace", index=False)

conn.close()

print("SQLite database created: ecommerce.db")
