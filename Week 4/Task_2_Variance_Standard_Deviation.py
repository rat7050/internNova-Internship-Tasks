"""
Task 2: Variance & Standard Deviation (10 Marks)
Using the same or another suitable dataset:
Calculate Variance.
Calculate Standard Deviation.
Display the results.
Explain what the standard deviation indicates about the spread of the data.
"""
import pandas as pd

df = pd.read_csv("employee_data_cleaned.csv")

salary = df["Salary"]

variance = salary.var()
std_deviation = salary.std()

print("VARIANCE AND STANDARD DEVIATION")
print("--------------------------------")
print("Salary Variance:", round(variance, 2))
print("Salary Standard Deviation:", round(std_deviation, 2))

print("\nExplanation:")
print("Variance measures how spread out the salaries are.")
print(
    "Standard deviation shows the typical distance of salaries "
    "from the average salary."
)
print("A higher standard deviation means salaries are more spread out.")
