"""
Task 8: EDA – Correlation & Insights (10 Marks)
Continue the analysis of your selected dataset:
Perform correlation analysis.
Identify important relationships between variables.
Identify patterns and trends.
Use appropriate visualizations to support your findings.
Write at least 3 meaningful insights from your analysis.
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("employee_data_cleaned.csv")

# Correlation analysis
numeric_df = df.select_dtypes(include="number")
correlation = numeric_df.corr()

print("CORRELATION MATRIX")
print("------------------")
print(correlation.round(2))

# Heatmap
plt.figure(figsize=(9, 6))
sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Between Employee Variables")
plt.tight_layout()
plt.show()

# Experience and salary relationship
plt.figure(figsize=(8, 5))
sns.regplot(data=df, x="Experience_Years", y="Salary")
plt.title("Experience and Salary Relationship")
plt.xlabel("Experience in Years")
plt.ylabel("Salary")
plt.tight_layout()
plt.show()

# Department-wise average salary
department_salary = df.groupby("Department")["Salary"].mean()

plt.figure(figsize=(8, 5))
department_salary.plot(kind="bar")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Department-wise performance
department_performance = (
    df.groupby("Department")["Performance_Score"].mean()
)

print("\nAVERAGE SALARY BY DEPARTMENT")
print(department_salary.round(2))

print("\nAVERAGE PERFORMANCE BY DEPARTMENT")
print(department_performance.round(2))

print("\nTHREE DATA INSIGHTS")
print("-------------------")

print(
    "1. The correlation between experience and salary is",
    round(df["Experience_Years"].corr(df["Salary"]), 2)
)

print(
    "2. The department with the highest average salary is",
    department_salary.idxmax()
)

print(
    "3. The department with the highest average performance score is",
    department_performance.idxmax()
)
