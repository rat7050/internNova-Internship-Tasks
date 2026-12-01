"""
Task 7: Exploratory Data Analysis (EDA) – Data Inspection & Cleaning (15 Marks)
Choose a suitable dataset and perform:
Data Inspection
Check the number of rows and columns.
Display column names.
Check data types.
Generate a statistical summary.
Data Cleaning
Identify missing values.
Handle missing values appropriately.
Check for duplicate records.
Remove duplicates where required.
Check the dataset for incorrect or inconsistent values.
Display screenshots of the dataset before and after cleaning.
"""
import pandas as pd

# Load original dataset
df = pd.read_csv("employee_data_raw.csv")

print("DATA BEFORE CLEANING")
print("--------------------")

print("\nFirst five rows:")
print(df.head())

print("\nNumber of rows and columns:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nStatistical summary:")
print(df.describe(include="all"))

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())

# Keep a copy for comparison
before_cleaning = df.copy()

# Remove duplicate records
df = df.drop_duplicates()

# Standardize department names
df["Department"] = (
    df["Department"].astype(str).str.strip().str.title()
)

# Convert numeric columns
numeric_columns = [
    "Age",
    "Experience_Years",
    "Salary",
    "Performance_Score",
    "Projects_Completed"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Handle invalid values
df.loc[df["Age"] <= 0, "Age"] = None
df.loc[df["Salary"] <= 0, "Salary"] = None
df.loc[df["Experience_Years"] < 0, "Experience_Years"] = None
df.loc[~df["Performance_Score"].between(0, 100),
       "Performance_Score"] = None
df.loc[df["Projects_Completed"] < 0, "Projects_Completed"] = None

# Fill missing numeric values using median
for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

# Save cleaned dataset
df.to_csv("employee_data_cleaned.csv", index=False)

print("\nDATA AFTER CLEANING")
print("-------------------")

print("\nFirst five rows:")
print(df.head())

print("\nUpdated shape:")
print(df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nDuplicate records after cleaning:")
print(df.duplicated().sum())

print("\nCleaned dataset saved as employee_data_cleaned.csv")

print("\nExplanation:")
print("Duplicate records were removed.")
print("Department names were standardized.")
print("Missing numerical values were filled using the median.")
print("Invalid numerical values were converted to missing values and handled.")
