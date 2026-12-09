
import pandas as pd

# Load cleaned sales data
df = pd.read_csv(
    "data/processed/cleaned_sales.csv",
    dtype={"Invoice": str},
    parse_dates=["InvoiceDate"],
    low_memory=False
)
print("=" * 55)
print("ECOMMERCE EXPLORATORY DATA ANALYSIS")
print("=" * 55)

# 1. Dataset overview
print("\n1. DATASET OVERVIEW")
print("-" * 40)

print("Total records:", len(df))
print("Unique invoices:", df["Invoice"].nunique())
print("Unique customers:", df["Customer ID"].nunique())
print("Unique products:", df["StockCode"].nunique())
print("Unique countries:", df["Country"].nunique())

# 2. Date range
print("\n2. TRANSACTION DATE RANGE")
print("-" * 40)

print("First transaction:", df["InvoiceDate"].min())
print("Last transaction:", df["InvoiceDate"].max())

# 3. Revenue overview
print("\n3. REVENUE OVERVIEW")
print("-" * 40)

print("Total revenue: £", round(df["Revenue"].sum(), 2))
print("Average transaction line revenue: £", round(df["Revenue"].mean(), 2))
print("Highest transaction line revenue: £", round(df["Revenue"].max(), 2))

# 4. Quantity analysis
print("\n4. QUANTITY ANALYSIS")
print("-" * 40)

print("Total units sold:", df["Quantity"].sum())
print("Average quantity per record:", round(df["Quantity"].mean(), 2))

# 5. Country performance
print("\n5. TOP 10 COUNTRIES BY REVENUE")
print("-" * 40)

country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(country_revenue.round(2))

# 6. Monthly revenue
print("\n6. MONTHLY REVENUE")
print("-" * 40)

df["Sales_Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_revenue = (
    df.groupby("Sales_Month")["Revenue"]
    .sum()
)

print(monthly_revenue.round(2))

print("\n" + "=" * 55)
print("EXPLORATORY DATA ANALYSIS COMPLETED")
print("=" * 55)
