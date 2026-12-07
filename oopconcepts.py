# 1. CLASS AND OBJECT
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(self.name, "says Woof!")

dog = Dog("Buddy")
dog.bark()


# 2. ENCAPSULATION
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def display(self):
        print(self.name, self.__salary)

    def update(self, salary):
        self.__salary = salary

emp = Employee("John", 50000)
emp.display()
emp.update(60000)
emp.display()


# 3. INHERITANCE

# Single Inheritance
class Parent:
    def show(self):
        print("Parent Class")

class Child(Parent):
    pass

obj = Child()
obj.show()


# Multiple Inheritance
class A:
    def method_a(self):
        print("Class A")

class B:
    def method_b(self):
        print("Class B")

class C(A, B):
    pass

obj = C()
obj.method_a()
obj.method_b()


# Multilevel Inheritance
class A:
    def show(self):
        print("Grandparent")

class B(A):
    pass

class C(B):
    pass

obj = C()
obj.show()


# Hierarchical Inheritance
class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    pass

class Cat(Animal):
    pass

Dog().speak()
Cat().speak()


# Hybrid Inheritance
class A:
    def show(self):
        print("Class A")

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

D().show()


# 4. POLYMORPHISM
class Dog:
    def speak(self):
        print("Woof!")

class Cat:
    def speak(self):
        print("Meow!")

for animal in [Dog(), Cat()]:
    animal.speak()


# 5. METHOD OVERRIDING
class Animal:
    def speak(self):
        print("Animal Sound")

class Dog(Animal):
    def speak(self):
        print("Dog Barks")

Dog().speak()


# 6. DUCK TYPING
class Dog:
    def speak(self):
        print("Woof!")

class Cat:
    def speak(self):
        print("Meow!")

def make_sound(obj):
    obj.speak()

make_sound(Dog())
make_sound(Cat())


# 7. ABSTRACTION
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def area(self):
        return 10 * 20

obj = Rectangle()
print(obj.area())


# 8. CONSTRUCTOR AND DESTRUCTOR
class Person:
    def __init__(self, name):
        self.name = name
        print("Object Created:", self.name)

    def __del__(self):
        print("Object Destroyed:", self.name)

p = Person("John")
del p


# Single Inheritance

class Parent:
    def house(self):
        print("Parent has a house")

class Child(Parent):
    def car(self):
        print("Child has a car")

obj = Child()
obj.house()
obj.car()


# multilevel inheitance

class grandparent:
    def sing(self):
      print("grandparent is singing.")


class parent(grandparent):
    def dance(self):
        print("parent is dancing.")

class child(parent):
    def play(self):
        print("child is playing.")

child = child()
child.sing() 
child.dance()
child.play



# hierarchical inheritance

class animal:
    def speak(self):
        print("animal speaks.")


class dog(animal):
    def speak(self):
        print("dog barks.")

class cat(animal):
    def speak(self):
        print("cat meows.")

dog = dog()
cat = cat()


dog.speak()
cat.speak()



# Hybrid Inheritance


class A:
    def show(self):
        print("Class A")

class B(A):
    def display(self):
        print("Class B")

class C(A):
    def print_data(self):
        print("Class C")

class D(B, C):
    def result(self):
        print("Class D")

obj = D()
obj.show()
obj.display()
obj.print_data()
obj.result()


# polymorphism

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

d = Dog()
c = Cat()

d.sound()
c.sound()



# duck typping


class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

def animal_sound(animal):
    animal.sound()

d = Dog()
c = Cat()

animal_sound(d)
animal_sound(c)




# abstraction


from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

d = Dog()
c = Cat()

d.sound()
c.sound()