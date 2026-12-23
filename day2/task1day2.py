
import csv
import json

#  Write and Read names.txt

names = ["Arun", "Priya", "Rahul", "Divya", "Karthik"]

# Write names into file
with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

# Read names with line numbers
print("Names from names.txt:")

with open("names.txt", "r") as file:
    for number, name in enumerate(file, start=1):
        print(f"{number}. {name.strip()}")

# Create and Read students.csv

students = [
    {"name": "Arun", "marks": 55},
    {"name": "Priya", "marks": 60},
    {"name": "Rahul", "marks": 72},
    {"name": "Divya", "marks": 88},
    {"name": "Karthik", "marks": 45}
]

# Write students into CSV file
with open("students.csv", "w", newline="") as file:
    fieldnames = ["name", "marks"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(students)

# Read CSV using DictReader
print("\nStudents with marks above 60:")

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for student in reader:
        if int(student["marks"]) > 60:
            print(f"{student['name']} {student['marks']}")


# Save and Read students.json

# Write students into JSON file
with open("students.json", "w") as file:
    json.dump(students, file, indent=2)

# Read JSON file
print("\nStudents from students.json:")

with open("students.json", "r") as file:
    data = json.load(file)

    for student in data:
        print(student)



# Handle Missing File


try:
    with open("missing.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("\nmissing.txt -> File not found")


# Account Class with __str__()


class Account:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def __str__(self):
        return f"Owner: {self.owner}, Balance: {self.balance}"


# Create Account object
account = Account("Arun", 5000)

# Print account using __str__()
print("\nAccount Details:")
print(account)
