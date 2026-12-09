
import pandas as pd

file_path = "data/raw/online_retail_II.xlsx"

# Load and combine both sheets
df1 = pd.read_excel(file_path, sheet_name="Year 2009-2010")
df2 = pd.read_excel(file_path, sheet_name="Year 2010-2011")

df = pd.concat([df1, df2], ignore_index=True)

# 1. Inspect cancelled invoices
print("\n--- CANCELLED INVOICES ---")
print(
    df[df["Invoice"].astype(str).str.startswith("C")]
    [["Invoice", "StockCode", "Quantity", "Price"]]
    .head(10)
)

# 2. Inspect negative quantities (returns)
print("\n--- NEGATIVE QUANTITIES ---")
print(
    df[df["Quantity"] < 0]
    [["Invoice", "StockCode", "Quantity", "Price"]]
    .head(10)
)

# 3. Inspect zero or negative prices
print("\n--- ZERO OR NEGATIVE PRICES ---")
print(
    df[df["Price"] <= 0]
    [["Invoice", "StockCode", "Quantity", "Price"]]
    .head(10)
)

# 4. Inspect missing customer IDs
print("\n--- MISSING CUSTOMER IDs ---")
print(
    df[df["Customer ID"].isnull()]
    [["Invoice", "StockCode", "Quantity", "Price", "Country"]]
    .head(10)
)

# 5. Inspect exact duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(
    df[df.duplicated(keep=False)]
    .head(10)
)

print("\nInvestigation completed.")
