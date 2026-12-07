# # qustion 1

# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def display_grade(self):
#         if self.marks >= 90:
#             grade = "A"
#         elif self.marks >= 75:
#             grade = "B"
#         elif self.marks >= 50:
#             grade = "C"
#         else:
#             grade = "Fail"

#         print(f"{self.name}'s Grade: {grade}")


# s1 = Student("Alice", 92)
# s2 = Student("John", 91)

# s1.display_grade()
# s2.display_grade()


# # qustion 2



# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def calculate_average(self):
#         return sum(self.marks.values()) / len(self.marks)

#     def display_grade(self):
#         avg = self.calculate_average()

#         if avg >= 90:
#             grade = "A"
#         elif avg >= 75:
#             grade = "B"
#         elif avg >= 50:
#             grade = "C"
#         else:
#             grade = "Fail"

#         print(f"{self.name}'s Average: {avg} | Grade: {grade}")


# s1 = Student("Alice", {"Python": 80, "Java": 85, "HTML": 82, "CSS": 83})
# s2 = Student("John", {"Python": 90, "Java": 92, "HTML": 91})

# s1.display_grade()
# s2.display_grade()



# # qustion 3


# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.__balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print("Deposited Rs", amount)

#     def withdraw(self, amount):
#         if amount <= self.__balance:
#             self.__balance -= amount
#             print("Withdraw Rs", amount)

#     def get_balance(self):
#         return self.__balance


# account = BankAccount("Alice", 1000)

# account.deposit(500)
# account.withdraw(200)

# print("Final Balance:", account.get_balance())

# print(account.__balance)



# qustion 4


class Book:
    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self.copies = copies

    def display_info(self):
        print(f"Title: {self.title} | Author: {self.author} | Copies: {self.copies}")


books = []

for i in range(3):
    print(f"\nEnter Book {i + 1} Details")
    title = input("Enter book title: ")
    author = input("Enter author: ")
    copies = int(input("Enter copies: "))

    book = Book(title, author, copies)
    books.append(book)

search_title = input("\nEnter book title to search: ")

found = False

for book in books:
    if book.title.lower() == search_title.lower():
        book.display_info()
        found = True
        break

if not found:
    print("Book not avaialbel")