
import csv
import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
csv_file = folder / "sales_data.csv"
db_file = folder / "sales.db"

# EXTRACT
with open(csv_file, "r", encoding="utf-8-sig", newline="") as file:
    lines = (line for line in file if line.strip())
    reader = csv.DictReader(lines)
    data = list(reader)

print("CSV columns:", reader.fieldnames)
print("Extracted records:", len(data))

# TRANSFORM
cleaned_data = []

for row in data:
    quantity = int(row["quantity"])
    price = float(row["price"])

    if quantity > 0 and price > 0:
        cleaned_data.append((
            int(row["order_id"]),
            row["customer"].strip(),
            row["product"].strip(),
            quantity,
            price,
            quantity * price
        ))

print("Valid records:", len(cleaned_data))

# LOAD
connection = sqlite3.connect(db_file)
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    order_id INTEGER PRIMARY KEY,
    customer TEXT,
    product TEXT,
    quantity INTEGER,
    price REAL,
    total REAL
)
""")

cursor.executemany("""
INSERT OR REPLACE INTO sales
VALUES (?, ?, ?, ?, ?, ?)
""", cleaned_data)

connection.commit()

# ANALYSIS
cursor.execute("""
SELECT product, SUM(total) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC
""")

print("\nProduct-wise Revenue:")
for result in cursor.fetchall():
    print(result)

connection.close()

print("\nETL Pipeline Completed Successfully!")
