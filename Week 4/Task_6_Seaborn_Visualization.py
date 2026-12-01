"""
Task 6: Seaborn Visualization (15 Marks)
Using a suitable dataset, create the following visualizations using Seaborn:
Count Plot
Box Plot
Heatmap
Pair Plot
For each visualization:
Add an appropriate title.
Use relevant variables.
Display the output.
Write a brief explanation of the pattern or relationship shown.
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("employee_data_cleaned.csv")

sns.set_theme(style="whitegrid")

# 1. Count Plot
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Department")
plt.title("Number of Employees in Each Department")
plt.xlabel("Department")
plt.ylabel("Employee Count")
plt.tight_layout()
plt.show()

# 2. Box Plot
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Department", y="Salary")
plt.title("Salary Distribution by Department")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.tight_layout()
plt.show()

# 3. Heatmap
numeric_df = df.select_dtypes(include="number")
correlation_matrix = numeric_df.corr()

plt.figure(figsize=(9, 6))
sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Employee Dataset Correlation Heatmap")
plt.tight_layout()
plt.show()

# 4. Pair Plot
sns.pairplot(
    df,
    vars=[
        "Age",
        "Experience_Years",
        "Salary",
        "Performance_Score"
    ],
    hue="Department"
)
plt.suptitle("Pair Plot of Employee Data", y=1.02)
plt.show()

print("SEABORN VISUALIZATIONS")
print("----------------------")
print("Count plot compares the number of employees in departments.")
print("Box plot compares salary spread and possible outliers.")
print("Heatmap displays correlations between numerical columns.")
print("Pair plot shows relationships between multiple numerical variables.")
