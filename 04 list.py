# 4
 
## List --> it is an ordered mutable collection of elements in python , it is written using square brackets []
## and elements are seperateed using commas.

# my_list = [10,20,30,40,50]
# print(type(my_list)) # <class 'list'>
# print(my_list) # [10, 20, 30, 40, 50]

# #properties of list
# # 1. ordered --> elements maintain their position

# print(my_list[0]) # 10
# print(my_list[-1]) # 50
# print(my_list[0:4]) # [10, 20, 30, 40] slice of the list

# # mutable --> wa can modify list elements with multiple datatypes
# my_list[0] = 100
# print(my_list) # [100, 20, 30, 40, 50]

# # allows duplicates and can have values of multiple datatypes
# details = ["arun",34,23000.78,True,34,"IT"]
# print(details) # ['arun', 34, 23000.78, True, 34, 'IT']

# # dynamic size --> we can add or remove elements from list
# number = [1,2,3,4]
# number.append(5) # add 5 to the end of the list
# print(number) # [1, 2, 3, 4, 5]

##list is slower than tuple
## and list uses more memeory


##list functions and methods

# data = [10,20,30,40,50,60,70]

# data.append(100) # add 100 to the end of the list
# data.insert(0,150) # add 150 at the beginning of the list
# data.extend([200,210,220]) # add multiple elements to the end of the list
# data.remove(150) # remove 150 from the list
# data.pop(0) # remove the first element from the list
# data.pop() # remove the last element from the list
# data.sort(reverse=True) # sort the list in descending order
# data.sort() # sort the list in ascending order
# data.reverse() # reverse the list
# print(data)

# print(len(data)) # 8  total number of elements
# print(max(data)) # 220 highest value
# print(min(data)) # 10 lowest value
# print(sum(data)) # 940 sum of all elements

# # q1 --> find the average mark
# marks = [79,90,80,56,78]
# average = sum(marks)/len(marks)
# print(average) # 76.6

# #q2 --> find the second highest mark
# marks = [79,90,80,56,78]
# marks.sort(reverse = True)
# print(marks)
# print(marks[1]) # 90

# [90,90,88,79,78,56]

# # after removing duplicates
# marks = [79,90,80,56,78,90,90,90,90]
# unique_marks = list(set(marks)) # convert list to set and back to list to remove duplicates
# print(unique_marks) # [56, 78, 79, 80, 90]
# unique_marks.sort(reverse = True)
# second_highest = unique_marks[1]
# print(second_highest) # 80

##q3 extract username rom email

# name = "amal@gmail.com"
# #o/p --> amal

# print(name.split("@")[0]) #o/p --> amal

# #q4 --> check whether a string is palindrome without using conditions
# text = "madam"
# print(text[::-1])
# print(text == text[::-1])
