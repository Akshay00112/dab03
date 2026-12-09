# encapsulation --> it means combaining dates and methods inside a class and restricting access to certain data.

class bankAccount:
    def __init__(self,balance):
        self.__balance = balance    # private variable

    def deposite(self,amount):
        self.__balance += amount
        print("Amount depoosited successfully")

    def showbalance(self):
        print("Balance:",self.__balance)

account = bankAccount(1000)
account.showbalance()
account.deposite(2000)
account.showbalance()

account.__balance = 1000

account.showbalance

# polymorphism --> one name but different forms . the same method can behave differently depending
# on the object calling it

a = 10     # int
b = 20     # int
c = a+b    # addition
print(c)

first_name = "kiran"                   # str
second_name = "das"                    # str
full_name = first_name + second_name   # concatination
print(full_name)

class dog:
    def sound(self):
        print("dog barks")

class cat:
    def sound(self):
        print("cat meows")

# objects

dog1 = dog()
dog1.sound()

cat1 = cat()
cat1.sound()