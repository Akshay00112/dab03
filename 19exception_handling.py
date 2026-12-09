# exception handling --> it is used to handle errors that occurs while a program is running , so the 
# program doesn't crash unexpectedly

# entering text instead of a nummber
# dividing a number by zero
# accessing an invalid list index

a = 10
b = 0
try:
    print(a/b)
except:
    print("cannot divide by zero")

print("program commpleted")
print("go to next")

#example 1 --> zerodivision error

a = int(input("enter number1: "))
b = int(input("enter nummber2: "))

try:
    result = a/b
    print(result)
except ZeroDivisionError:
    print("divison by zer is not allowed")

# example 2 --> value error

try:
    age = int(input("enter your age:"))
    print("the age is",age)
except ValueError:
    print("please enter a valid age")

# example 3 --> multiple except block

try:
    a = int(input("enter num1: "))
    b = int(input("enter num2: "))

    result = a/b
    print("result: ",result)

except ValueError:
    print("please enter a valid number")

except ZeroDivisionError:
    print("you cannot divide by zero")

else:
    print("no error occured")

finally:
    print("program completed")