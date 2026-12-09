
import pandas as pd

file_path = "data/raw/online_retail_II.xlsx"

# Read the Excel workbook
excel_file = pd.ExcelFile(file_path)

print("Dataset loaded successfully!")
print("\nAvailable sheets:")

for sheet in excel_file.sheet_names:
    print("-", sheet)

# Read the first worksheet
df = pd.read_excel(file_path, sheet_name=0)

print("\nDataset shape:", df.shape)

print("\nFirst 5 records:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())
