
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned sales data
df = pd.read_csv(
    "data/processed/cleaned_sales.csv",
    dtype={"Invoice": str},
    parse_dates=["InvoiceDate"],
    low_memory=False
)

# Create reports folder if it doesn't exist
Path("reports").mkdir(exist_ok=True)

# --------------------------------
# 1. MONTHLY REVENUE TREND
# --------------------------------

df["Sales_Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_revenue = (
    df.groupby("Sales_Month")["Revenue"]
    .sum()
)

plt.figure(figsize=(13, 6))

plt.plot(
    monthly_revenue.index.astype(str),
    monthly_revenue.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Revenue Trend", fontsize=16)
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=60)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("reports/monthly_revenue_trend.png", dpi=300)
plt.close()

# --------------------------------
# 2. TOP 10 COUNTRIES BY REVENUE
# --------------------------------

country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(11, 6))

plt.barh(
    country_revenue.index,
    country_revenue.values
)

plt.title("Top 10 Countries by Revenue", fontsize=16)
plt.xlabel("Revenue (£)")
plt.ylabel("Country")
plt.tight_layout()

plt.savefig("reports/top_10_countries.png", dpi=300)
plt.close()

print("VISUALISATIONS CREATED SUCCESSFULLY!")
print("1. reports/monthly_revenue_trend.png")
print("2. reports/top_10_countries.png")
