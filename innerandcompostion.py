# 1. INNER CLASS

class Employee:
    class Company:
        def __init__(self, cname, location):
            self.cname = cname
            self.location = location

    def __init__(self, name, salary, cname, location):
        self.name = name
        self.salary = salary
        self.company = Employee.Company(cname, location)

    def display_employee(self):
        print(self.name, self.salary, self.company.cname, self.company.location)

emp = Employee("John", 50000, "XYZ Corp", "London")
emp.display_employee()


# 2. COMPOSITION

class Company:
    def __init__(self, cname, location):
        self.cname = cname
        self.location = location

class Employee:
    def __init__(self, name, salary, cname, location):
        self.name = name
        self.salary = salary
        self.company = Company(cname, location)

    def display_employee(self):
        print(self.name, self.salary, self.company.cname, self.company.location)

emp = Employee("John", 50000, "XYZ Corp", "London")
emp.display_employee()


# 3. TIGHT COUPLING

class Engine:
    def __init__(self, model):
        self.model = model

class Car:
    def __init__(self, model):
        self.engine = Engine(model)

car = Car("V6")
print(car.engine.model)


# 4. LOOSE COUPLING

class Company:
    def __init__(self, cname, location):
        self.cname = cname
        self.location = location

class Employee:
    def __init__(self, name, position, comp):
        self.name = name
        self.position = position
        self.comp = comp

    def display_employee(self):
        print(self.name, self.position, self.comp.cname, self.comp.location)

c1 = Company("ABC Corp", "New York")
emp = Employee("John Doe", "Manager", c1)
emp.display_employee()