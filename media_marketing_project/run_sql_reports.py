import sqlite3
import pandas as pd

# Connect to the database you created in your pipeline
conn = sqlite3.connect('smartmedia.db')

# Load the cleaned data into SQL (if you haven't yet)
df = pd.read_csv('cleaned_smartmedia_data.csv')
df.to_sql('smartmedia_data', conn, if_exists='replace', index=False)

# Run a sample query from your file
query = """
SELECT source, SUM(tokens_claimed) as total_tokens 
FROM smartmedia_data 
GROUP BY source 
ORDER BY total_tokens DESC
"""

results = pd.read_sql(query, conn)
print("--- TOP PERFORMING SOURCES BY TOKEN CLAIMS ---")
print(results)
