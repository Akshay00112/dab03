# Datatypes
# numeric datatypes --> int, float, complex
#def --> eg: functions and methods

# datatypes
# numeric datatypes --> int, float, complex
#def --> eg: functions and methods



# type casting

# a= 10.678
# print(float(a))

# b=10
# print(int(b))

# age = float(input("enter your age:"))
# print(int(age))

# result = eval("2+3+5")
# print(result)

# string function and methods

# text = "python programming" 

# print(text.upper())
# print(text.lower())
# print(text.capitalize())
# print(text.title())
# print(text.lstrip())
# print(text.rstrip())
# print(text.replace("    "," "))
# print(text.replace("python","sql"))
# print(text.split(" "))

# text2 = ['python','programming']
# print("_".join(text2))

# a="have"
# b="fun"

# c=a+" "+b
# print(c)


# # indexing and slicing

# value = "PYTHON"

# #  P  Y  T  H  O  N
# #  0  1  2  3  4  5    -->positive indexing
# # -6 -5 -4 -3 -2 -1    -->negative indexing

# print(value[0])  # first character
# print(value[5])
# print(value[-2])

# # [start:stop:step]

# print(value[1:3])    # 3rd index
# print(value[-5:-2])

# print(value[::1])   #python
# print(value[::2])   #PTO
# print(value[::3])   #PH

# print(value[::-1])  # reverse the string   nohtyp    
# print(value[::-2])  #nhy
# print(value[::-3])  #nT

product = "shirt-XL-599"

#product_name size and price using indexing and slicing

print(product[0:5]) #shirt
print(product[6:8]) #XL
print(product[9:12]) #599
print(product.split("-")) #['shirt', 'XL', '599']