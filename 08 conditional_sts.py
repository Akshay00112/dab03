# 8

# day 6

# control statements -->conditional statements and looping statements

# conditional statements --> IF,IF ELSE, IF ELIF ELSE

# mark = int(input("enter your mark:"))
# if mark >= 90:
#     print("A grade")
# elif mark>= 75:
#     print("B grade")
# elif mark>=50:
#     print("C grade")
# else:
#     print("fail")

# if condition():
#  print()

# if condition():
#   print()

# if condition():
#     print()

# odd or even

# num = int(input("enter number:"))
# if num%2 ==0:
#     print("even")
# else:
#     print("odd")

# Predict the output

# x = 10
# if x > 5:
#     print("A")          
# if x > 8:           #Both if conditions are independent
#     print("B")
# else:
#     print("C")


#Both if conditions are independent
# a = 10
# b = 20
# if a > 5 and b < 15:
#     print("Hello")
# elif a > 5 or b < 15 :
#     print("Python")
# else:
#     print("Finish")

# In Python any non zero number is considered as true including negative numbers

# x = -5
# if x:               #if True
#     print("True")
# else :
#     print("False")


# AND is evaluated before OR
# x = 10
# if x > 5 and x < 15 or x == 20:
#     print("yes")
# else:
#     print("no")

str = "i like analytics"

# output
# analytics like i

a=str.split()
a.reverse()
result = " ".join(a)
print(result)
