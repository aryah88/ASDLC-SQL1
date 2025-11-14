# E-commerce Data Analysis Project

This project demonstrates data ingestion and analysis of e-commerce data using Python and SQL.

## Project Structure

```
ecommerce_data_project/
├── data/               # CSV data files
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── order_items.csv
│   └── categories.csv
└── src/                # Source code
    ├── requirements.txt
    ├── database.py     # Database setup and connection
    ├── etl.py         # Data ingestion script
    └── queries.sql     # SQL queries
```

## Setup

1. Install dependencies:
   ```
   pip install -r src/requirements.txt
   ```

2. Run the ETL process:
   ```
   python src/etl.py
   ```

3. Execute SQL queries from `src/queries.sql`
