
import pandas as pd
import numpy as np

# 1. Create employees.csv file
data = {
    "id": [1, 2, 3, 4, 5, 6, 7, 8],
    "name": ["Arun", "Priya", "Rahul", "Divya",
             "Karthik", "Meena", "Suresh", "Anitha"],
    "department": ["Sales", "HR", "IT", "IT",
                   "Finance", "Sales", "IT", "HR"],
    "salary": [30000, 45000, 60000, 75000,
               90000, 52000, 68000, 48000],
    "city": ["Chennai", "Chennai", "Bangalore", "Chennai",
             "Mumbai", "Bangalore", "Chennai", "Mumbai"]
}

# Convert dictionary into DataFrame
df = pd.DataFrame(data)

# Save as CSV file
df.to_csv("employees.csv", index=False)

# Load CSV file using read_csv()
df = pd.read_csv("employees.csv")

print("Employee Data:")
print(df)

# 2. DataFrame basic functions
print("\nFirst 5 rows:")
print(df.head())

print("\nDataFrame Information:")
df.info()

print("\nStatistical Description:")
print(df.describe())

# 3. Select columns
print("\nName column:")
print(df["name"])

print("\nName and Salary columns:")
print(df[["name", "salary"]])

# 4. Using loc[] to get Chennai employees
print("\nChennai Employees:")
chennai = df.loc[df["city"] == "Chennai", "name"]
print(", ".join(chennai))

# Using iloc[] to get first 3 rows and columns 1 to 2
print("\nUsing iloc:")
print(df.iloc[0:3, 1:3])

# 5. Filter employees with salary above 50000
high_salary = df[df["salary"] > 50000]

print("\nEmployees with salary above 50000:")
print(high_salary)
print("Salary above 50000:", len(high_salary), "employees")

# Filter IT department employees
it_employees = df[df["department"] == "IT"]

print("\nIT Department Employees:")
print(", ".join(it_employees["name"]))
print("IT department:", len(it_employees), "employees")

# BONUS CHALLENGE
arr = np.arange(24)

# Reshape into 2x3x4
reshaped = arr.reshape(2, 3, 4)

print("\nReshaped 3D Array:")
print(reshaped)

print("\nShape of each slice along axis 0:")
for i in range(reshaped.shape[0]):
    print("Slice", i + 1, "shape:", reshaped[i].shape)
