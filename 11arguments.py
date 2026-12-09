# types of arguments in python
# arguments are values passed to a function when it is called
# parameters are variables that recieve those values inside the function

# types of arguments

# 1. positional arguments
# arguments are passed according to the position or order of the parameters in the function.

def student_details(name,age,course):
    print("name:",name)
    print("age:",age)
    print("course:",course)

student_details(21,"anu","data analytics")    # arguments

# 2. keyword arguments
# arguments are passed using parameter names , so that the order can be changed

def student_details(name,age,course):
    print("name:",name)
    print("age:",age)
    print("course:",course)

student_details(age = 21,name = "anu",course = "data analytics")    # arguments

# 3.default arguments
# parameters are assigned default values. if no arguments is passed the deffault value is used 

def order_item(item,delivary = "normal"):
    print("item:",item)
    print("delivary:",delivary)

order_item("laptop")
order_item("mouse","express")

# 4. variable length arguments(*args)
# *args allows a function to accept multiple arguments all values are stored inside a tuple

def calculates_bill(*price):
    total = sum(price)
    return total

print(calculates_bill(100,230,450,58,383,47,90))
print(calculates_bill(342,34,35,665,77))

# 5. keyword variable length argument(**kwargs)
# **kwargs accepts multiple keyword arguments. all values are stored as dictionary

def student_info(**details):
    print(details)
student_info(name="rahul",age=22,course="da",place="ekm")

# question

def shopping_bill(customer,*items,discount = 0):
    print("customer_name:",customer)

    total = sum(items)
    final_amount = total - (total * discount/100)

    print("total:",total)
    print("discount:",discount,"%")
    print("final amount:",final_amount)

shopping_bill("akshay",250,450,700,600,200,discount=10)

# random module is used to generate random values,shuffle list,choose a value from list

import random

# generate a random integer between 1 and 100
print(random.randint(1,100))

# generate a random number between 0 and 1
print(random.random())

# select a random item from a list
student = ["rahul","anandhu","akshay","abhijith","aksa"]
print(random.choice(student))

# shuffle the list randomly
print(random.shuffle(student))
print(student)

# q1

import random
num = random.randint(1,100)

for chance in range(1,6):
    guess = int (input("guess a number between 1 and 100:"))

    if guess == num:
        print("correct guess")
        break
    elif  guess<num:
        print("too low,try a higher number")
    else:
        print("too high,try a lowers number")

    print("chance left:",5 - chance)

else:
    print("game over")
    print("the correct answer was",num)