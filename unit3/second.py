# Name: Anuj Kumar Singh
# ERP:RU-25-10250
# Unit: 3
# Question Number: 3.2
# University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<8} {self.name:<18} {self.department:<15}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


employees = []
n = int(input("How many employees do you want to add? "))

for i in range(n):
    print(f"\nEmployee {i + 1}: 1.Full-time  2.Part-time  3.Intern")
    kind = input("Choose employee type: ")
    emp_id = input("Employee ID: ")
    name = input("Name: ")
    department = input("Department: ")

    if kind == "1":
        salary = float(input("Base salary: "))
        hra = float(input("HRA: "))
        da = float(input("DA: "))
        bonus = float(input("Bonus: "))
        employees.append(FullTimeEmployee(emp_id, name, department, salary, hra, da, bonus))
    elif kind == "2":
        rate = float(input("Hourly rate: "))
        hours = float(input("Hours worked this month: "))
        employees.append(PartTimeEmployee(emp_id, name, department, rate, hours))
    elif kind == "3":
        stipend = float(input("Fixed stipend: "))
        attendance = float(input("Attendance factor (0 to 1): "))
        if not 0 <= attendance <= 1:
            print("Invalid attendance factor; employee skipped.")
            continue
        employees.append(Intern(emp_id, name, department, stipend, attendance))
    else:
        print("Invalid type; employee skipped.")

print("\n--- MONTHLY PAYROLL REPORT ---")
total_expenditure = 0
for employee in employees:
    salary = employee.calculate_salary()  # Polymorphism: same method, different result.
    total_expenditure += salary
    print(employee.display_info(), f"Monthly salary: Rs. {salary:.2f}")

print(f"\nTotal monthly expenditure: Rs. {total_expenditure:.2f}")
