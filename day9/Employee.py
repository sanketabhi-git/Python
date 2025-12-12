# Employee data stored as a list of dictionaries
employees = [
    {"id": 101, "name": "Alice", "salary": 5000},
    {"id": 102, "name": "Bob", "salary": 4000},
    {"id": 103, "name": "Diana", "salary": 4500}
]

# Open a file in write mode
with open("employee.txt", "w") as file:
    # Write a header line
    file.write("ID,Name,Salary\n")

    # Write each employee record
    for emp in employees:
        file.write(f"{emp['id']},{emp['name']},{emp['salary']}\n")

print("Employee records have been saved.")
#need to see this
