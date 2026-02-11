import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("ecommerce.db")

query = """
SELECT
    category_code,
    SUM(price) AS revenue
FROM events
WHERE event_type = 'purchase'
  AND category_code IS NOT NULL
GROUP BY category_code
ORDER BY revenue DESC
LIMIT 10;
"""

df = pd.read_sql(query, conn)
conn.close()




plt.figure()
plt.barh(df["category_code"], df["revenue"])
plt.gca().invert_yaxis()
plt.title("Top 10 Categories by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Category")
plt.tight_layout()
plt.show()

