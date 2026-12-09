# Inheritance in Python
# Inheritance is an important concept in Object-Oriented Programming (OOP).

# Inheritance means one class can acquire the properties and methods of another class.

# It helps us to reuse existing code instead of writing the same code again.

class Animal:  # Parent class
    def eat(self):
        print("Animals can eat")

class Dog(Animal):  # Child class
    def bark(self):
        print("Dog can bark")

d = Dog()
d.eat()
d.bark()

# 1. Single Inheritance
# When one child class inherits from only one parent class, it is called Single Inheritance.
print("\n----------------------single inheritance------------------------")
class Father:
    def show(self):
        print("This is father class")

class Son(Father):
    def display(self):
        print("This is son class")

s = Son()
s.show()
s.display()

# 2. Multiple Inheritance
# When one child class inherits from two or more parent classes, it is called Multiple Inheritance.

print("\n ---------------------multiple inheritance-------------------")
class Father:
    def father_name(self):
        print("Father: Ravi")

class Mother:
    def mother_name(self):
        print("Mother: Priya")

class Child(Father, Mother):
    def child_name(self):
        print("Child: Arun")

c = Child()
c.father_name()
c.mother_name()
c.child_name()

# 3. Multilevel Inheritance
# When a class inherits from another child class, forming a chain of inheritance, it is called Multilevel Inheritance.
print("\n----------------------multilevel inheritance-----------------------")
class Grandfather:
    def show1(self):
        print("Grandfather class")

class Father(Grandfather):
    def show2(self):
        print("Father class")

class Son(Father):
    def show3(self):
        print("Son class")

s = Son()
s.show1()
s.show2()
s.show3()


# 4. Hierarchical Inheritance
# When two or more child classes inherit from a single parent class, it is called Hierarchical Inheritance.
print("\n--------------------hierarchical inheritance----------------------")
class Animal:
    def eat(self):
        print("Animals can eat")

class Dog(Animal):
    def bark(self):
        print("Dog can bark")

class Cat(Animal):
    def sound(self):
        print("Cat says meow")

d = Dog()
d.eat()
d.bark()

c = Cat()
c.eat()
c.sound()