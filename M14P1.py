class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def compute_bonus(self, rate):
        bonus = self.salary * rate
        return bonus


first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
salary = float(input("Enter salary: "))

employee = Employee(first_name, last_name, salary)

rate = float(input("Enter bonus rate: "))

bonus = employee.compute_bonus(rate)

print("Employee:", employee.first_name, employee.last_name)
print("Salary: $", format(employee.salary, ".2f"))
print("Bonus: $", format(bonus, ".2f"))
