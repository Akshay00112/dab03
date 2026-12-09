# 9

# day 7

# controle statements --> looping statements(FOR LOOP,WHILE LOOP)

# while loop is used to repeadly execute a block of code as long as a condition is TRUE,
# it is also called as an entry controlled loop becos the condition is checked befor executing the loop body

# syntax
# while condition: # True
       #statements

# num = 1               # 1 2 3 4 5 6
# while num <= 5:       #  1 <=5 ? True  3<=5? True  4<=5? True 5<=5 ? True  6<=5? false
#     print(num)        # 1 2 3 4 5
#     num += 1          # 1 + 1 = 2, 3 , 4 , 5 , 6
# else:
#     print("Loop completed")

# break in while loop --> the statement immediatly exit the loop even if the condition is True

# while condition:
#    if condition:
#         break

# num = 1                # 1 2 3
# while num <= 5:        # 1 <= 5? True 2<=5? True  3<=5? True
#     if num == 3:       # 1 == 3? False 2 == 3? False 3==3? True
#         break          # -----------------------------------
#     print(num)         # 1 2
#     num +=1            # 1 + 1 = 2 , 3


# continue statement in while loop is used to skip the current iteration and move to the next iteration of the loop
# while condition:
#      if condition:
#          break

# num = 1                # 1 2 3
# while num <= 5:        # 1 <= 5? True 2<=5? True  3<=5? True
#     if num == 3:       # 1 == 3? False 2 == 3? False 3==3? True
#         continue       # skip
#     print(num)         # 1 2
#     num +=1            # 1 + 1 = 2 , 3


# num = 0                # 0 1 2 3 4 5
# while num <= 5:        # 0 <= 5? True 1 <= 5? True 2<=5? True  3<=5? True
#     num += 1           # 1 2 3 4 5
#     if num == 3:       # 1 == 3? False 2 == 3? False 3==3? True
#         continue       # skip
#     print(num)         # 1 2 4 5
# else:
#     print("all products checked except 3")

# while True --> it creates an infinite loop that continues until it is stopped manually 
# or by using break statements

# while True :
#       Print("hello")

# correct_password = "python123"
# while True:
#     password = input("enter your password:")
#     if password == correct_password:
#         print("unlocked")
#         break
#     print("wrong password try again!")


# for loop --> it is used to repeate a block of code for each item in a sequence such as list tuple
# string and rang()

# range() --> it is used to generate a sequence of number it is commonly used in for loop
# range(start,stop,step)

# for variable in sequence:
#        statements

marks = [23,22,21,26,27,28]
updated_marks = []
for m in marks:
    updated_marks.append(m+5)
print(updated_marks)


# range()
for i in range(100,111,2):
    print(i)

fruits = ["Apple","oragne","mango"]
for abc in fruits:
    print(abc)


str1 = "Python"
for s in str1:
    print(s)

# break in for loop
for i in range(5):         # 0 1 2 3 4
    if i == 3:             # 0 == 3?false 1==3?false 2==3?false 3==3?True
        break              # --------------------
    print(i)               # 0 1 2

for i in range(5):         # 0 1 2 3 4
    if i == 3:             # 0 == 3?false 1==3?false 2==3?false 3==3?True
        continue           # skip
    print(i)               # 0 1 2 4

# list comprehension --> it is used to create a list in the shortest form using for loop and if condition
# syntax --> [expression for item in iterable if condition]

even_squares = [num**2 for num in range(1,11) if num % 2 ==0]
print(even_squares)

salary = [25000,50000,60000,70000]
high_salary = [s for s in salary if s>55000]
print(high_salary)

names = ["anandhu","alex"]
upper_case = [name.upper() for name in names]
print(upper_case)

# range(1,11)          # o/p --> 1 3 5 7 9

for i in range(1,11,2):
        print(i,end=" ")

print()
# o/p --> 5 4 3 2 1

for i in range(5,0,-1):
    print(i,end =" ")
print()



#   0 1 2 3 4 
# 0 * * * * *
# 1 * * * * *
# 2 * * * * *
# 3 * * * * *
# 4 * * * * *

for i in range(5):            # rows   0 1 2 3 4 --> 0 1 2 3 
    for j in range(5):        # column 0 1 2 3 4 
        print("*",end=" ")
    print()  

print()
# right angled triangle
# *
# * *
# * * * 
# * * * *
# * * * * *

for i in range(1,6):          # rows 1,2
    for j in range(i):
        print("*",end=" ")
    print()

print()

# * * * * * 
# * * * * 
# * * * 
# * * 
# * 


for i in range(5,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()

#         *      
#       * * 
#     * * *
#   * * * *
# * * * * *
for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()

print()

#     * 
#    * * 
#   * * * 
#  * * * * 
# * * * * *
 
# for i in range(1,6):
#     print(" " * (5 - i),end = " ")
#     for j in range(i):
#         print("*",end=" ")
#     print()

# print()

for i in range(5,0,-1):
    print(" " * (5-i),end=" ")
    for j in range(i):
        print("*",end=" ")
    print()

# count the vowels ,consonents,spaces in a string