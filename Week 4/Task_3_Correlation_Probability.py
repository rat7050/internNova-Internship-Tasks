"""
Task 3: Correlation & Probability Basics (10 Marks)
Perform the following:
Correlation
Select two numerical variables from a dataset.
Calculate their correlation.
Determine whether the relationship is positive, negative, or weak.
Probability
Create a simple real-world probability example.
Calculate the probability.
Display and explain the result.
"""
import pandas as pd

df = pd.read_csv("employee_data_cleaned.csv")

# Correlation between experience and salary
correlation = df["Experience_Years"].corr(df["Salary"])

print("CORRELATION ANALYSIS")
print("--------------------")
print("Experience and Salary Correlation:", round(correlation, 3))

if correlation > 0.5:
    print("The relationship is positive.")
elif correlation < -0.5:
    print("The relationship is negative.")
else:
    print("The relationship is weak or moderate.")

# Probability example
total_employees = len(df)
it_employees = (df["Department"] == "It").sum()

probability = it_employees / total_employees

print("\nPROBABILITY EXAMPLE")
print("-------------------")
print("Total Employees:", total_employees)
print("IT Employees:", it_employees)
print("Probability of selecting an IT employee:", round(probability, 3))
print("Probability in percentage:", round(probability * 100, 2), "%")

print("\nExplanation:")
print("Correlation shows how two numerical variables are related.")
print("Probability tells us how likely an event is to happen.")
