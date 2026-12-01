"""
Task 9: Business Recommendations (5 Marks)
Based on your EDA and findings:
Provide at least 2 data-driven business recommendations.
Explain how your recommendations are supported by the data.
"""
import pandas as pd

df = pd.read_csv("employee_data_cleaned.csv")

department_salary = df.groupby("Department")["Salary"].mean()
department_performance = (
    df.groupby("Department")["Performance_Score"].mean()
)

experience_salary_corr = (
    df["Experience_Years"].corr(df["Salary"])
)

print("BUSINESS RECOMMENDATIONS")
print("------------------------")

print("\nDepartment-wise Average Salary:")
print(department_salary.round(2))

print("\nDepartment-wise Average Performance:")
print(department_performance.round(2))

print("\nCorrelation between Experience and Salary:")
print(round(experience_salary_corr, 2))

# Recommendation 1
highest_performance_department = department_performance.idxmax()

print("\nRecommendation 1:")
print(
    f"The company can study the working practices of the "
    f"{highest_performance_department} department because it has "
    f"the highest average performance score."
)
print(
    "These practices can be considered for improving performance "
    "in other departments."
)

# Recommendation 2
lowest_performance_department = department_performance.idxmin()

print("\nRecommendation 2:")
print(
    f"The company can review training and employee support in the "
    f"{lowest_performance_department} department because it has "
    f"the lowest average performance score."
)
print(
    "Additional training may help employees improve their performance."
)

# Recommendation 3
if experience_salary_corr > 0.5:
    print("\nAdditional Recommendation:")
    print(
        "Experience has a positive relationship with salary in this "
        "dataset. The company can review its experience-based salary "
        "and career growth policies."
    )
else:
    print("\nAdditional Recommendation:")
    print(
        "The company should review other factors along with experience "
        "when planning salary and career growth."
    )
