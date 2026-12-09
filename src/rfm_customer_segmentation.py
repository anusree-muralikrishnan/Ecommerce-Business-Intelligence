
import pandas as pd
from pathlib import Path

# Load cleaned sales data
df = pd.read_csv(
    "data/processed/cleaned_sales.csv",
    dtype={"Invoice": str},
    parse_dates=["InvoiceDate"],
    low_memory=False
)

# Reference date: one day after the latest transaction
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

# Calculate RFM metrics for each identified customer
rfm = df[df["Customer ID"].notna()].groupby("Customer ID").agg(
    Recency=("InvoiceDate", lambda x: (reference_date - x.max()).days),
    Frequency=("Invoice", "nunique"),
    Monetary=("Revenue", "sum")
).reset_index()

# Round monetary values
rfm["Monetary"] = rfm["Monetary"].round(2)

# Calculate RFM scores using quintiles
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Combined RFM score
rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str)
    + rfm["F_Score"].astype(str)
    + rfm["M_Score"].astype(str)
)

# Initial customer segmentation
def segment_customer(row):
    if row["R_Score"] >= 4 and row["F_Score"] >= 4 and row["M_Score"] >= 4:
        return "Champions"
    elif row["R_Score"] >= 3 and row["F_Score"] >= 4:
        return "Loyal Customers"
    elif row["R_Score"] >= 4 and row["F_Score"] <= 2:
        return "New / Potential Customers"
    elif row["R_Score"] <= 2 and row["F_Score"] >= 3:
        return "At Risk"
    elif row["R_Score"] <= 2 and row["F_Score"] <= 2:
        return "Lost / Hibernating"
    else:
        return "Potential Loyalists"

rfm["Customer_Segment"] = rfm.apply(segment_customer, axis=1)

# Save results
Path("data/processed").mkdir(exist_ok=True)

rfm.to_csv(
    "data/processed/rfm_customer_segments.csv",
    index=False
)

# Display summary
print("=" * 55)
print("RFM CUSTOMER SEGMENTATION REPORT")
print("=" * 55)

print("\nTotal identified customers:", len(rfm))

print("\nCUSTOMER SEGMENT DISTRIBUTION")
print("-" * 40)

print(
    rfm["Customer_Segment"]
    .value_counts()
)

print("\nAVERAGE RFM METRICS BY SEGMENT")
print("-" * 40)

print(
    rfm.groupby("Customer_Segment")[
        ["Recency", "Frequency", "Monetary"]
    ].mean().round(2)
)

print("\nRFM analysis completed successfully!")
print("Saved: data/processed/rfm_customer_segments.csv")
