
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import f_oneway
from sklearn.datasets import load_iris

# --------------------------------
# 1. Load Dataset
# --------------------------------

print("EXPLORATORY STATISTICS INFERENCE")
print("=" * 45)

iris = load_iris()

df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

df["species"] = pd.Categorical.from_codes(
    iris.target,
    iris.target_names
)

print("\nDataset loaded successfully!")
print("\nFirst five records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# --------------------------------
# 2. Scatter Plot Analysis
# --------------------------------

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="sepal length (cm)",
    y="petal length (cm)",
    hue="species",
    s=65
)

plt.title("Scatter Plot: Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig("scatter_plot.png")
plt.show()

print("\nScatter plot saved successfully!")

# --------------------------------
# 3. Boxplot Analysis
# --------------------------------

plt.figure(figsize=(9, 5))

sns.boxplot(
    data=df,
    x="species",
    y="petal length (cm)"
)

plt.title("Boxplot of Petal Length by Species")
plt.xlabel("Flower Species")
plt.ylabel("Petal Length (cm)")
plt.tight_layout()

plt.savefig("boxplot.png")
plt.show()

print("\nBoxplot saved successfully!")

# --------------------------------
# 4. Skewness Analysis
# --------------------------------

print("\nSKEWNESS ANALYSIS")
print("-" * 35)

numeric_columns = df.select_dtypes(
    include=np.number
).columns

for column in numeric_columns:
    skewness = df[column].skew()

    if skewness > 0.5:
        result = "Positively Skewed"
    elif skewness < -0.5:
        result = "Negatively Skewed"
    else:
        result = "Approximately Symmetrical"

    print(f"{column}: {skewness:.4f} - {result}")

# --------------------------------
# 5. Outlier Detection using IQR
# --------------------------------

print("\nOUTLIER DETECTION")
print("-" * 35)

for column in numeric_columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(
        f"{column}: {len(outliers)} outliers"
    )

# --------------------------------
# 6. One-Way ANOVA Verification
# --------------------------------

print("\nONE-WAY ANOVA TEST")
print("-" * 35)

setosa = df[
    df["species"] == "setosa"
]["petal length (cm)"]

versicolor = df[
    df["species"] == "versicolor"
]["petal length (cm)"]

virginica = df[
    df["species"] == "virginica"
]["petal length (cm)"]

f_statistic, p_value = f_oneway(
    setosa,
    versicolor,
    virginica
)

print(f"F-statistic: {f_statistic:.4f}")
print(f"P-value: {p_value:.10f}")

alpha = 0.05

if p_value < alpha:
    conclusion = (
        "Reject the null hypothesis. "
        "At least one species has a significantly "
        "different mean petal length."
    )
else:
    conclusion = (
        "Fail to reject the null hypothesis. "
        "There is insufficient evidence of a "
        "difference in mean petal length."
    )

print("\nANOVA Conclusion:")
print(conclusion)

# --------------------------------
# 7. Save ANOVA Results
# --------------------------------

with open("anova_results.txt", "w") as file:
    file.write("ONE-WAY ANOVA RESULTS\n")
    file.write("=" * 35 + "\n")
    file.write(f"F-statistic: {f_statistic:.4f}\n")
    file.write(f"P-value: {p_value:.10f}\n")
    file.write(f"Significance Level: {alpha}\n")
    file.write(f"Conclusion: {conclusion}\n")

print("\nANOVA results saved successfully!")
print("\nAll statistical analyses completed!")
plt.show()