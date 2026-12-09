
import pandas as pd
import numpy as np

# 1. Load cleaned datasets
sales = pd.read_csv(
    "data/processed/cleaned_sales.csv",
    dtype={"Invoice": str},
    low_memory=False
)

stock_adjustments = pd.read_csv(
    "data/processed/stock_adjustments.csv",
    dtype={"Invoice": str},
    low_memory=False
)

cancelled = pd.read_csv(
    "data/processed/cancelled_transactions.csv",
    dtype={"Invoice": str},
    low_memory=False
)

invalid_prices = pd.read_csv(
    "data/processed/invalid_price_records.csv",
    dtype={"Invoice": str},
    low_memory=False
)

print("DATA VALIDATION REPORT")
print("=" * 45)

# 2. Check record counts
print("\n1. RECORD COUNTS")
print("Sales:", len(sales))
print("Stock adjustments:", len(stock_adjustments))
print("Cancelled:", len(cancelled))
print("Invalid prices:", len(invalid_prices))

# 3. Check sales data rules
print("\n2. SALES VALIDATION")

print(
    "All quantities positive:",
    (sales["Quantity"] > 0).all()
)

print(
    "All prices positive:",
    (sales["Price"] > 0).all()
)

print(
    "No missing revenue:",
    sales["Revenue"].notnull().all()
)

# Verify revenue calculation
expected_revenue = sales["Quantity"] * sales["Price"]

print(
    "Revenue calculations correct:",
    np.isclose(
        sales["Revenue"],
        expected_revenue
    ).all()
)

# 4. Check stock adjustments
print("\n3. STOCK ADJUSTMENTS VALIDATION")

print(
    "All stock adjustment quantities negative:",
    (stock_adjustments["Quantity"] < 0).all()
)

print(
    "All stock adjustment prices zero:",
    (stock_adjustments["Price"] == 0).all()
)

print(
    "No customer IDs in stock adjustments:",
    stock_adjustments["Customer ID"].isnull().all()
)

# 5. Check cancelled invoices
print("\n4. CANCELLATION VALIDATION")

print(
    "All cancelled invoice IDs start with C:",
    cancelled["Invoice"].astype(str).str.startswith("C").all()
)

# 6. Check invalid prices
print("\n5. INVALID PRICE VALIDATION")

print(
    "All invalid prices are zero or negative:",
    (invalid_prices["Price"] <= 0).all()
)

# 7. Check duplicate records in sales
print("\n6. DUPLICATE VALIDATION")

print(
    "Duplicate sales rows:",
    sales.duplicated().sum()
)

# 8. Financial summary
print("\n7. FINANCIAL SUMMARY")

gross_revenue = sales["Revenue"].sum()

print(
    "Gross sales revenue:",
    round(gross_revenue, 2)
)

print(
    "Stock adjustment records excluded from revenue:",
    len(stock_adjustments)
)

print("\nValidation completed!")
