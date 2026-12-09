# 3
 

#  tuple --> it is an ordered ,immutable collection of elements, it is written in parenthesis () and elements 
# are separated by commas

# my_tuple = (12,24,67,89,90)
# print(type(my_tuple))  # <class 'tuple'>
# print(my_tuple)  # (12, 24, 67, 89, 90)

# tuple2 =1,2,3,4
# print(type(tuple2))  # <class 'tuple'>
# print(tuple2)  # (1, 2, 3, 4)

# tuple3 = (67,)  # single element tuple
# print(type(tuple3))  # <class 'tuple'>
# print(tuple3)  # (67,)

# list1 = [1,2,3,4]
# print(type(list1))  # <class 'list'>
# print(list1)  # [1, 2, 3, 4]

# properties of tuple
# 1. ordered--> elements maintain their position
# my_tuple = (12,24,67,89,90)
# print(my_tuple[0])  # 12
# print(my_tuple[1])  # 24
# print(my_tuple[2])  # 67
# print(my_tuple[3])  # 89
# print(my_tuple[4])  # 90

# immutable --> cannot modify or remove elements from tuple
# my_tuple = (12,24,67,89,90)
# my_tuple[0] = 100  # TypeError: 'tuple' object does
# my_tuple[5] = 30  # IndexError: tuple index out of range

# duplicates are allowed and can have values of multiple datatypes

# details = (1,"data analytics",38,90.5,True,1,90.5)
# print(details)  # (1, 'data analytics', 38, 90.5, True, 1, 90.5)

# tuple functions

# number = (20,40,70,80,90,60,10)
# print(len(number))  # 7  total number of elements
# print(max(number))  # 90 highest value
# print(min(number))  # 10 lowest value
# print(sum(number))  # 370 sum of all elements

# print(sorted(number,reverse = True)) # desc
# print(sorted(number)) # asc

# names = ("anu","zayan","kiran")
# print(sorted(names)) #asc
# print(sorted(names,reverse=True)) #desc

number = (20,40,70,80,90,60,10)

print(number.count(10))  # 1  count of 10 in tuple
print(number.index(90))  # 4  index of 90 in tuple
print(number[1:5])  # (40, 70, 80, 90) slice of the tuple
