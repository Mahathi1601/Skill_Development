# Week2 - APIs & Python for AI applications

# Day 12 - POST Requests and Sending Data

# GET - retrieves info from a server
# POST - sends data to a server , often to create a new resource

# POST request structure
# 3 parts
# 1. URL/ Endpoint   --> The address where you send the information.
# 2. Headers  --> Additional information about the request.
# 3. Request body  --> actual data you want to send


# USing PostMan
# new HTTP request -> POST
# use url -->  https://jsonplaceholder.typicode.com/posts
# Open Body -> raw -> JSON
# {
#   "title": "My First API Request",
#   "body": "I am learning Python API development",
#   "userId": 1
# }
# Send
# Observe response & status code


# Send POST request using Python
pip install requests
import requests
url = "https://jsonplaceholder.typicode.com/posts"
data = {
    "title": "Learning APIs",
    "body": "Today I am learning POST requests",
    "userId": 1
}
response = requests.post(url, json=data)
result = response.json()
print(result)
print("Status:", response.status_code)
print("ID:", result["id"])
print("Title:", result["title"])
print("Body:", result["body"])


# data= vs json=
# data =    --> sends form data by default for a dict , useful for form submissions, does not automatically mean JSON
# json =    --> sends JSON data, useful for JSON APIs, automatically serializes the dict as JSON
requests.post(url, data=data)
requests.post(url, json=data)

# Exercise 1 — Create a post
# - Send a POST request to the posts endpoint.
# - Send a title, body and user ID.
# - Print the status code.
# - Print the complete response.
import requests
url = "https://jsonplaceholder.typicode.com/posts"
data = {
    "title" : "Learning",
    "body" : "Day 1 os POST Request.",
    "userId" : 1
}
response = requests.post(url,json=data)
print("Status Code : ",response.status_code)
print("Complete Response : ",response.json())

# Exercise 2 — Extract response details
# - Print the generated ID.
# - Print the title.
# - Print the body.
# - Print the user ID.
result = response.json()
print("Generated ID : ",result["id"])
print("Title : ",result["title"])
print("Body : ",result["body"])
print("User ID : ",result["userId"])


#Exercise 3 — Accept user input**
# Create a program that:
# 1. Accepts a title from the user.
# 2. Accepts a description from the user.
# 3. Sends both to the API.
# 4. Prints the response.
import requests
url = "https://jsonplaceholder.typicode.com/posts"
title = input("enter post title : ")
description = input("Enter post description")
data = {
    "title" : title,
    "body" : description,
    "userId" : 1
}
response = request.post(url,json=data)
print("Response : ",response.json())


# **Exercise 4 — Student registration API**
# Create a dictionary containing:
#- Student name
#- Roll number
#- Branch
#- College name
#Send it using a POST request to:  https://jsonplaceholder.typicode.com/posts
# Print the response.
import requests
url = "https://jsonplaceholder.typicode.com/posts"
student = {
    "student_name": "Mahathi",
    "roll_number": "12345",
    "branch": "CSE-AIML",
    "college_name": "GRIET"
}
response = requests.post(url, json=student)
print("Status Code:", response.status_code)
print("Response:", response.json())


# **Exercise 5 — Handle the response**
# - Check whether the status code is 201.
# - If successful, print `Post created successfully`.
# - Otherwise, print an appropriate error message.
import requests
url = "https://jsonplaceholder.typicode.com/posts"
data = {
    "title": "API Practice",
    "body": "Learning response handling in Python.",
    "userId": 1
}
response = requests.post(url, json=data)
if response.status_code == 201:
    print("Post created successfully")
    print("Response:", response.json())
else:
    print("Error creating post")
    print("Status Code:", response.status_code)