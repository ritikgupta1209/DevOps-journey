import psycopg2
import pandas as pd

conn = psycopg2.connect(
    host="localhost", port=5432,
    dbname="postgres", user="postgres", password="dev123"
)

df = pd.read_sql("SELECT * FROM orders", conn)
print(df)
print("\nTotal revenue:", df["amount"].sum())

conn.close()