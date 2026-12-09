
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load product performance report
df = pd.read_csv(
    "reports/product_performance_analysis.csv"
)

# Select top 15 products by revenue
top_products = df.sort_values(
    by="Total_Revenue",
    ascending=False
).head(15).copy()

# Create readable product labels
top_products["Product_Label"] = (
    top_products["StockCode"].astype(str)
    + " - "
    + top_products["Description"].fillna("Unknown").astype(str).str[:30]
)

# Sort for horizontal chart
top_products = top_products.sort_values(
    by="Total_Revenue",
    ascending=True
)

# Create reports folder
Path("reports").mkdir(exist_ok=True)

# Create chart
plt.figure(figsize=(13, 8))

bars = plt.barh(
    top_products["Product_Label"],
    top_products["Total_Revenue"]
)

# Add revenue labels
for bar in bars:
    width = bar.get_width()

    plt.text(
        width,
        bar.get_y() + bar.get_height() / 2,
        f" £{width:,.0f}",
        va="center",
        fontsize=8
    )

plt.title(
    "Top 15 Products by Revenue",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Total Revenue (£)")
plt.ylabel("Product")

plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()

# Save chart
plt.savefig(
    "reports/top_15_product_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Product revenue visualization created!")
print("Saved: reports/top_15_product_revenue.png")
