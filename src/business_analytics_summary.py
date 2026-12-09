
import pandas as pd
from pathlib import Path

# Load cleaned sales data
df = pd.read_csv(
    "data/processed/cleaned_sales.csv",
    dtype={"Invoice": str},
    parse_dates=["InvoiceDate"],
    low_memory=False
)

# Load identified customer data
identified = df.dropna(subset=["Customer ID"])

# Calculate business metrics
summary = {
    "Metric": [
        "Total Sales Records",
        "Total Gross Revenue",
        "Total Units Sold",
        "Total Unique Orders",
        "Total Identified Customers",
        "Total Unique Products",
        "Total Countries",
        "Average Order Value",
        "Average Revenue Per Sales Record",
        "Average Units Per Sales Record"
    ],
    "Value": [
        len(df),
        round(df["Revenue"].sum(), 2),
        int(df["Quantity"].sum()),
        df["Invoice"].nunique(),
        identified["Customer ID"].nunique(),
        df["StockCode"].nunique(),
        df["Country"].nunique(),
        round(
            df.groupby("Invoice")["Revenue"].sum().mean(), 2
        ),
        round(df["Revenue"].mean(), 2),
        round(df["Quantity"].mean(), 2)
    ]
}

summary_df = pd.DataFrame(summary)

# Save summary
Path("reports").mkdir(exist_ok=True)

summary_df.to_csv(
    "reports/business_analytics_summary.csv",
    index=False
)

# Display summary
print("=" * 55)
print("EXECUTIVE BUSINESS ANALYTICS SUMMARY")
print("=" * 55)

print(summary_df.to_string(index=False))

print("\nSummary generated successfully!")
print("Saved: reports/business_analytics_summary.csv")
