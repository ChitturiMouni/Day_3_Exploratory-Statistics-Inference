# Day 3 – Exploratory Statistics Inference

## Project Overview

This project performs Exploratory Statistics and Statistical Inference using Python and the Iris dataset. It analyzes relationships between flower measurements, identifies skewness and outliers, and performs a One-Way ANOVA test to verify differences in mean petal length among different flower species.

## Objectives

- Load and explore the Iris dataset.
- Generate scatter plots to identify relationships between variables.
- Create boxplots to understand data distribution.
- Calculate skewness to analyze data distribution.
- Detect outliers using the Interquartile Range (IQR) method.
- Perform One-Way ANOVA to compare group means.
- Save statistical analysis results.

## Technologies and Libraries Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Scikit-learn

## Dataset Description

**Dataset:** Iris Dataset

**Source:** Scikit-learn built-in dataset.

Dataset details:

- Total records: 150
- Numeric features: 4
- Species: Setosa, Versicolor, Virginica

Features:
1. Sepal Length
2. Sepal Width
3. Petal Length
4. Petal Width

## Project Implementation

### 1. Dataset Loading and Exploration

Loaded the Iris dataset using Scikit-learn and converted it into a Pandas DataFrame.

Performed:
- Dataset inspection
- First five records
- Dataset information
- Descriptive statistical summary

### 2. Scatter Plot Analysis

Created a scatter plot to visualize the relationship between Sepal Length and Petal Length.

**Output:** `scatter_plot.png`

### 3. Boxplot Analysis

Created a boxplot to compare Petal Length distributions across the three Iris species.

**Output:** `boxplot.png`

### 4. Skewness Analysis

Calculated skewness for all numerical features.

| Feature | Skewness | Interpretation |
|---|---:|---|
| Sepal Length | 0.3149 | Approximately Symmetrical |
| Sepal Width | 0.3190 | Approximately Symmetrical |
| Petal Length | -0.2749 | Approximately Symmetrical |
| Petal Width | -0.1030 | Approximately Symmetrical |

### 5. Outlier Detection

Used the Interquartile Range (IQR) method to identify outliers.

| Feature | Number of Outliers |
|---|---:|
| Sepal Length | 0 |
| Sepal Width | 4 |
| Petal Length | 0 |
| Petal Width | 0 |

**Result:** Four outliers were detected in Sepal Width.

### 6. One-Way ANOVA Test

Performed a One-Way ANOVA test to compare the mean Petal Length among Setosa, Versicolor, and Virginica.

**Results:**

- F-statistic: 1180.1612
- P-value displayed: 0.0000000000
- Significance Level: 0.05

**Conclusion:**

Since the p-value is less than 0.05, the null hypothesis is rejected. There is a statistically significant difference in mean Petal Length among the three Iris species. At least one species has a different mean.

## Project Structure

```text
Day3_Exploratory_Statistics_Inference/
│
├── exploratory_statistics.py
├── scatter_plot.png
├── boxplot.png
├── anova_results.txt
├── statistical_results.csv
├── README.md
├── .gitignore
│
└── stats_env/
```

Note: The `stats_env` virtual environment should not be uploaded to GitHub.

## Installation and Execution

### Step 1: Create Virtual Environment

```powershell
py -m venv stats_env
```

### Step 2: Activate Environment

```powershell
.\stats_env\Scripts\Activate.ps1
```

### Step 3: Install Required Libraries

```powershell
py -m pip install numpy pandas matplotlib seaborn scipy scikit-learn
```

### Step 4: Execute Python Script

```powershell
py exploratory_statistics.py
```

## Output Files

| File Name | Description |
|---|---|
| exploratory_statistics.py | Main Python analysis script |
| scatter_plot.png | Scatter plot visualization |
| boxplot.png | Boxplot visualization |
| anova_results.txt | ANOVA test results |
| statistical_results.csv | Statistical results summary |

## GitHub Repository

[Day 3 – Exploratory Statistics Inference](https://github.com/ChitturiMouni/Day_3_Exploratory-Statistics-Inference)

## Conclusion

The Exploratory Statistics Inference project successfully analyzed the Iris dataset using Python. Scatter plots and boxplots were generated to visualize the data. Skewness and outlier detection were performed, and the One-Way ANOVA test identified statistically significant differences in mean Petal Length among the three Iris species.

**Assignment:** Day 3 – Exploratory Statistics Inference

**Status:** Successfully Completed
