import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1. Connect to SQLite database
conn = sqlite3.connect("ecommerce.db")

# 2. SQL query: daily revenue (UTC issue fixed)
query = """
SELECT
    DATE(REPLACE(event_time, ' UTC', '')) AS event_date,
    SUM(price) AS revenue
FROM events
WHERE event_type = 'purchase'
GROUP BY event_date
ORDER BY event_date;
"""

# 3. Load data into pandas
df = pd.read_sql(query, conn)
conn.close()

# 4. Convert date column to datetime
df["event_date"] = pd.to_datetime(df["event_date"])

# 5. Plot
plt.figure(figsize=(12, 6))
print(len(df))
plt.scatter(df["event_date"], df["revenue"])

plt.xlabel("Date")
plt.ylabel("Revenue")
plt.title("Daily Revenue Trend")
plt.xticks(rotation=45)
plt.tight_layout()

# 6. Show plot
plt.show()
print(df["event_date"].min())
print(df["event_date"].max())
print(df.shape)
