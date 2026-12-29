
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "outputs" / "insurance_cleaned.csv"

OUTPUT_DIR = BASE_DIR / "outputs" / "advanced_visualizations"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

print("=" * 60)
print("INSURANCE COST ANALYSIS")
print("ADVANCED DATA VISUALIZATION")
print("=" * 60)


# ==========================================
# 2. PROFESSIONAL COLOR THEME
# ==========================================

NAVY = "#101A2B"
SECONDARY = "#17263D"
GOLD = "#D6B56D"
IVORY = "#F4F0E6"
MUTED = "#AAB5C5"
TEAL = "#65C3B0"
PURPLE = "#B6A0E8"
BLUE = "#7FA6E8"

sns.set_theme(style="darkgrid")

plt.rcParams.update({
    "figure.facecolor": NAVY,
    "axes.facecolor": SECONDARY,
    "axes.edgecolor": MUTED,
    "axes.labelcolor": IVORY,
    "text.color": IVORY,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.titlecolor": GOLD,
    "grid.color": "#34445A",
    "grid.alpha": 0.35,
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 15,
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
    "savefig.facecolor": NAVY,
    "savefig.dpi": 300
})


# ==========================================
# 3. HELPER FUNCTION
# ==========================================

def save_chart(filename):
    plt.tight_layout()
    plt.savefig(
        OUTPUT_DIR / filename,
        dpi=300,
        bbox_inches="tight",
        facecolor=NAVY
    )
    plt.close()
    print(f"Saved: {filename}")


# ==========================================
# 4. CHART 01: INSURANCE CHARGES DISTRIBUTION
# ==========================================

plt.figure(figsize=(11, 6))

sns.histplot(
    data=df,
    x="charges",
    bins=35,
    kde=True,
    color=GOLD,
    edgecolor=NAVY
)

plt.title("Insurance Charges Distribution", pad=18)
plt.xlabel("Insurance Charges ($)")
plt.ylabel("Number of Customers")

save_chart("01_charges_distribution.png")


# ==========================================
# 5. CHART 02: SMOKING IMPACT
# ==========================================

smoker_data = (
    df.groupby("smoker")["charges"]
    .mean()
    .reindex(["no", "yes"])
)

plt.figure(figsize=(9, 6))

bars = plt.bar(
    ["Non-Smokers", "Smokers"],
    smoker_data.values,
    color=[TEAL, GOLD],
    width=0.55
)

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"${height:,.0f}",
        ha="center",
        va="bottom",
        color=IVORY,
        fontsize=11
    )

plt.title("Average Insurance Charges by Smoking Status", pad=18)
plt.ylabel("Average Charges ($)")

save_chart("02_smoking_impact.png")


# ==========================================
# 6. CHART 03: AGE VS CHARGES
# ==========================================

plt.figure(figsize=(11, 6))

sns.scatterplot(
    data=df,
    x="age",
    y="charges",
    hue="smoker",
    palette={"yes": GOLD, "no": TEAL},
    alpha=0.75,
    s=55
)

plt.title("Age vs Insurance Charges", pad=18)
plt.xlabel("Age (Years)")
plt.ylabel("Insurance Charges ($)")
plt.legend(title="Smoking Status")

save_chart("03_age_vs_charges.png")


# ==========================================
# 7. CHART 04: BMI VS CHARGES
# ==========================================

plt.figure(figsize=(11, 6))

sns.scatterplot(
    data=df,
    x="bmi",
    y="charges",
    hue="smoker",
    palette={"yes": GOLD, "no": PURPLE},
    alpha=0.75,
    s=55
)

plt.title("BMI vs Insurance Charges", pad=18)
plt.xlabel("BMI")
plt.ylabel("Insurance Charges ($)")
plt.legend(title="Smoking Status")

save_chart("04_bmi_vs_charges.png")


# ==========================================
# 8. CHART 05: REGIONAL COMPARISON
# ==========================================

region_data = (
    df.groupby("region")["charges"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

bars = plt.bar(
    region_data.index,
    region_data.values,
    color=[GOLD, TEAL, BLUE, PURPLE],
    width=0.6
)

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"${height:,.0f}",
        ha="center",
        va="bottom",
        color=IVORY,
        fontsize=10
    )

plt.title("Average Insurance Charges by Region", pad=18)
plt.xlabel("Region")
plt.ylabel("Average Charges ($)")

save_chart("05_regional_comparison.png")


# ==========================================
# 9. CHART 06: CHILDREN VS CHARGES
# ==========================================

children_data = (
    df.groupby("children")["charges"]
    .mean()
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=children_data.index,
    y=children_data.values,
    color=GOLD
)

plt.title("Average Insurance Charges by Number of Children", pad=18)
plt.xlabel("Number of Children")
plt.ylabel("Average Charges ($)")

save_chart("06_children_vs_charges.png")


# ==========================================
# 10. CHART 07: CORRELATION HEATMAP
# ==========================================

plt.figure(figsize=(10, 7))

correlation = df[
    ["age", "bmi", "children", "charges"]
].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap=sns.color_palette(
        [NAVY, SECONDARY, TEAL, GOLD],
        as_cmap=True
    ),
    fmt=".2f",
    linewidths=1,
    linecolor=NAVY,
    square=True
)

plt.title("Insurance Data Correlation Heatmap", pad=18)

save_chart("07_correlation_heatmap.png")


# ==========================================
# 11. CHART 08: CHARGES BY AGE GROUP
# ==========================================

df["age_group"] = pd.cut(
    df["age"],
    bins=[17, 25, 35, 45, 55, 65],
    labels=["18-25", "26-35", "36-45", "46-55", "56-64"]
)

age_data = df.groupby(
    "age_group",
    observed=True
)["charges"].mean()

plt.figure(figsize=(10, 6))

plt.plot(
    age_data.index.astype(str),
    age_data.values,
    color=GOLD,
    marker="o",
    markersize=9,
    linewidth=2.5
)

plt.fill_between(
    range(len(age_data)),
    age_data.values,
    color=GOLD,
    alpha=0.12
)

plt.title("Average Insurance Charges Across Age Groups", pad=18)
plt.xlabel("Age Group")
plt.ylabel("Average Charges ($)")

save_chart("08_age_group_analysis.png")


# ==========================================
# 12. CHART 09: BMI CATEGORY ANALYSIS
# ==========================================

df["bmi_category"] = pd.cut(
    df["bmi"],
    bins=[0, 18.5, 25, 30, float("inf")],
    labels=["Underweight", "Normal", "Overweight", "Obese"]
)

bmi_data = df.groupby(
    "bmi_category",
    observed=True
)["charges"].mean()

plt.figure(figsize=(10, 6))

bars = plt.bar(
    bmi_data.index.astype(str),
    bmi_data.values,
    color=[PURPLE, TEAL, BLUE, GOLD]
)

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"${height:,.0f}",
        ha="center",
        va="bottom",
        color=IVORY,
        fontsize=10
    )

plt.title("Average Insurance Charges by BMI Category", pad=18)
plt.xlabel("BMI Category")
plt.ylabel("Average Charges ($)")

save_chart("09_bmi_category_analysis.png")


# ==========================================
# 13. FINAL SUMMARY
# ==========================================

print("\n" + "=" * 60)
print("ADVANCED VISUALIZATION COMPLETED SUCCESSFULLY!")
print("=" * 60)

print("Total records analyzed:", len(df))
print("Total charts generated: 9")
print("Output folder:", OUTPUT_DIR)

print("\nAll charts saved successfully.")
