import sqlite3

conn = sqlite3.connect("products.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS seller")

conn.commit()
conn.close()

print("seller table deleted")