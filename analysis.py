import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("events_sample.csv")

print("Rows:", df.shape[0])
print("Columns:", df.columns.tolist())
print(df.head())
print("\nEvent type distribution:")
print(df["event_type"].value_counts())
funnel = (
    df.groupby("event_type")["user_id"]
    .nunique()
    .reset_index(name="users")
)

print("\nFunnel table:")
print(funnel)
plt.figure()
plt.bar(funnel["event_type"], funnel["users"])
plt.title("User Funnel")
plt.xlabel("Event Type")
plt.ylabel("Unique Users")
plt.show()


import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("ecommerce.db")

query = """
SELECT
    COUNT(DISTINCT CASE WHEN event_type = 'view' THEN user_session END) AS view_sessions,
    COUNT(DISTINCT CASE WHEN event_type = 'cart' THEN user_session END) AS cart_sessions,
    COUNT(DISTINCT CASE WHEN event_type = 'purchase' THEN user_session END) AS purchase_sessions
FROM events;
"""

df = pd.read_sql(query, conn)
conn.close()

# Conversion rates
df["view_to_cart"] = df["cart_sessions"] / df["view_sessions"] * 100
df["cart_to_purchase"] = df["purchase_sessions"] / df["cart_sessions"] * 100

print(df)

# Plot
labels = ["View → Cart", "Cart → Purchase"]
values = [df["view_to_cart"][0], df["cart_to_purchase"][0]]

plt.figure()
plt.bar(labels, values)
plt.ylabel("Conversion Rate (%)")
plt.title("Conversion Rate Analysis")

plt.tight_layout()
plt.savefig("conversion_rate.png")   # IMPORTANT
plt.show()


