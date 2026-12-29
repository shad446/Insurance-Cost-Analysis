
import pandas as pd

# Load original dataset
df = pd.read_csv("data/insurance.csv")

# 1. Check duplicate records
print("\n========== DUPLICATE RECORDS ==========")

duplicates = df[df.duplicated(keep=False)]
print(duplicates)

print("\nTotal duplicate rows:", df.duplicated().sum())

# 2. Check categorical values
print("\n========== UNIQUE VALUES ==========")

categorical_columns = ["sex", "smoker", "region"]

for column in categorical_columns:
    print(f"\n{column.upper()}")
    print("Unique values:", df[column].unique())
    print(df[column].value_counts())

# 3. Check numerical ranges
print("\n========== NUMERICAL RANGES ==========")

numerical_columns = ["age", "bmi", "children", "charges"]

for column in numerical_columns:
    print(f"\n{column.upper()}")
    print("Minimum:", df[column].min())
    print("Maximum:", df[column].max())

# 4. Check dataset shape
print("\n========== DATASET SUMMARY ==========")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\nDATA QUALITY CHECK COMPLETE!")
