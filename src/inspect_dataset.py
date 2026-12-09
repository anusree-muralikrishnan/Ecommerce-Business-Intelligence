import pandas as pd

# Dataset location
file_path = "data/raw/online_retail_II.xlsx"

print("Reading both worksheets...")

# Read both years
df_2009 = pd.read_excel(
    file_path,
    sheet_name="Year 2009-2010"
)

df_2010 = pd.read_excel(
    file_path,
    sheet_name="Year 2010-2011"
)

# Display individual dataset sizes
print("\n2009-2010 records:", len(df_2009))
print("2010-2011 records:", len(df_2010))

# Combine both worksheets
df = pd.concat(
    [df_2009, df_2010],
    ignore_index=True
)

print("\nCOMBINED DATASET")
print("--------------------")

print("Total records:", len(df))
print("Total columns:", len(df.columns))

# Display column information
print("\nCOLUMN INFORMATION")
print("--------------------")
print(df.info())

# Display sample records
print("\nFIRST 5 RECORDS")
print(df.head())

# Display last 5 records
print("\nLAST 5 RECORDS")
print(df.tail())

# Display column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())
