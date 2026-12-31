import os
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Database Connection
DATA_DIR = Path(__file__).resolve().parent / "Data"

if not os.getenv("MYSQL_PASSWORD"):
    raise ValueError("Set the Mysql Password environment variable first")

connection_url = URL.create(
    drivername = "mysql+pymysql",
    username = "root",
    password = os.getenv("MYSQL_PASSWORD"),
    host = "localhost",
    port = 3306,
    database = "shopsphere"
)

engine = create_engine(connection_url)

# Testing the connction
with engine.connect() as connection:
    result = connection.execute(text("SELECT DATABASE()"))
    print("Connected to database : ", result.scalar())


# Loading the .csv file to MySQL database
datasets = {
    "customers": "customers.csv",
    "products": "products.csv",
    "stores": "stores.csv",
    "orders": "orders.csv",
    "order_items": "order_items.csv",
    "payments": "payments.csv",
    "inventory": "inventory.csv",
    "website_events": "website_events.csv"
}

for table_name, file_name in datasets.items():
    file_path = DATA_DIR / file_name
    print(f"\nLoading {table_name}...")

    if not file_path.exists():
        raise FileNotFoundError(f"CSV file not found : {file_path}")

    df = pd.read_csv(file_path)
    print("CSV records: ", len(df))

    df.to_sql(
        name = table_name,
        con = engine,
        if_exists = "append",
        index = False,
        chunksize = 1000,
        method = "multi"
    )

    print(f"Sucessfully inserted {len(df)} records in {table_name}")

# Verifying the count of records
print("\n************Mysql Record Counts****************")

with engine.connect() as connection:
    for table_name in datasets:
        query = text(f"SELECT COUNT(*) FROM {table_name}")
        count = connection.execute(query).scalar()
        print(f"{table_name} record counts : {count}")

engine.dispose()

print("\nData loading completed")
