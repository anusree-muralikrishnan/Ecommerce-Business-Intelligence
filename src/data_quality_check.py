
import pandas as pd

file_path = "data/raw/online_retail_II.xlsx"

# Load both worksheets
df1 = pd.read_excel(file_path, sheet_name="Year 2009-2010")
df2 = pd.read_excel(file_path, sheet_name="Year 2010-2011")

# Combine both years
df = pd.concat([df1, df2], ignore_index=True)

print("\n========== DATA QUALITY REPORT ==========")

# 1. Dataset dimensions
print("\n1. DATASET SIZE")
print("Rows:", len(df))
print("Columns:", len(df.columns))

# 2. Missing values
print("\n2. MISSING VALUES")
print(df.isnull().sum())

# 3. Duplicate records
print("\n3. DUPLICATE RECORDS")
print("Total duplicates:", df.duplicated().sum())

# 4. Negative quantities
print("\n4. NEGATIVE QUANTITIES")
print("Records:", (df["Quantity"] < 0).sum())

# 5. Zero quantities
print("\n5. ZERO QUANTITIES")
print("Records:", (df["Quantity"] == 0).sum())

# 6. Invalid or zero prices
print("\n6. ZERO OR NEGATIVE PRICES")
print("Records:", (df["Price"] <= 0).sum())

# 7. Cancelled invoices
print("\n7. CANCELLED INVOICES")
cancelled = df["Invoice"].astype(str).str.startswith("C")
print("Cancelled invoice records:", cancelled.sum())
print("Unique cancelled invoices:", df.loc[cancelled, "Invoice"].nunique())

# 8. Date range
print("\n8. TRANSACTION DATE RANGE")
print("First date:", df["InvoiceDate"].min())
print("Last date:", df["InvoiceDate"].max())

# 9. Unique customers and products
print("\n9. UNIQUE COUNTS")
print("Unique customers:", df["Customer ID"].nunique())
print("Unique products:", df["StockCode"].nunique())
print("Unique countries:", df["Country"].nunique())

print("\n========== REPORT COMPLETED ==========")



# 10. Export data quality summary

quality_report = pd.DataFrame({
    "Check": [
        "Total Records",
        "Missing Descriptions",
        "Missing Customer IDs",
        "Duplicate Records",
        "Negative Quantities",
        "Zero Quantities",
        "Zero or Negative Prices",
        "Cancelled Invoice Records",
        "Unique Cancelled Invoices",
        "Unique Customers",
        "Unique Products",
        "Unique Countries"
    ],

    "Count": [
        len(df),
        df["Description"].isnull().sum(),
        df["Customer ID"].isnull().sum(),
        df.duplicated().sum(),
        (df["Quantity"] < 0).sum(),
        (df["Quantity"] == 0).sum(),
        (df["Price"] <= 0).sum(),
        df["Invoice"].astype(str).str.startswith("C").sum(),
        df.loc[
            df["Invoice"].astype(str).str.startswith("C"),
            "Invoice"
        ].nunique(),
        df["Customer ID"].nunique(),
        df["StockCode"].nunique(),
        df["Country"].nunique()
    ]
})

# Calculate percentage of total records
quality_report["Percentage"] = (
    quality_report["Count"] / len(df) * 100
).round(2)

# Save report
quality_report.to_csv(
    "reports/data_quality_summary.csv",
    index=False
)

print("\nData quality report saved successfully!")
print("Location: reports/data_quality_summary.csv")
