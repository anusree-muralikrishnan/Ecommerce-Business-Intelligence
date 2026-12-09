
import pandas as pd
from pathlib import Path

# Load cleaned sales data
df = pd.read_csv(
    "data/processed/cleaned_sales.csv",
    dtype={"Invoice": str},
    parse_dates=["InvoiceDate"],
    low_memory=False
)

# Analyse country performance
country_analysis = (
    df.groupby("Country")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Total_Orders=("Invoice", "nunique"),
        Total_Units=("Quantity", "sum"),
        Unique_Customers=("Customer ID", "nunique")
    )
    .reset_index()
)

# Calculate revenue per order
country_analysis["Revenue_Per_Order"] = (
    country_analysis["Total_Revenue"]
    / country_analysis["Total_Orders"]
)

# Round monetary values
country_analysis[
    ["Total_Revenue", "Revenue_Per_Order"]
] = country_analysis[
    ["Total_Revenue", "Revenue_Per_Order"]
].round(2)

# Sort countries by revenue
country_analysis = country_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

# Save report
Path("reports").mkdir(exist_ok=True)

country_analysis.to_csv(
    "reports/country_performance_analysis.csv",
    index=False
)

# Display results
print("=" * 55)
print("COUNTRY-WISE BUSINESS PERFORMANCE")
print("=" * 55)

print("\nNumber of countries:",
      country_analysis["Country"].nunique())

print("\nTOP 10 COUNTRIES BY REVENUE")

print(
    country_analysis.head(10).to_string(index=False)
)

print("\nAnalysis completed successfully!")
print("Saved: reports/country_performance_analysis.csv")
