
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load country performance report
df = pd.read_csv(
    "reports/country_performance_analysis.csv"
)

# Select top 10 countries by revenue
top_countries = df.sort_values(
    by="Total_Revenue",
    ascending=False
).head(10)

# Sort for horizontal chart
top_countries = top_countries.sort_values(
    by="Total_Revenue",
    ascending=True
)

# Create reports folder
Path("reports").mkdir(exist_ok=True)

# Create chart
plt.figure(figsize=(12, 7))

bars = plt.barh(
    top_countries["Country"],
    top_countries["Total_Revenue"]
)

# Add revenue labels
for bar in bars:
    width = bar.get_width()

    plt.text(
        width + 10000,
        bar.get_y() + bar.get_height() / 2,
        f"£{width:,.0f}",
        va="center",
        fontsize=9
    )

plt.title(
    "Top 10 Countries by Revenue",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Total Revenue (£)")
plt.ylabel("Country")

plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()

# Save chart without opening a display window
plt.savefig(
    "reports/top_10_country_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Country revenue visualization created!")
print("Saved: reports/top_10_country_revenue.png")
