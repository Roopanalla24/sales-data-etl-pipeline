# Amazon Sales ETL Pipeline

## Project Overview

The Amazon Sales ETL Pipeline is a Python-based data engineering project that extracts sales data from a CSV file, validates and transforms the records, stores the cleaned data in a SQLite database, and performs sales analysis using SQL queries.

## Technologies Used

- **Python 3** – ETL processing
- **CSV** – Source data
- **SQLite** – Database storage
- **SQL** – Sales analysis
- **Git & GitHub** – Version control

## ETL Architecture

```text
       Sales Data (CSV)
              |
              v
          EXTRACT
              |
              v
       Data Validation
              |
              v
          TRANSFORM
              |
       Calculate Revenue
       Remove Invalid Rows
              |
              v
            LOAD
              |
              v
        SQLite Database
              |
              v
          SQL Analysis
              |
              v
       Sales Revenue Report
```

## Project Structure

```text
amazon-sales-etl-pipeline/
│
├── etl_pipeline.py
├── check_csv.py
├── sales_data.csv
├── sales.db
├── queries.sql
├── requirements.txt
├── README.md
└── .gitignore
```

## Key Features

1. Extracts sales records from CSV files.
2. Validates required CSV columns.
3. Cleans customer and product names.
4. Checks for invalid quantities and prices.
5. Detects duplicate order IDs within the input file.
6. Calculates total sales using:

   `Total = Quantity × Price`

7. Stores cleaned records in a SQLite database.
8. Generates product-wise revenue reports.
9. Supports SQL-based sales analysis.

## Database Schema

**Table: sales**

| Column | Data Type |
|---|---|
| order_id | INTEGER (Primary Key) |
| customer | TEXT |
| product | TEXT |
| quantity | INTEGER |
| price | REAL |
| total | REAL |

## SQL Analysis

The project includes SQL queries to:

- Display all sales records.
- Calculate total revenue.
- Calculate product-wise revenue.
- Find customer-wise spending.
- Identify the highest-value order.

## How to Run the Project

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Open the project directory**

```bash
cd amazon-sales-etl-pipeline
```

**Step 3: Run the ETL pipeline**

```bash
py etl_pipeline.py
```

No external Python packages are required. The project uses Python standard libraries.

## Sample Execution Output

```text
CSV columns: ['order_id', 'customer', 'product',
'quantity', 'price']

Extracted records: 7
Valid records: 7
Invalid records: 0

Product-wise Revenue:

('Laptop', 100000.0)
('Monitor', 24000.0)
('Keyboard', 4500.0)
('Mouse', 1500.0)

ETL Pipeline Completed Successfully!
```

## Database Verification

```text
Total records: 7
Total revenue: 130000.0
```

## Learning Outcomes

Through this project, I gained practical experience in:

- Building an ETL pipeline using Python.
- Reading and processing CSV datasets.
- Data cleaning and validation.
- Working with SQLite databases.
- Writing SQL queries for data analysis.
- Using Git and GitHub for version control.

## Author

**Roopa Nalla**

B.Tech Student | Computer Science and Machine Learning

GitHub: [Add your GitHub profile link]