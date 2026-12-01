"""
Task 5: Matplotlib Visualization (15 Marks)
Using a suitable dataset, create the following visualizations using Matplotlib:
Line Chart
Bar Chart
Pie Chart
Histogram
Scatter Plot
For each visualization:
Add an appropriate title.
Label the axes where applicable.
Use meaningful data.
Write a brief explanation of the visualization.
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employee_data_cleaned.csv")

# 1. Line Chart: Salary by Employee ID
plt.figure(figsize=(8, 5))
plt.plot(df["Employee_ID"], df["Salary"], marker="o")
plt.title("Employee Salary Trend")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.grid(True)
plt.tight_layout()
plt.show()

# 2. Bar Chart: Average Salary by Department
department_salary = df.groupby("Department")["Salary"].mean()

plt.figure(figsize=(8, 5))
department_salary.plot(kind="bar")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 3. Pie Chart: Employee Distribution
department_count = df["Department"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(
    department_count,
    labels=department_count.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Employee Distribution by Department")
plt.tight_layout()
plt.show()

# 4. Histogram: Salary Distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Salary"], bins=7, edgecolor="black")
plt.title("Distribution of Employee Salaries")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.show()

# 5. Scatter Plot: Experience vs Salary
plt.figure(figsize=(8, 5))
plt.scatter(df["Experience_Years"], df["Salary"])
plt.title("Experience vs Salary")
plt.xlabel("Experience in Years")
plt.ylabel("Salary")
plt.grid(True)
plt.tight_layout()
plt.show()

print("MATPLOTLIB VISUALIZATIONS")
print("------------------------")
print("Line chart shows salary values across employees.")
print("Bar chart compares average salaries between departments.")
print("Pie chart shows the percentage of employees in each department.")
print("Histogram shows how employee salaries are distributed.")
print("Scatter plot helps identify the relationship between experience and salary.")
