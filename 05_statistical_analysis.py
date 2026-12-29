
import pandas as pd
import numpy as np
from scipy import stats
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "outputs" / "insurance_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "outputs" / "statistical_results"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

print("=" * 60)
print("INSURANCE COST ANALYSIS - STATISTICAL ANALYSIS")
print("=" * 60)

# 1. Correlation Analysis
print("\n1. CORRELATION ANALYSIS")

correlation = df[["age", "bmi", "children", "charges"]].corr()

print(correlation)

correlation.to_csv(OUTPUT_DIR / "correlation_matrix.csv")

# 2. Smoking Impact Analysis
print("\n2. SMOKING IMPACT ANALYSIS")

smokers = df[df["smoker"] == "yes"]["charges"]
non_smokers = df[df["smoker"] == "no"]["charges"]

smoker_mean = smokers.mean()
non_smoker_mean = non_smokers.mean()

difference = smoker_mean - non_smoker_mean
percentage_difference = (difference / non_smoker_mean) * 100

print("Average smoker charges:", round(smoker_mean, 2))
print("Average non-smoker charges:", round(non_smoker_mean, 2))
print("Difference:", round(difference, 2))
print("Percentage difference:", round(percentage_difference, 2), "%")

# Welch's independent samples t-test
t_stat, p_value = stats.ttest_ind(
    smokers,
    non_smokers,
    equal_var=False
)

print("T-statistic:", round(t_stat, 4))
print("P-value:", p_value)

# 3. Age Group Analysis
print("\n3. AGE GROUP ANALYSIS")

df["age_group"] = pd.cut(
    df["age"],
    bins=[17, 25, 35, 45, 55, 65],
    labels=["18-25", "26-35", "36-45", "46-55", "56-64"]
)

age_analysis = df.groupby(
    "age_group",
    observed=True
)["charges"].agg(["count", "mean", "median"])

print(age_analysis)

age_analysis.to_csv(OUTPUT_DIR / "age_group_analysis.csv")

# 4. BMI Category Analysis
print("\n4. BMI CATEGORY ANALYSIS")

df["bmi_category"] = pd.cut(
    df["bmi"],
    bins=[0, 18.5, 25, 30, float("inf")],
    labels=["Underweight", "Normal", "Overweight", "Obese"]
)

bmi_analysis = df.groupby(
    "bmi_category",
    observed=True
)["charges"].agg(["count", "mean", "median"])

print(bmi_analysis)

bmi_analysis.to_csv(OUTPUT_DIR / "bmi_category_analysis.csv")

# 5. BMI Correlation Significance
print("\n5. BMI CORRELATION SIGNIFICANCE")

bmi_corr, bmi_p = stats.pearsonr(
    df["bmi"],
    df["charges"]
)

print("BMI correlation:", round(bmi_corr, 4))
print("P-value:", bmi_p)

# 6. Age Correlation Significance
print("\n6. AGE CORRELATION SIGNIFICANCE")

age_corr, age_p = stats.pearsonr(
    df["age"],
    df["charges"]
)

print("Age correlation:", round(age_corr, 4))
print("P-value:", age_p)

# 7. Confidence Interval for Smoking Difference
print("\n7. 95% CONFIDENCE INTERVAL")

se = np.sqrt(
    smokers.var(ddof=1) / len(smokers)
    + non_smokers.var(ddof=1) / len(non_smokers)
)

df_welch = (
    (smokers.var(ddof=1) / len(smokers)
     + non_smokers.var(ddof=1) / len(non_smokers)) ** 2
    /
    (
        (smokers.var(ddof=1) / len(smokers)) ** 2
        / (len(smokers) - 1)
        +
        (non_smokers.var(ddof=1) / len(non_smokers)) ** 2
        / (len(non_smokers) - 1)
    )
)

critical_value = stats.t.ppf(0.975, df_welch)

lower = difference - critical_value * se
upper = difference + critical_value * se

print("Lower limit:", round(lower, 2))
print("Upper limit:", round(upper, 2))

# 8. Save statistical summary
summary = pd.DataFrame({
    "Metric": [
        "Average smoker charges",
        "Average non-smoker charges",
        "Smoking charges difference",
        "Smoking percentage difference",
        "Smoking t-statistic",
        "Smoking p-value",
        "BMI correlation",
        "BMI p-value",
        "Age correlation",
        "Age p-value",
        "Smoking difference CI lower",
        "Smoking difference CI upper"
    ],
    "Value": [
        smoker_mean,
        non_smoker_mean,
        difference,
        percentage_difference,
        t_stat,
        p_value,
        bmi_corr,
        bmi_p,
        age_corr,
        age_p,
        lower,
        upper
    ]
})

summary.to_csv(
    OUTPUT_DIR / "statistical_summary.csv",
    index=False
)

print("\n" + "=" * 60)
print("STATISTICAL ANALYSIS COMPLETED SUCCESSFULLY!")
print("Results saved in:", OUTPUT_DIR)
print("=" * 60)
