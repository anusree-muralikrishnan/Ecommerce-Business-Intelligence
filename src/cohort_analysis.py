
import pandas as pd
from pathlib import Path

# Load cleaned sales data
df = pd.read_csv(
    "data/processed/cleaned_sales.csv",
    dtype={"Invoice": str},
    parse_dates=["InvoiceDate"],
    low_memory=False
)

# Keep only records with identified customers
df = df.dropna(subset=["Customer ID"]).copy()

# Identify invoice month and first purchase month
df["Invoice_Month"] = df["InvoiceDate"].dt.to_period("M")

df["Cohort_Month"] = (
    df.groupby("Customer ID")["Invoice_Month"]
    .transform("min")
)

# Calculate cohort index
invoice_year = df["Invoice_Month"].dt.year
invoice_month = df["Invoice_Month"].dt.month

cohort_year = df["Cohort_Month"].dt.year
cohort_month = df["Cohort_Month"].dt.month

df["Cohort_Index"] = (
    (invoice_year - cohort_year) * 12
    + (invoice_month - cohort_month)
    + 1
)

# Count unique customers in each cohort
cohort_data = (
    df.groupby(["Cohort_Month", "Cohort_Index"])["Customer ID"]
    .nunique()
    .reset_index()
)

# Create cohort customer count table
cohort_counts = cohort_data.pivot(
    index="Cohort_Month",
    columns="Cohort_Index",
    values="Customer ID"
)

# Calculate retention percentages
cohort_sizes = cohort_counts.iloc[:, 0]

retention = (
    cohort_counts.divide(cohort_sizes, axis=0) * 100
).round(2)

# Save results
Path("reports").mkdir(exist_ok=True)

cohort_counts.to_csv("reports/cohort_customer_counts.csv")
retention.to_csv("reports/cohort_retention_rates.csv")

# Display results
print("=" * 55)
print("CUSTOMER COHORT RETENTION ANALYSIS")
print("=" * 55)

print("\nCOHORT CUSTOMER COUNTS")
print(cohort_counts)

print("\nCOHORT RETENTION PERCENTAGES")
print(retention)

print("\nCohort analysis completed successfully!")
print("Files saved in the reports folder.")
