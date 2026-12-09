# 6


# set -->it is an unordered collection of unique elements,it is used to store multiple items without duplicates

numbers = {1,2,3,4,1,1,1,2,3,4}
print(numbers)                   #{1,2,3,4}
print(type(numbers))             #<class 'set'>

# properties

# unordered --> set elements doesnot have a fixed position and noduplicate values are allowed
# mutable --> we can add or remove elements by functions and methods

items = {"book","bottle"}
items.add("pen")
print(items)

# elements must be immutable
# allowed -->int,float,string,tuple
# not allowed --> list set dictionary

# values = {[1,2],[7,8]}          # TypeError:cannot use 'list'as a set element (unhashable type:'list')
# print(value)

# print(items[0])                 # TypeError:'set' object is not subscriptable

## set funtions and methods

set1 = {1,2,3,4,5,6,7,8}
set1.add(9)
set1.update([100,200,300])
set1.discard(1000)            #remove elements without error if element not found
set1.remove(100)              #remove elements with error if element not found
set1.pop()                    #remove random elements
#set1.clear()                 #remove all elements
print(set1)

# names = {"alan","nihal","anandhu","anu"}
# names.remove("zyan")
# print(names)

# set operations

set1 = {"apple","banana","cherry"}
set2 = {"google","microsoft","apple"}

set3 = set1.union(set2)
print(set3)                #{'microsoft','google','apple','cherry','banana'}

set4= set1.intersection(set2)
print(set4)                #{'apple'}

set5 = set1.difference(set2)
print(set5)                #{'cherry','banana'}

set6 = set1.symmetric_difference(set2)
print(set6)                #{'banana','cherry','microsoft','google'}

# frozenset --> it is an immutable version of a set , like set it contains unique unordered elements
# but the elements are unchangable (elements cannot be add or remove after creating the set)

x = frozenset({1,2,3,4,5,1,2,4,5})
print(x)
print(type(x))        #<class 'frozenset'>

# x.add(10)           #attributeerror:'frozenset' object has no attribute 'add'

# q1

Python_students = {"Nihal","Alan","Anandhu","Parvathy","Ann","Rahul","Meera"}
PowerBI_students = {"Alan","Anandhu","Ann","Vishu","Akhil","Diya","Meera"}

# Students who attended at least one class?
atleast_oneclass = Python_students.union(PowerBI_students)
print(atleast_oneclass)

# Students who have attended both class?
both_class = Python_students.intersection(PowerBI_students)
print(both_class)

# Students who have attended python but not powerBI
python_not_powerbi = Python_students.difference(PowerBI_students)
print(python_not_powerbi)

# Students who have attended PowerBI but not python
powerbi_not_python = PowerBI_students.difference(Python_students)
print(powerbi_not_python)

# Students who attended exactly one class
exactly_oneclass = Python_students.symmetric_difference(PowerBI_students)
print(exactly_oneclass)