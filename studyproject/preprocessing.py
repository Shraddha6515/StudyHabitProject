import pandas as pd
from pathlib import Path

# Excel file location
data_folder = Path("data")

# Find Excel file
excel_files = list(data_folder.glob("*.xlsx"))

if not excel_files:
    print("Excel file not found in the data folder.")
else:
    file_path = excel_files[0]

    # Load dataset
    df = pd.read_excel(file_path)

    print("Dataset loaded successfully!")
    print("Dataset Shape:", df.shape)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nColumn Names:")
    print(df.columns.tolist())