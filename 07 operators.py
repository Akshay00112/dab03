# 7

# Day 6 

# Operators - An operator in python defines what type of action must be between variables.

# eg: 
# a = 10
# b = 20
# c = a + b
# print(c)


# Types of operators :

# 1. Arithmetic operators 
# 2. Comparison (Relational) Operators
# 3. Logical Operator 
# 4. Assignment Operator
# 5. Membership Operator
# 6. Identity Operator
# 7. Bitwise Operator

# 1.arithematic operator --> to perform mathematical operations

# +,-,*,/,//,%,**

print(10/3)           # 3.3333333333333335
print(10//3)          # 3
print(10%3)           # 1
print(2 ** 3)         # 8

# 2.comparison  (relational) operators --> compares the values and return true or false

# == --> compare
# != --> not equal
# >,<,>=,<=

## 3.logical operators - to combain and check conditions
# AND OR NOT

age = 21
cibil = 900

print(age >=23 and cibil >= 750)    #loan approval
print(age >= 23 or cibil >= 750)
is_raining = True
print(not(is_raining))              #false

# 4. assignment operator
# = --> a = 10
# +=,-=,*=,/= ...

mark = 34
mark -= 4
print(mark)


# 5.membership operator --> check whether the value exists in a sequence
# IN and NOT IN

num = [1,2,3,4,5,6,7]
print(100 not in num)

# 6. identity operator --> check two variables refer to the same object in memory

a = [1,2,3]  # object 1
b = [1,2,3]  # object 2
c = a        # (same as object 1)

print(a is b)   #False
print(a is c)   #True
print(a == b)   #True


#7. Bitwise Operator - Peform operations on binary numbers
#  AND &
#  OR  |
#  XOR ^
#  NOT ~

