"""
Task 4: Outlier Detection (10 Marks)
Using a numerical dataset:
Identify potential outliers.
Use an appropriate method to detect the outliers.
Display the identified outliers.
Briefly explain how outliers can affect data analysis.
"""
import pandas as pd

df = pd.read_csv("employee_data_cleaned.csv")

Q1 = df["Salary"].quantile(0.25)
Q3 = df["Salary"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["Salary"] < lower_limit) |
    (df["Salary"] > upper_limit)
]

print("OUTLIER DETECTION USING IQR")
print("---------------------------")
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

print("\nIdentified Outliers:")
if outliers.empty:
    print("No salary outliers were detected.")
else:
    print(outliers[["Employee_ID", "Name", "Salary"]])

print("\nExplanation:")
print("Outliers are values that are unusually far from other values.")
print("They can affect the mean, standard deviation and model results.")
print("An outlier should be checked before deciding whether to remove it.")
