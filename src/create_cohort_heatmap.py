
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cohort retention data
retention = pd.read_csv(
    "reports/cohort_retention_rates.csv",
    index_col=0
)

# Convert cohort labels to strings
retention.index = retention.index.astype(str)

# Create output folder
Path("reports").mkdir(exist_ok=True)

# Create heatmap
plt.figure(figsize=(18, 10))

sns.heatmap(
    retention,
    annot=True,
    fmt=".1f",
    cmap="Blues",
    vmin=0,
    vmax=100,
    mask=retention.isna(),
    linewidths=0.5,
    cbar_kws={"label": "Retention Rate (%)"}
)

plt.title(
    "Customer Cohort Retention Analysis",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Months Since First Purchase", fontsize=12)
plt.ylabel("First Purchase Cohort", fontsize=12)

plt.tight_layout()

plt.savefig(
    "reports/cohort_retention_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Cohort retention heatmap created successfully!")
