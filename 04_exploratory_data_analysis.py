
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "outputs" / "insurance_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "outputs" / "eda_charts"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

sns.set_theme(style="whitegrid")

print("========== DATASET OVERVIEW ==========")
print(df.head())
print("\nShape:", df.shape)

print("\n========== NUMERICAL ANALYSIS ==========")
print(df.describe())

print("\n========== CATEGORICAL ANALYSIS ==========")

for col in ["sex", "smoker", "region"]:
    print(f"\n{col.upper()} DISTRIBUTION")
    print(df[col].value_counts())

print("\n========== BUSINESS INSIGHTS ==========")

print("\nAverage Insurance Charges:")
print(df["charges"].mean())

print("\nAverage Charges by Smoker:")
print(df.groupby("smoker")["charges"].mean())

print("\nAverage Charges by Sex:")
print(df.groupby("sex")["charges"].mean())

print("\nAverage Charges by Region:")
print(df.groupby("region")["charges"].mean())

print("\nAverage Charges by Number of Children:")
print(df.groupby("children")["charges"].mean())

print("\nCorrelation with Insurance Charges:")
print(df.corr(numeric_only=True)["charges"].sort_values(ascending=False))


# 1. Insurance Charges Distribution
plt.figure(figsize=(9, 5))
sns.histplot(df["charges"], kde=True)
plt.title("Distribution of Insurance Charges")
plt.xlabel("Insurance Charges")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "01_charges_distribution.png")
plt.close()


# 2. Charges by Smoking Status
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="smoker", y="charges")
plt.title("Insurance Charges by Smoking Status")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "02_smoker_charges.png")
plt.close()


# 3. Age vs Charges
plt.figure(figsize=(9, 5))
sns.scatterplot(data=df, x="age", y="charges", hue="smoker")
plt.title("Age vs Insurance Charges")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "03_age_vs_charges.png")
plt.close()


# 4. BMI vs Charges
plt.figure(figsize=(9, 5))
sns.scatterplot(data=df, x="bmi", y="charges", hue="smoker")
plt.title("BMI vs Insurance Charges")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "04_bmi_vs_charges.png")
plt.close()


# 5. Charges by Region
plt.figure(figsize=(9, 5))
sns.barplot(data=df, x="region", y="charges", errorbar=None)
plt.title("Average Insurance Charges by Region")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "05_region_charges.png")
plt.close()


# 6. Correlation Heatmap
plt.figure(figsize=(9, 6))
sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap="YlGnBu",
    fmt=".2f"
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "06_correlation_heatmap.png")
plt.close()


print("\nEDA COMPLETED SUCCESSFULLY!")
print("Charts saved in:", OUTPUT_DIR)
