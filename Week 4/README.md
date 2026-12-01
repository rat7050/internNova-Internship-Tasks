# InternNova Internship – Week 4 Tasks

## Statistical Analysis, Data Visualization and EDA

This repository contains my Week 4 internship tasks. In this week, I worked on statistical analysis, data visualization and Exploratory Data Analysis (EDA) using Python.

I used an Employee Management dataset to perform the different tasks and understand how data can be analyzed and presented.

## Tasks Completed

### Task 1: Statistical Analysis
- Calculated Mean, Median and Mode.
- Displayed and understood the results.

### Task 2: Variance and Standard Deviation
- Calculated variance and standard deviation.
- Studied the spread of employee salary data.

### Task 3: Correlation and Probability
- Calculated the correlation between experience and salary.
- Created a simple probability example using employee departments.

### Task 4: Outlier Detection
- Used the IQR method to identify potential outliers.
- Displayed the detected outlier values.

### Task 5: Matplotlib Visualization
Created the following charts:
- Line Chart
- Bar Chart
- Pie Chart
- Histogram
- Scatter Plot

### Task 6: Seaborn Visualization
Created the following visualizations:
- Count Plot
- Box Plot
- Heatmap
- Pair Plot

### Task 7: EDA – Data Inspection and Cleaning
- Checked rows, columns and data types.
- Generated a statistical summary.
- Identified missing values and duplicate records.
- Cleaned inconsistent department names.
- Handled missing values and saved the cleaned dataset.

### Task 8: EDA – Correlation and Insights
- Performed correlation analysis.
- Studied relationships between numerical variables.
- Created visualizations to understand patterns.
- Identified important insights from the dataset.

### Task 9: Business Recommendations
- Suggested improvements in employee training.
- Recommended reviewing salary and career growth policies.
- Suggested recognizing high-performing employees.

## Technologies and Libraries Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Dataset

I used an Employee Management dataset containing:

- Employee ID
- Employee Name
- Department
- Age
- Experience (Years)
- Salary
- Performance Score
- Projects Completed

The project includes two datasets:

- `employee_data_raw.csv` – Original dataset containing some missing values, duplicate records and inconsistent department names.
- `employee_data_cleaned.csv` – Cleaned dataset used for analysis.

## Project Structure

```text
Week_4/
│
├── data_utils.py
├── Task_1_Statistical_Analysis.py
├── Task_2_Variance_Standard_Deviation.py
├── Task_3_Correlation_Probability.py
├── Task_4_Outlier_Detection.py
├── Task_5_Matplotlib_Visualization.py
├── Task_6_Seaborn_Visualization.py
├── Task_7_EDA_Data_Cleaning.py
├── Task_8_EDA_Correlation_Insights.py
├── Task_9_Business_Recommendations.py
│
├── employee_data_raw.csv
├── employee_data_cleaned.csv
└── README.md
```

## Installation

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

## How to Run

First, run the dataset preparation file:

```bash
python data_utils.py
```

Then run each task file separately:

```bash
python Task_1_Statistical_Analysis.py
```

Follow the same process for the remaining task files.

## What I Learned

During this week, I learned how to calculate basic statistical measures, find relationships between variables, detect outliers and create different types of visualizations.

I also got practical experience in inspecting and cleaning data before performing analysis. This helped me understand how EDA can be useful for finding patterns and making decisions based on data.

## Conclusion

This week's tasks helped me improve my understanding of Python libraries used in data analysis. I also learned how to convert raw employee data into useful information through statistical methods and visualizations.

---

**Internship:** InternNova  
**Week:** 4  
**Domain:** Data Analysis using Python

**GitHub:** https://github.com/rat7050  
**LinkedIn:** https://www.linkedin.com/in/ratnesh-kumar-692376338/