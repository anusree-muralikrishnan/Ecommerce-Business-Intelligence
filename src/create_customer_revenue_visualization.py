
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load customer revenue analysis
df = pd.read_csv(
    "reports/customer_revenue_contribution.csv"
)

# Sort customers by revenue
df = df.sort_values(
    by="Total_Revenue",
    ascending=False
)

# Select top 20 customers
top_customers = df.head(20).copy()

# Create reports folder
Path("reports").mkdir(exist_ok=True)

# Create chart
plt.figure(figsize=(12, 7))

plt.barh(
    top_customers["Customer ID"].astype(str).iloc[::-1],
    top_customers["Total_Revenue"].iloc[::-1]
)

plt.title(
    "Top 20 Customers by Revenue",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Total Revenue (£)")
plt.ylabel("Customer ID")

plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()

# Save chart
plt.savefig(
    "reports/top_20_customer_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Customer revenue visualization created!")
print("Saved: reports/top_20_customer_revenue.png")
