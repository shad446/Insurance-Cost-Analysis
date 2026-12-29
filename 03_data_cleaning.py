
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "insurance.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load original dataset
df = pd.read_csv(DATA_PATH)

print("========== BEFORE CLEANING ==========")
print("Rows:", len(df))
print("Duplicates:", df.duplicated().sum())
print("Missing values:", df.isnull().sum().sum())

# Remove duplicate records
df_cleaned = df.drop_duplicates().copy()

# Remove unnecessary spaces from text columns
for column in df_cleaned.select_dtypes(include="object").columns:
    df_cleaned[column] = df_cleaned[column].str.strip()

# Check missing values
print("\n========== AFTER CLEANING ==========")
print("Rows:", len(df_cleaned))
print("Duplicates:", df_cleaned.duplicated().sum())
print("Missing values:", df_cleaned.isnull().sum().sum())

# Save cleaned dataset
output_path = OUTPUT_DIR / "insurance_cleaned.csv"
df_cleaned.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File location:", output_path)
