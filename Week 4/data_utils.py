
import pandas as pd
import os

# Employee dataset with a few missing and inconsistent values
data = [
    [101, "Rahul", "IT", 22, 1, 25000, 78, 3],
    [102, "Aman", "HR", 24, 2, 28000, 82, 4],
    [103, "Priya", "Sales", 23, 2, 30000, 85, 5],
    [104, "Rohit", "IT", 25, 3, 27000, 75, 3],
    [105, "Neha", "Finance", 26, 4, 32000, 88, 6],
    [106, "Ankit", "HR", 23, 2, 26000, 79, 3],
    [107, "Pooja", "Sales", 24, 3, 35000, 91, 7],
    [108, "Karan", "IT", 27, 5, 40000, 94, 8],
    [109, "Sneha", "Finance", 22, 1, 29000, 84, 4],
    [110, "Vikas", "Sales", 26, 4, 31000, 86, 5],
    [111, "Meena", "IT", 28, 6, 45000, 92, 9],
    [112, "Arjun", "HR", 25, 3, 33000, 81, 5],
    [113, "Kavita", "Finance", 29, 7, 48000, 95, 10],
    [114, "Ravi", "Sales", 27, 5, 38000, 89, 7],
    [115, "Simran", "IT", 24, 2, 29000, 83, 4],
    [116, "Deepak", "HR", None, 4, 34000, 80, 5],
    [117, "Nisha", "Finance", 26, 5, None, 90, 7],
    [118, "Mohit", "Sales", 23, 2, 28000, 77, None],
    [119, "Isha", "it ", 28, 6, 42000, 93, 8],
    [120, "Varun", "Sales", 25, 3, 36000, 87, 6],
    [120, "Varun", "Sales", 25, 3, 36000, 87, 6],
]

columns = [
    "Employee_ID", "Name", "Department", "Age",
    "Experience_Years", "Salary", "Performance_Score",
    "Projects_Completed"
]

raw_file = "employee_data_raw.csv"
clean_file = "employee_data_cleaned.csv"

# Create the raw CSV file
if not os.path.exists(raw_file):
    raw_df = pd.DataFrame(data, columns=columns)
    raw_df.to_csv(raw_file, index=False)

# Load raw dataset
df = pd.read_csv(raw_file)

# Remove duplicate records
df = df.drop_duplicates()

# Fix department names
df["Department"] = df["Department"].astype(str).str.strip().str.title()

# Convert numeric columns
numeric_columns = [
    "Age", "Experience_Years", "Salary",
    "Performance_Score", "Projects_Completed"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Replace invalid values with missing values
df.loc[df["Age"] <= 0, "Age"] = None
df.loc[df["Salary"] <= 0, "Salary"] = None
df.loc[df["Experience_Years"] < 0, "Experience_Years"] = None
df.loc[~df["Performance_Score"].between(0, 100),
       "Performance_Score"] = None
df.loc[df["Projects_Completed"] < 0, "Projects_Completed"] = None

# Fill missing numeric values with median
for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

# Save cleaned dataset
df.to_csv(clean_file, index=False)

print("Dataset files created successfully!")
print("Raw dataset:", raw_file)
print("Cleaned dataset:", clean_file)
print("\nCleaned dataset preview:")
print(df.head())
