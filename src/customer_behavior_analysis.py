
import pandas as pd
from pathlib import Path

# Load cleaned sales data
df = pd.read_csv(
    "data/processed/cleaned_sales.csv",
    dtype={"Invoice": str},
    parse_dates=["InvoiceDate"],
    low_memory=False
)

# Keep customers with identified Customer IDs
df = df.dropna(subset=["Customer ID"]).copy()

# Group transactions by customer
customer_analysis = (
    df.groupby("Customer ID")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Total_Orders=("Invoice", "nunique"),
        Total_Units=("Quantity", "sum"),
        First_Purchase=("InvoiceDate", "min"),
        Last_Purchase=("InvoiceDate", "max")
    )
    .reset_index()
)

# Calculate average order value
customer_analysis["Average_Order_Value"] = (
    customer_analysis["Total_Revenue"]
    / customer_analysis["Total_Orders"]
)

# Calculate customer activity period
customer_analysis["Customer_Lifetime_Days"] = (
    customer_analysis["Last_Purchase"]
    - customer_analysis["First_Purchase"]
).dt.days

# Sort customers by revenue
customer_analysis = customer_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

# Round monetary values
customer_analysis[
    ["Total_Revenue", "Average_Order_Value"]
] = customer_analysis[
    ["Total_Revenue", "Average_Order_Value"]
].round(2)

# Save results
Path("reports").mkdir(exist_ok=True)

customer_analysis.to_csv(
    "reports/customer_behavior_analysis.csv",
    index=False
)

# Display summary
print("=" * 55)
print("CUSTOMER PURCHASING BEHAVIOUR ANALYSIS")
print("=" * 55)

print("\nTotal identified customers:",
      customer_analysis["Customer ID"].nunique())

print("\nTotal customer revenue:",
      round(customer_analysis["Total_Revenue"].sum(), 2))

print("\nAverage customer revenue:",
      round(customer_analysis["Total_Revenue"].mean(), 2))

print("\nAverage orders per customer:",
      round(customer_analysis["Total_Orders"].mean(), 2))

print("\nTOP 10 CUSTOMERS")
print(
    customer_analysis.head(10).to_string(index=False)
)

print("\nAnalysis completed successfully!")
print("Saved: reports/customer_behavior_analysis.csv")
