# Week2 - APIs & Python for AI applications

# Day 10 - JSON and Python Requests

# JSON --> JavaSript Object Notation
# lightweight data format used to store and exchange information between applications
{
    "name": "Mahathi",
    "age": 20,
    "branch": "CSE-AIML",
    "skills": ["Python", "Java", "SQL"],
    "is_student": true
}
# JSON is commonly used in APIs because it is readable and supported by many programming languages

# double quotes for keys and strings
# used true, false and null instead of python's True , False and None

# JSON vs Python dictionaries and lists
# JSON has a similar structure of Python dict, but it is a data interchange format rather than a Python data structure.

# Python dict --> object you can directly work with in python
student = {
    "name": "Mahathi",
    "age": 20,
    "branch": "CSE-AIML"
}
# JSON --> formatted string or document
{
    "name": "Mahathi",
    "age": 20,
    "branch": "CSE-AIML"
}

# nested JSON --> JSON can contain objects inside objects and arrays
{
    "student": {
        "name": "Mahathi",
        "marks": [85, 90, 92],
        "address": {
            "city": "Hyderabad",
            "state": "Telangana"
        }
    }
}

# Python JSON module
# built in library called json
# included with python by default
# import json 
# Function	           Purpose
# json.dumps()	Python object → JSON string
# json.loads()	JSON string → Python object
# json.dump()	Python object → JSON file
# json.load()	JSON file → Python object

# Convert Python dictionary into JSON
import json
student = {
    "name": "Mahathi",
    "age": 20,
    "branch": "CSE-AIML"
}
data = json.dumps(student)
print(data)
print(type(data))

# Convert JSON string into Python dictionary
data = '{"name": "Mahathi", "age": 20}'
student = json.loads(data)
print(student)
print(student["name"])
print(type(student))

# Write JSON into a file
student = {
    "name": "Mahathi",
    "age": 20,
    "branch": "CSE-AIML"
}
with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

# Read JSON from a file
with open("student.json", "r") as file:
    data = json.load(file)
print(data)
print(data["name"])


# Python Requests
# requests --> python library that allows python program to communicate with websites and APIs using HTTP
# requests is not included with python by default

# Step 1 : Install Requests
# pip install requests
# or 
# python -m pip install requests

# Step 2 : Import Library
# import requests

# Step 3 : Understand the response object
# When Python sends a request, the server returns a response object

# Attribute / Method	     Purpose
# response.status_code	   Returns HTTP status code
# response.text	           Returns response as text
# response.json()	       Converts JSON response into Python data
# response.headers     	   Returns response headers
# response.url	           Returns the requested URL

# API Program
import requests
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
print(response.status_code)
data = response.json()
print(data)

# fetch and process API data
import requests
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
users = response.json()
for user in users:
    print("Name:", user["name"])
    print("Email:", user["email"])
    print("City:", user["address"]["city"])
    print("-------------------")


# PRACTICE

# Part A — JSON basics
# 1. Create a dictionary containing your name, age, branch and skills.
# 2. Convert the dictionary into a JSON string using json.dumps().
# 3. Print its data type.
# 4. Convert the JSON string back into a dictionary using json.loads().
# 5. Access and print your branch.
import json
student = {
    "name": "Mahathi",
    "age": 20,
    "branch": "CSE-AIML",
    "skills": ["Python", "Java", "HTML", "CSS"]
}
json_string = json.dumps(student)
print(json_string)
print(type(json_string))
new_student = json.loads(json_string)
print(new_student)
print("Branch:", new_student["branch"])

# Part B — JSON file handling
# 1. Create a dictionary containing five subject marks.
# 2. Store it in marks.json using json.dump().
# 3. Read the file using json.load().
# 4. Calculate the total and percentage from the retrieved marks.
import json
marks = {
    "Python": 90,
    "Java": 85,
    "DBMS": 88,
    "Maths": 92,
    "OS": 80
}
with open("marks.json", "w") as file:
    json.dump(marks, file)
print("Marks saved successfully!")
with open("marks.json", "r") as file:
    retrieved_marks = json.load(file)
print(retrieved_marks)
total = sum(retrieved_marks.values())
percentage = total / len(retrieved_marks)
print("Total Marks:", total)
print("Percentage:", percentage)

# Part C — API data
# Use this endpoint:
# JSONPlaceholder Users APIWrite Python programs to:
# 1. Fetch the users data.
# 2. Print the names of all users.
# 3. Print only the email addresses.
# 4. Print the names and cities of all users.
# 5. Find the user whose ID is 5.
# 6. Count the total number of users.
# 7. Save the fetched user data into users.json.
pip install requests
import requests
import json
# 1
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
users = response.json()
print(users)
# 2 , 3
for user in users:
    print(user["name"])
    print(user["email"])
# 4
for user in users:
    print("Name:", user["name"])
    print("City:", user["address"]["city"])
    print()
# 5 
for user in users:
    if user["id"] == 5:
        print(user)
# 6
print("Total users:", len(users))
# 7
with open("users.json", "w") as file:
    json.dump(users, file, indent=4)
print("Users data saved successfully!")


# check whether the API request was successful before processing its data.
import requests
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
if response.status_code == 200:
    users = response.json()
    for user in users:
        print(user["name"])
else:
    print("Error:", response.status_code)