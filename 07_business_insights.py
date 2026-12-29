
from pathlib import Path
import pandas as pd
import numpy as np

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "outputs" / "insurance_cleaned.csv"

OUTPUT_DIR = BASE_DIR / "outputs" / "business_insights"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

REPORT_FILE = OUTPUT_DIR / "business_insights_report.txt"

# ==========================================
# 2. LOAD DATA
# ==========================================

print("=" * 65)
print("INSURANCE COST ANALYSIS - BUSINESS INSIGHTS")
print("=" * 65)

df = pd.read_csv(DATA_FILE)

print(f"\nDataset loaded successfully: {df.shape[0]} records")

# ==========================================
# 3. GENERAL BUSINESS METRICS
# ==========================================

total_customers = len(df)
average_charges = df["charges"].mean()
median_charges = df["charges"].median()
total_charges = df["charges"].sum()

average_age = df["age"].mean()
average_bmi = df["bmi"].mean()

smoker_count = (df["smoker"] == "yes").sum()
non_smoker_count = (df["smoker"] == "no").sum()

smoker_avg = df.loc[df["smoker"] == "yes", "charges"].mean()
non_smoker_avg = df.loc[df["smoker"] == "no", "charges"].mean()

smoking_difference = smoker_avg - non_smoker_avg
smoking_percentage = (
    smoking_difference / non_smoker_avg * 100
)

# ==========================================
# 4. CUSTOMER RISK SEGMENTATION
# ==========================================

# Segments are based on observed insurance charges.
# They are analytical cost segments, not clinical risk scores.

df["cost_segment"] = pd.cut(
    df["charges"],
    bins=[0, 10000, 20000, np.inf],
    labels=["Low Cost", "Medium Cost", "High Cost"],
    include_lowest=True
)

segment_summary = (
    df.groupby("cost_segment", observed=False)
    .agg(
        customers=("charges", "count"),
        average_charges=("charges", "mean"),
        total_charges=("charges", "sum")
    )
    .reset_index()
)

segment_summary["customer_percentage"] = (
    segment_summary["customers"] / total_customers * 100
)

segment_summary.to_csv(
    OUTPUT_DIR / "customer_cost_segments.csv",
    index=False
)

# ==========================================
# 5. HIGH-COST CUSTOMER ANALYSIS
# ==========================================

high_cost_threshold = df["charges"].quantile(0.90)

high_cost_customers = df[
    df["charges"] >= high_cost_threshold
].copy()

high_cost_customers.to_csv(
    OUTPUT_DIR / "high_cost_customers.csv",
    index=False
)

high_cost_smoker_percentage = (
    (high_cost_customers["smoker"] == "yes").mean() * 100
)

high_cost_average_age = high_cost_customers["age"].mean()
high_cost_average_bmi = high_cost_customers["bmi"].mean()

# ==========================================
# 6. AGE-BASED INSIGHTS
# ==========================================

age_summary = (
    df.groupby("age", observed=False)["charges"]
    .mean()
    .reset_index()
)

youngest_group = df[df["age"] <= 30]
older_group = df[df["age"] >= 50]

young_avg = youngest_group["charges"].mean()
older_avg = older_group["charges"].mean()

# ==========================================
# 7. BMI INSIGHTS
# ==========================================

bmi_correlation = df["bmi"].corr(df["charges"])

# ==========================================
# 8. REGIONAL INSIGHTS
# ==========================================

region_summary = (
    df.groupby("region")
    .agg(
        customers=("charges", "count"),
        average_charges=("charges", "mean")
    )
    .sort_values("average_charges", ascending=False)
)

highest_region = region_summary.index[0]
highest_region_charges = region_summary.iloc[0]["average_charges"]

lowest_region = region_summary.index[-1]
lowest_region_charges = region_summary.iloc[-1]["average_charges"]

region_summary.to_csv(
    OUTPUT_DIR / "regional_insights.csv"
)

# ==========================================
# 9. GENDER INSIGHTS
# ==========================================

gender_summary = (
    df.groupby("sex")["charges"]
    .agg(["count", "mean", "median"])
)

gender_summary.to_csv(
    OUTPUT_DIR / "gender_insights.csv"
)

# ==========================================
# 10. BUSINESS RECOMMENDATIONS
# ==========================================

recommendations = [
    (
        "Smoking-related cost analysis",
        "Smokers have substantially higher average charges. "
        "Consider wellness education and smoking-cessation support."
    ),
    (
        "Customer cost segmentation",
        "Use low, medium, and high cost segments to organize "
        "customer service and financial planning."
    ),
    (
        "High-cost customer review",
        "Review the highest-cost customer group to understand "
        "patterns and improve cost forecasting."
    ),
    (
        "Age-based financial planning",
        "Analyze age-related charge patterns when forecasting "
        "insurance costs and designing suitable products."
    ),
    (
        "Regional performance monitoring",
        "Investigate regional differences before making pricing "
        "or service decisions. Consider customer mix and other factors."
    ),
    (
        "BMI and charges",
        "BMI has a measurable association with charges in this dataset. "
        "Avoid using BMI alone to make individual pricing decisions."
    ),
]

# ==========================================
# 11. GENERATE BUSINESS REPORT
# ==========================================

report = []

report.append("=" * 65)
report.append("INSURANCE COST ANALYSIS")
report.append("BUSINESS INSIGHTS & RECOMMENDATIONS REPORT")
report.append("=" * 65)

report.append("\n1. GENERAL BUSINESS OVERVIEW")
report.append("-" * 65)
report.append(f"Total customers: {total_customers:,}")
report.append(f"Total recorded insurance charges: ${total_charges:,.2f}")
report.append(f"Average insurance charges: ${average_charges:,.2f}")
report.append(f"Median insurance charges: ${median_charges:,.2f}")
report.append(f"Average customer age: {average_age:.2f}")
report.append(f"Average customer BMI: {average_bmi:.2f}")

report.append("\n2. SMOKING IMPACT")
report.append("-" * 65)
report.append(f"Smokers: {smoker_count:,}")
report.append(f"Non-smokers: {non_smoker_count:,}")
report.append(f"Average smoker charges: ${smoker_avg:,.2f}")
report.append(f"Average non-smoker charges: ${non_smoker_avg:,.2f}")
report.append(f"Average charge difference: ${smoking_difference:,.2f}")
report.append(f"Percentage difference: {smoking_percentage:.2f}%")

report.append("\n3. CUSTOMER COST SEGMENTS")
report.append("-" * 65)

for _, row in segment_summary.iterrows():
    report.append(
        f"{row['cost_segment']}: "
        f"{int(row['customers']):,} customers | "
        f"{row['customer_percentage']:.2f}% | "
        f"Average charges: ${row['average_charges']:,.2f}"
    )

report.append("\n4. HIGH-COST CUSTOMER ANALYSIS")
report.append("-" * 65)
report.append(
    f"90th percentile charge threshold: ${high_cost_threshold:,.2f}"
)
report.append(
    f"Number of high-cost customers: {len(high_cost_customers):,}"
)
report.append(
    f"High-cost customers who smoke: "
    f"{high_cost_smoker_percentage:.2f}%"
)
report.append(
    f"Average age of high-cost customers: {high_cost_average_age:.2f}"
)
report.append(
    f"Average BMI of high-cost customers: {high_cost_average_bmi:.2f}"
)

report.append("\n5. AGE-BASED INSIGHTS")
report.append("-" * 65)
report.append(
    f"Average charges for customers aged 30 or below: ${young_avg:,.2f}"
)
report.append(
    f"Average charges for customers aged 50 or above: ${older_avg:,.2f}"
)

report.append("\n6. BMI INSIGHTS")
report.append("-" * 65)
report.append(
    f"Correlation between BMI and charges: {bmi_correlation:.4f}"
)

report.append("\n7. REGIONAL INSIGHTS")
report.append("-" * 65)
report.append(
    f"Highest average charge region: {highest_region} "
    f"(${highest_region_charges:,.2f})"
)
report.append(
    f"Lowest average charge region: {lowest_region} "
    f"(${lowest_region_charges:,.2f})"
)

for region, row in region_summary.iterrows():
    report.append(
        f"{region}: {int(row['customers'])} customers | "
        f"Average charges: ${row['average_charges']:,.2f}"
    )

report.append("\n8. GENDER INSIGHTS")
report.append("-" * 65)

for gender, row in gender_summary.iterrows():
    report.append(
        f"{gender}: {int(row['count'])} customers | "
        f"Average charges: ${row['mean']:,.2f}"
    )

report.append("\n9. BUSINESS RECOMMENDATIONS")
report.append("-" * 65)

for number, (heading, explanation) in enumerate(
    recommendations, start=1
):
    report.append(f"{number}. {heading}")
    report.append(f"   {explanation}")

report.append("\n10. ANALYSIS LIMITATIONS")
report.append("-" * 65)
report.append(
    "This dataset contains observational records. "
    "Associations do not establish causation."
)
report.append(
    "Cost segments are based on observed charges and are not "
    "medical or clinical risk classifications."
)
report.append(
    "Business recommendations should be reviewed alongside "
    "regulatory, ethical, and customer fairness requirements."
)

report.append("\n" + "=" * 65)
report.append("END OF BUSINESS INSIGHTS REPORT")
report.append("=" * 65)

# ==========================================
# 12. SAVE REPORT
# ==========================================

with open(REPORT_FILE, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

# ==========================================
# 13. DISPLAY RESULTS
# ==========================================

print("\nBUSINESS ANALYSIS COMPLETED SUCCESSFULLY!")

print(f"\nTotal customers: {total_customers:,}")
print(f"Average charges: ${average_charges:,.2f}")
print(f"Smoker average charges: ${smoker_avg:,.2f}")
print(f"Non-smoker average charges: ${non_smoker_avg:,.2f}")

print("\nCustomer Cost Segments:")
print(segment_summary.to_string(index=False))

print("\nHighest average charge region:", highest_region)
print("High-cost customer count:", len(high_cost_customers))

print("\nFiles saved in:")
print(OUTPUT_DIR)

print("\nReport saved:")
print(REPORT_FILE)
