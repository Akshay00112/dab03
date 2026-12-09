
# oops --> object oriented programming system
# it is a programming approach that uses class and objects concepts to represent real world things

# class --> blueprint or template used to create objects. it describes what an object will have (attributes) and what it can do
# (methods)

# class --> car design
# object --> a real car created from the blueprint

# attributes --> properties of an object(color ,brand etc)
# methods --> methods are functions inside a class (what an object can do like drive stop reverse)

class car:

    # attributes
    def __init__(self,brand,color):
        self.brand = brand           # BMW
        self.color = color

    # methods
    def start(self):
        print("car started")

    def show_details(self):
        print("brand",self.brand)
        print("color",self.color)

# creating objects using the class car

obj1 = car("BMW","Black")
obj1.start()
obj1.show_details()

obj2 = car("kia","white")
obj2.show_details()