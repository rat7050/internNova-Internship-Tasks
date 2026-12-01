"""Task 1: Statistical Analysis – Mean, Median & Mode (10 Marks)
Using a suitable numerical dataset:
Calculate the Mean.
Calculate the Median.
Calculate the Mode.
Display the results.
Write a brief explanation of what each measure tells you about the dataset.
"""

import pandas as pd

df = pd.read_csv("employee_data_cleaned.csv")

salary = df["Salary"]

mean_value = salary.mean()
median_value = salary.median()
mode_value = salary.mode().tolist()

print("EMPLOYEE SALARY STATISTICAL ANALYSIS")
print("------------------------------------")
print("Mean Salary:", round(mean_value, 2))
print("Median Salary:", round(median_value, 2))
print("Mode Salary:", mode_value)

print("\nExplanation:")
print("Mean is the average salary of all employees.")
print("Median is the middle salary after sorting the values.")
print("Mode is the salary value that occurs most frequently.")
