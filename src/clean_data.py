
import pandas as pd
from pathlib import Path

# 1. Load original dataset
file_path = "data/raw/online_retail_II.xlsx"

df1 = pd.read_excel(file_path, sheet_name="Year 2009-2010")
df2 = pd.read_excel(file_path, sheet_name="Year 2010-2011")

df = pd.concat([df1, df2], ignore_index=True)

print("Original records:", len(df))

# 2. Remove exact duplicate rows
df = df.drop_duplicates()

print("After removing duplicates:", len(df))

# 3. Identify cancelled invoices
cancelled = df[
    df["Invoice"].astype(str).str.startswith("C")
].copy()

# 4. Separate completed sales and return records
completed = df[
    ~df["Invoice"].astype(str).str.startswith("C")
].copy()

stock_adjustments = completed[
    completed["Quantity"] < 0
].copy()

# 5. Keep only positive-quantity transactions
sales = completed[
    completed["Quantity"] > 0
].copy()

# 6. Separate records with invalid prices
invalid_prices = sales[
    sales["Price"] <= 0
].copy()

sales = sales[
    sales["Price"] > 0
].copy()

# 7. Calculate transaction revenue
sales["Revenue"] = sales["Quantity"] * sales["Price"]


# 9. Create output directory
Path("data/processed").mkdir(parents=True, exist_ok=True)

# 10. Export cleaned datasets
sales.to_csv(
    "data/processed/cleaned_sales.csv",
    index=False
)

stock_adjustments.to_csv(
    "data/processed/stock_adjustments.csv",
    index=False
)

cancelled.to_csv(
    "data/processed/cancelled_transactions.csv",
    index=False
)

invalid_prices.to_csv(
    "data/processed/invalid_price_records.csv",
    index=False
)

# 11. Print cleaning summary
print("\n--- CLEANING SUMMARY ---")
print("Cleaned sales records:", len(sales))
print("Stock adjustment records:", len(stock_adjustments))
print("Cancelled records:", len(cancelled))
print("Invalid price records:", len(invalid_prices))
print("Missing customer IDs in sales:", sales["Customer ID"].isnull().sum())
print("Missing descriptions in sales:", sales["Description"].isnull().sum())
print("Total sales revenue:", round(sales["Revenue"].sum(), 2))

print("\nCleaning completed successfully!")
