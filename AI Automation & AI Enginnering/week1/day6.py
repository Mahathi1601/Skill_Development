# Week1 - Python revision & Programming fundamentals

# Day 6 - File Handling & JSON in Python

# File handling allows us to store information permanently in files and retrieve it whenever we need it.

# opening a file
file = open("filename.txt","mode")
# mode - r , w , a, x

file = open("student.txt","w")
file.write("Name : Aishhh\n")
file.close()

file = open("student.txt","r")
data = file.read()
print(data)
file.close()

file = open("student.txt","a")
file.write("Branch : AIML\n")
file.close()

# better cleaner approach --> automatically closes
with open("student.txt","w") as file:
    file.write("Name : Aishhh\n")
    file.write("Branch : AIML\n")

with open("student.txt", "r") as file:
    print(file.read())

# read() --> reads entire file
# readline() --> reads one line
# readlines() --> returns all lines as list

# JSON --> JavaScript Object Notation
# format used to store and exchange data between applications.
# looks like python dict --> diff is JSON is text based data format whereas dict is python data structure
{
    "name": "Mahathi",
    "age": 20,
    "marks": [85, 90, 78]
}

# import json 
# methods in json
# json.dump()	Write Python data into a JSON file
# json.load()	Read JSON data from a file
# json.dumps()	Convert Python data into a JSON string
# json.loads()	Convert a JSON string into Python data

import json
student = {
    "name" : "Aishhh",
    "age" : 20 , 
    "marks" : [85,90,78,92,88]
}
with open("student.json","w") as file:
    json.dump(student,file,indent=4)

with open("student.json","r") as file:
    data = json.load(file) 
    # converts json file into python dictionary
print(data)
print(data["name"])

result = json.dumps(student)
print(result)
print(type(result))

data = '{"name":"Aishhhh" , "age":20}'
res = json.loads(data)
print(res)
print(type(res))
print(res["name"])

# Error Handling
try:
    with open("unkonown.txt","r") as file:
        data = file.read()
        print(data)
except FileNotFoundError:
    print("File does not exist!")



