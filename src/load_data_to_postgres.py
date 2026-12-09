
import pandas as pd
from db_connection import engine

# Define datasets to import
datasets = {
    "sales": "data/processed/cleaned_sales.csv",
    "stock_adjustments": "data/processed/stock_adjustments.csv",
    "cancelled_transactions": "data/processed/cancelled_transactions.csv",
    "invalid_price_records": "data/processed/invalid_price_records.csv"
}

print("STARTING DATA IMPORT")
print("=" * 40)

for table_name, file_path in datasets.items():

    print(f"\nImporting {table_name}...")

    df = pd.read_csv(
        file_path,
        dtype={"Invoice": str},
        low_memory=False
    )

    df.to_sql(
        name=table_name,
        con=engine,
        schema="ecommerce",
        if_exists="replace",
        index=False,
        chunksize=500,
        method="multi"
    )

    print(f"Successfully imported {len(df)} records.")

print("\nDATA IMPORT COMPLETED!")
