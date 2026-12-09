
import pandas as pd
from pathlib import Path

# Load cleaned sales data
df = pd.read_csv(
    "data/processed/cleaned_sales.csv",
    dtype={"Invoice": str, "StockCode": str},
    parse_dates=["InvoiceDate"],
    low_memory=False
)

# Analyse product performance
product_analysis = (
    df.groupby(["StockCode", "Description"])
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum"),
        Total_Orders=("Invoice", "nunique"),
        Unique_Customers=("Customer ID", "nunique")
    )
    .reset_index()
)

# Calculate average revenue per order
product_analysis["Revenue_Per_Order"] = (
    product_analysis["Total_Revenue"]
    / product_analysis["Total_Orders"]
)

# Round monetary values
money_columns = ["Total_Revenue", "Revenue_Per_Order"]
product_analysis[money_columns] = (
    product_analysis[money_columns].round(2)
)

# Sort by revenue
product_analysis = product_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

# Create reports folder if needed
Path("reports").mkdir(exist_ok=True)

# Save complete product analysis
product_analysis.to_csv(
    "reports/product_performance_analysis.csv",
    index=False
)

# Display results
print("=" * 55)
print("PRODUCT PERFORMANCE ANALYSIS")
print("=" * 55)

print("\nTotal unique products:",
      product_analysis["StockCode"].nunique())

print("\nTotal product revenue:",
      round(product_analysis["Total_Revenue"].sum(), 2))

print("\nTOP 10 PRODUCTS BY REVENUE")

print(
    product_analysis.head(10).to_string(index=False)
)

print("\nAnalysis completed successfully!")
print("Saved: reports/product_performance_analysis.csv")
