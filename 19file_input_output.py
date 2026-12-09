# what if file I/O?
# file input /output in python is used to read data from files and write data into files

# the open() function is ued to open an external file

file = open("sample.txt","r")    # r --> read mode
data = file.read()              # reads the entire contents
print(data)                     # display the contents
file.close()

file = open("sample.txt","r")
data = file.read(12)            # read(12) --> read the first 12 characters
print(data)
file.close()

file = open("sample.txt","r")
data = file.readlines()         # readline() reads one line at a time
print(data)                     # readlines() return a list of lines 
file.close()

# writing into a file
# the write() method is used to write data into a file

file = open("sample.txt","w")
file.write("student name: amal")
file.close()

file = open("sample.txt","w")
lines = [
    "rahul\n",
    "ann\n",
    "nihal\n"
]

file.writelines(lines)
file.close()

# appending data into a file
# the A mode adds new contents without deleting the existing contents

file = open("sample.txt","a")
file.write("\ndata analytics")
file.close()

# file I/O with exception handling

try:
    with open("data.txt","r") as file:
        data = file.read()
        print(data)
except FileNotFoundError:
    print("file does not exist")