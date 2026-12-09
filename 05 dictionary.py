# 5


# dictionary -->it is a collection of key value pairs used to store data in an organised way
# each key be unique and these keys are used to access values

student101 = {
    "name":"midhun",
    "age":21,
    "course":"data analytics",
    "marks":[89,90,78,97,99]
}

print(type(student101))
print(student101)

# properties

# dictionary --> mutable (dictionary elements can be changed after creation)
student101["age"]=22
print(student101)

# keys must be unique

data = {
    "name":"midhun",
    "name":"abhi"
}
print(data)   # {'name':'abhi'}

# values can be duplicate

data = {
    "name":"midhun",
    "name1":"midhun"
}
print(data)    #{'name':'midhun',name1':'midhun'}

# keys must be mutable datatypes and values can be of any datatypes

# allowed -->string,number,tuples
# not allowed --> list,dictionary,set

data = {
    "value":56,
    1:"data science",
    (1.345,1.567):"india"
}
print(data)

# dictionary methods

student101 = {
    "name":"midhun",
    "age":21,
    "course":"data analytics",
    "marks":[89,90,78,97,99]
}
print(student101.keys())      # get all keys
print(student101.values())    # get all values
print(student101.items())

# to access a valuefrom dictionary
print(student101["age"])
print(student101.get("age"))

# to update a value from dictionary
student101["age"]=22
student101.update({"course":"data science"})
print(student101)

# to remove a value from dictionary

student101.pop("marks")      # removes a specific key
student101.popitem()         # removes the last item
student101.clear()           # removes all items
print(student101)


# q1 --> find the highest mark

marks={
    "midhun":90,
    "abhi":80,
    "rahul":85,
    "alan":100
}

print(max(marks.values()))    

inventory = {
    "rice":25,
    "milk":10,
    "bread":15
}

# milk --> 25
# bread --> 10
# rice = 50 milk = 35 bread = 25
inventory["milk"] += 25
inventory["bread"]+= 10
print(inventory)