
import pandas as pd
from pathlib import Path

# Load cleaned sales data
df = pd.read_csv(
    "data/processed/cleaned_sales.csv",
    dtype={"Invoice": str},
    low_memory=False
)

# Keep identified customers
df = df.dropna(subset=["Customer ID"]).copy()

# Calculate revenue per customer
customer_revenue = (
    df.groupby("Customer ID")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Total_Orders=("Invoice", "nunique")
    )
    .reset_index()
)

# Calculate total identified-customer revenue
total_revenue = customer_revenue["Total_Revenue"].sum()

# Calculate contribution percentage
customer_revenue["Revenue_Contribution_Percent"] = (
    customer_revenue["Total_Revenue"] / total_revenue
) * 100

# Sort by revenue
customer_revenue = customer_revenue.sort_values(
    by="Total_Revenue",
    ascending=False
)

# Calculate cumulative contribution
customer_revenue["Cumulative_Revenue_Percent"] = (
    customer_revenue["Revenue_Contribution_Percent"].cumsum()
)

# Round values
customer_revenue[
    ["Total_Revenue", "Revenue_Contribution_Percent",
     "Cumulative_Revenue_Percent"]
] = customer_revenue[
    ["Total_Revenue", "Revenue_Contribution_Percent",
     "Cumulative_Revenue_Percent"]
].round(2)

# Save report
Path("reports").mkdir(exist_ok=True)

customer_revenue.to_csv(
    "reports/customer_revenue_contribution.csv",
    index=False
)

# Display summary
print("=" * 55)
print("CUSTOMER REVENUE CONTRIBUTION ANALYSIS")
print("=" * 55)

print("\nTotal identified customers:",
      customer_revenue["Customer ID"].nunique())

print("\nTotal identified-customer revenue:",
      round(total_revenue, 2))

print("\nTOP 10 CUSTOMERS")

print(customer_revenue.head(10).to_string(index=False))

print("\nRevenue contributed by top 10 customers:",
      customer_revenue.head(10)["Revenue_Contribution_Percent"].sum(), "%")

print("\nAnalysis completed successfully!")
print("Saved: reports/customer_revenue_contribution.csv")
