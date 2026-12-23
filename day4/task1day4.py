

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# =====================================
# 1. FILE PATH SETUP
# =====================================

# Automatically locate project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# CSV file location
CSV_FILE = BASE_DIR / "employees.csv"

# Output folder
OUTPUT_DIR = Path(__file__).resolve().parent

# Check CSV file
if not CSV_FILE.exists():
    raise FileNotFoundError(
        f"employees.csv not found! Expected location: {CSV_FILE}"
    )

# Read CSV
df = pd.read_csv(CSV_FILE)

# Clean column names
df.columns = df.columns.str.strip().str.lower()

print("Employees CSV loaded successfully!")
print(df.head())

# Check columns
required = ["id", "department", "salary"]

for col in required:
    if col not in df.columns:
        raise ValueError(
            f"Column '{col}' missing. Available columns: {list(df.columns)}"
        )

# Convert data into correct formats
df["id"] = pd.to_numeric(df["id"], errors="coerce")
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

df = df.dropna(subset=["id", "department", "salary"])

if df.empty:
    raise ValueError("No valid employee records found!")


# =====================================
# 2. BAR CHART
# Average Salary per Department
# =====================================

avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))

bars = plt.bar(
    avg_salary.index,
    avg_salary.values,
    color="skyblue",
    edgecolor="black"
)

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Display values on bars
plt.bar_label(bars, fmt="%.2f", padding=3)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "bar_chart.png", dpi=300)
plt.show()
plt.close()


# =====================================
# 3. HISTOGRAM
# Salary Distribution - 5 Bins
# =====================================

plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"],
    bins=5,
    color="orange",
    edgecolor="black"
)

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "histogram.png", dpi=300)
plt.show()
plt.close()


# =====================================
# 4. SCATTER PLOT
# Employee ID vs Salary
# Coloured by Department
# =====================================

plt.figure(figsize=(8, 5))

for department in df["department"].unique():

    department_data = df[
        df["department"] == department
    ]

    plt.scatter(
        department_data["id"],
        department_data["salary"],
        label=str(department),
        s=80
    )

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")

plt.legend(title="Department")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "scatter_plot.png", dpi=300)
plt.show()
plt.close()


# =====================================
# 5. LINE CHART
# Monthly Sales January to June
# =====================================

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(
    months,
    sales,
    marker="o",
    markersize=8,
    color="green",
    linewidth=2
)

plt.title("Monthly Sales (January to June)")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.grid(True)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "line_chart.png", dpi=300)
plt.show()
plt.close()


# =====================================
# 6. FINAL OUTPUT
# =====================================

print("\n================================")
print("ALL 4 CHARTS CREATED SUCCESSFULLY!")
print("================================")

print("1. bar_chart.png")
print("2. histogram.png")
print("3. scatter_plot.png")
print("4. line_chart.png")

print("\nFiles saved in:", OUTPUT_DIR)
