import csv
from pathlib import Path

file_path = Path(__file__).resolve().parent.parent / "data" / "employees.csv"

with open(file_path, "r", encoding="utf-8") as file:
    employees = list(csv.DictReader(file))

for employee in employees:
    employee["id"] = int(employee["id"])
    employee["salary"] = int(employee["salary"])

print("Rows loaded:", len(employees))

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result

print("\n--- Bonus Function ---")

print("Default bonus:", bonus(50000))
print("Bonus with extras:", bonus(50000, 0.1, 1000, 2000))
print("Capped bonus:", bonus(50000, 0.1, 1000, cap=5500))

class InvalidSalaryError(Exception):
    pass

class Employee:

    def __init__(self, name, salary):

        if salary < 0:
            raise InvalidSalaryError(
                f"Invalid salary: {salary}"
            )

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"

class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"{super().get_details()}, "
            f"Team Size: {self.team_size}"
        )


print("\n--- OOP and Inheritance ---")

emp = Employee("Arun", 30000)
manager = Manager("Karthik", 90000, 5)

print(emp.get_details())
print("Annual Salary:", emp.annual_salary())

print(manager.get_details())
print("Manager Annual Salary:", manager.annual_salary())

above_50000 = [
    emp["name"]
    for emp in employees
    if emp["salary"] > 50000
]

print("\n--- List Comprehension ---")
print("Above 50000:", above_50000)

raised_salaries = list(
    map(
        lambda emp: (
            emp["name"],
            round(emp["salary"] * 1.10, 2)
        ),
        employees
    )
)

print("\n--- 10% Salary Raise ---")

for name, salary in raised_salaries:
    print(name, ":", salary)

chennai_employees = list(
    filter(
        lambda emp: emp["city"] == "Chennai",
        employees
    )
)

print("\n--- Filter ---")

print(
    "Chennai:",
    [emp["name"] for emp in chennai_employees]
)

print("\n--- Continue and Break ---")

# Add a temporary zero-salary record
# to demonstrate continue without changing the CSV.

loop_employees = [
    {"name": "Test Employee", "salary": 0}
] + employees

for emp in loop_employees:

    if emp["salary"] == 0:
        print("Skipping zero salary")
        continue

    print(emp["name"], emp["salary"])

    if emp["salary"] > 85000:
        print("Stopping at:", emp["name"])
        break

print("\n--- Exception Handling ---")

try:
    invalid_employee = Employee("Test", -500)

except InvalidSalaryError as error:
    print("Error:", error)

finally:
    print("Transaction finished")