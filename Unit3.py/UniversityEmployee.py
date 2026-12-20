class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show(self):
        print(self.name, self.salary)


class FullTime(Employee):
    def calculate(self):
        return self.salary + 5000


class PartTime(Employee):
    def calculate(self):
        return self.salary * 10


a = FullTime("Aman", 20000)
b = PartTime("Riya", 500)

a.show()
print("Full-time salary:", a.calculate())

b.show()
print("Part-time salary:", b.calculate())