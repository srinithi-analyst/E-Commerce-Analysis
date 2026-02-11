import sqlite3
import pandas as pd

conn = sqlite3.connect("ecommerce.db")

# Query 1: total rows
query1 = """
SELECT COUNT(*) AS total_rows
FROM events;
"""
df1 = pd.read_sql_query(query1, conn)
print(df1)

# Query 2: event type distribution
query2 = """
SELECT
    event_type,
    COUNT(*) AS cnt
FROM events
GROUP BY event_type
ORDER BY cnt DESC;
"""
df2 = pd.read_sql_query(query2, conn)
print(df2)

conn.close()
