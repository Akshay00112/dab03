
# 10

# day 9


# functions --> it is a block of reusable code that has a name, can take input parameters, can return a value

# type of functions:

# 1. build in functions
# 2. user defined functions
# 3. lambda functions

print("hello")
print(sum([23,45,67]))

# 2. user defined funtions

# syntax
# def function_name(parameters):
#          body
#          return value

def greet(name):
    print("hello welcome back",name)

greet("akshay")

# electricity bill calculation

def electricity_bill(units):
    rate = 5
    bill = units * rate
    return bill

print(electricity_bill(560))


# online shopping discount --> amount :10000 -->apply 10% discount and print the final amount 9000

def online_discount(amount):
    discount = 0.10
    final_amount=amount*(1-discount)
    return final_amount

print(online_discount(10000))

# print vs return

def add(a,b):
    result = a+b
    print(result)

output = add(10,20)
print(output)

def add_num(a,b):
    result_value=a+b
    return result_value

output2=add_num(30,70)
print(output2)
print(output2+300)

# print() --> it is used to show output to the users so we cannot save them to a variable and reuse them
# return --> it is used to send a value back from the function and we can store that value in a variable and reuse them

# 3.lampda funtions --> it is a small anonymous function used for short operations without using def keyword

# syntax lampda arguments : expressions

# it can take any number of arguments but only one expression

def square(x):
    return x ** 2
print(square(3))

square_num = lambda x : x ** 2
print(square_num(5))

discount = lambda price :price * 0.05
print(discount(1000))

# map() --> applies a function to every item in an iterable like list ,tuple etc

number = [1,2,3,4,5]
result_value = list(map(lambda x : x **2,number))
print(result_value)

# filter() --> select elements from an iterable based on a condition

age = [12,18,13,15,28,26,23]
even_age = tuple(filter(lambda x : x%2 == 0 ,age))
print(even_age)

# reduce() --> it is used to apply a function repeatedly to all the elements in an iterable to get
# a single value

from  functools import reduce
salary = [12000,34000,45000,78000]
total_salary = reduce(lambda x,y :x+y,salary)
print(total_salary)

