
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load RFM customer segmentation results
df = pd.read_csv(
    "data/processed/rfm_customer_segments.csv"
)

# Count customers in each segment
segment_counts = (
    df["Customer_Segment"]
    .value_counts()
    .sort_values(ascending=True)
)

# Create reports folder
Path("reports").mkdir(exist_ok=True)

# Create horizontal bar chart
plt.figure(figsize=(11, 6))

bars = plt.barh(
    segment_counts.index,
    segment_counts.values
)

# Add customer counts to bars
for bar in bars:
    width = bar.get_width()

    plt.text(
        width + 10,
        bar.get_y() + bar.get_height() / 2,
        f"{int(width):,}",
        va="center"
    )

plt.title(
    "Customer Distribution by RFM Segment",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Customers")
plt.ylabel("Customer Segment")

plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()

# Save chart
plt.savefig(
    "reports/rfm_customer_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("RFM visualization created successfully!")
print("Saved: reports/rfm_customer_distribution.png")