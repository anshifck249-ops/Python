# 5. Employee Bonus System

class Employee:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary

    def apply_bonus(self, percentage):
        self.salary += self.salary * percentage / 100

    def display_info(self):
        print(f"Name: {self.name} | Position: {self.position} | Salary: {self.salary}")


employees = []

for i in range(2):
    print(f"\nEnter Employee {i + 1} Details")
    name = input("Enter name: ")
    position = input("Enter position: ")
    salary = float(input("Enter salary: "))
    bonus = float(input("Enter bonus %: "))

    employee = Employee(name, position, salary)
    employee.apply_bonus(bonus)
    employees.append(employee)

for employee in employees:
    employee.display_info()




# 6. Shopping Cart Simulation

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Cart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def total_price(self):
        return sum(product.price for product in self.products)


cart = Cart()

for i in range(3):
    name = input("Enter product name: ")
    price = float(input("Enter price: "))

    product = Product(name, price)
    cart.add_product(product)

print("Total price: Rs", cart.total_price())


# 7. Movie Ticket Booking

class Movie:
    def __init__(self, title, available_seats):
        self.title = title
        self.available_seats = available_seats

    def book_ticket(self, seats):
        if seats <= self.available_seats:
            self.available_seats -= seats
            print(f"{seats} tickets booked successfully.")
        else:
            print("Not enough seats")


title = input("Enter movie title: ")
available_seats = int(input("Enter available seats: "))

movie = Movie(title, available_seats)

for i in range(2):
    seats = int(input("Enter seats to book: "))
    movie.book_ticket(seats)




# 8. Loan Eligibility

class Customer:
    def __init__(self, name, income, credit_score):
        self.name = name
        self.income = income
        self.credit_score = credit_score

    def check_eligibility(self):
        if self.income >= 25000 and self.credit_score >= 650:
            print(f"{self.name} is eligible for loan.")
        else:
            print(f"{self.name} is not eligible for loan.")


name = input("Enter name: ")
income = float(input("Enter income: "))
credit_score = int(input("Enter credit score: "))

customer = Customer(name, income, credit_score)
customer.check_eligibility()



# 9. Online Order Tracker

class Order:
    def __init__(self, order_id, product_name, status):
        self.order_id = order_id
        self.product_name = product_name
        self.status = status


orders = []

for i in range(2):
    order_id = input("Enter order ID: ")
    product_name = input("Enter product name: ")
    status = input("Enter status: ")

    order = Order(order_id, product_name, status)
    orders.append(order)

search_id = input("Enter order ID to update: ")

found = False

for order in orders:
    if order.order_id == search_id:
        order.status = input("Enter new status: ")
        found = True
        break

if not found:
    print("Order not found")

print("\nUpdated Orders:")

for order in orders:
    print(f"{order.order_id} - {order.product_name} - {order.status}")