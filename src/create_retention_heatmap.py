
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cohort retention data
retention = pd.read_csv(
    "reports/cohort_retention_rates.csv",
    index_col=0
)

# Convert values to numeric
retention = retention.apply(
    pd.to_numeric,
    errors="coerce"
)

# Convert percentages to fractions if stored as 0-100
if retention.max().max() > 1:
    retention = retention / 100

# Create reports folder
Path("reports").mkdir(exist_ok=True)

# Create heatmap
plt.figure(figsize=(16, 10))

sns.heatmap(
    retention,
    annot=True,
    fmt=".0%",
    cmap="YlGnBu",
    linewidths=0.5,
    mask=retention.isna(),
    cbar_kws={"label": "Customer Retention Rate"}
)

plt.title(
    "Customer Cohort Retention Analysis",
    fontsize=18,
    fontweight="bold",
    pad=20
)

plt.xlabel("Months Since First Purchase", fontsize=12)
plt.ylabel("Customer Acquisition Cohort", fontsize=12)

plt.tight_layout()

# Save heatmap
plt.savefig(
    "reports/customer_retention_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Customer retention heatmap created!")
print("Saved: reports/customer_retention_heatmap.png")
