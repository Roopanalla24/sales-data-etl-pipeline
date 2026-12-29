
import csv
import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
csv_file = folder / "sales_data.csv"
db_file = folder / "sales.db"



# EXTRACT
with open(csv_file, "r", encoding="utf-8-sig", newline="") as file:

    lines = [line for line in file if line.strip()]
    reader = csv.DictReader(lines)

    required_columns = {
        "order_id",
        "customer",
        "product",
        "quantity",
        "price"
    }

    if not reader.fieldnames:
        raise ValueError("CSV file is empty or has no header")

    if not required_columns.issubset(reader.fieldnames):
        raise ValueError("CSV is missing required columns")

    data = list(reader)

print("CSV columns:", reader.fieldnames)
print("Extracted records:", len(data))




# TRANSFORM
cleaned_data = []
invalid_records = 0
seen_order_ids = set()

for row in data:
    try:
        order_id = int(row["order_id"])
        customer = row["customer"].strip()
        product = row["product"].strip()
        quantity = int(row["quantity"])
        price = float(row["price"])

        # Validate data
        if not customer or not product:
            raise ValueError("Customer or product is empty")

        if quantity <= 0 or price <= 0:
            raise ValueError("Quantity and price must be positive")

        if order_id in seen_order_ids:
            raise ValueError("Duplicate order ID")

        seen_order_ids.add(order_id)

        total = quantity * price

        cleaned_data.append((
            order_id,
            customer,
            product,
            quantity,
            price,
            total
        ))

    except (ValueError, TypeError, KeyError) as error:
        invalid_records += 1
        print("Skipping invalid record:", error)

print("Valid records:", len(cleaned_data))
print("Invalid records:", invalid_records)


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
