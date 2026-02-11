import sqlite3
import pandas as pd

conn = sqlite3.connect("ecommerce.db")

query = """
SELECT
    brand,
    ROUND(SUM(price), 2) AS revenue
FROM events
WHERE event_type = 'purchase'
  AND brand IS NOT NULL
GROUP BY brand
ORDER BY revenue DESC
LIMIT 10;
"""






df = pd.read_sql(query, conn)
print(df)

conn.close()
