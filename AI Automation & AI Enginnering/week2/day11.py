# Week2 - APIs & Python for AI applications

# Day 11 - Working with GET Requests in Python

# Understand GET Requests
# A GET request us used to retrieve information from a server
# asks the server to return data without changing the server's stored information.

# 1. Python sends a GET request.
# 2. The server receives the request.
# 3. The server processes it.
# 4. The server sends a response.
# 5. Python reads and processes the returned data.

# Install the requests library
# The requests library makes it easier to send HTTP requests
pip install requests
# check whether it is installed
pip show requests
# import in python
import requests

# GET request
import requests
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
print(response)
print(response.status_code)
print(response.text)

# Attributes of response object
# Attribute	                   Purpose
# response.status_code     Returns HTTP status code
# response.text	           Returns response as text
# response.json()	       Converts JSON response into Python data
# response.headers	       Returns response headers
# response.url	           Returns the requested URL
# response.content	       Returns response content as bytes
import requests
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
print("Status:", response.status_code)
print("URL:", response.url)
print("Headers:", response.headers)
print("Data:", response.json())
data = response.json()
for user in data:
    print(user["name"])
    print(user["email"])
    print(user["address"]["city"])
    print("----------------")

# API returns a list of dictionaries
data = [
    {
        "id": 1,
        "name": "Leanne Graham",
        "email": "Sincere@april.biz"
    },
    {
        "id": 2,
        "name": "Ervin Howell",
        "email": "Shanna@example.com"
    }
]
print(data[0]["name"])
print(data[1]["email"])

# Query parameters
# want only a particular record or filtered results.

# You can also pass query parameters through Python
import requests
url = "https://jsonplaceholder.typicode.com/posts"
params = {
    "userId": 1
}
response = requests.get(url, params=params)
data = response.json()
for post in data:
    print(post["title"])



# PRACTICE QUESTIONS

# Exercise 1 — Fetch all users
# Send a GET request to the users endpoint.
# Print the status code.
# Print all user names.
import requests
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
print("Status Code:", response.status_code)
users = response.json()
for user in users:
    print(user["name"])

# Exercise 2 — Extract user details
# Print each user's name.
# Print their email.
# Print their city.
# Print their company name.
import requests
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
users = response.json()
for user in users:
    print("Name:", user["name"])
    print("Email:", user["email"])
    print("City:", user["address"]["city"])
    print("Company:", user["company"]["name"])
    print("----------------------")

# Exercise 3 — Fetch a particular user
# Fetch user number 5.
# Print their name, email and phone number.
import requests
url = "https://jsonplaceholder.typicode.com/users/5"
response = requests.get(url)
user = response.json()
print("Name:", user["name"])
print("Email:", user["email"])
print("Phone:", user["phone"])

# Exercise 4 — Fetch posts by user
# Use query parameters to retrieve posts belonging to user ID 2.
# Print the post titles.
# Count how many posts were returned.
import requests
url = "https://jsonplaceholder.typicode.com/posts"
params = {
    "userId": 2
}
response = requests.get(url, params=params)
posts = response.json()
for post in posts:
    print(post["title"])
print("Total Posts:", len(posts))

# Exercise 5 — Fetch comments
# Fetch all comments.
# Print the first five comment names.
# Print their email addresses.
import requests
url = "https://jsonplaceholder.typicode.com/comments"
response = requests.get(url)
comments = response.json()
for comment in comments[:5]:
    print("Name:", comment["name"])
    print("Email:", comment["email"])
    print("-------------------")

# Exercise 6 — Create a user search program
# Ask the user to enter a user ID.
# Fetch that user's information.
# Display their name, email, city
import requests
user_id = int(input("Enter User ID: "))
url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
response = requests.get(url)
if response.status_code == 200:
    user = response.json()
    print("Name:", user["name"])
    print("Email:", user["email"])
    print("City:", user["address"]["city"])
else:
    print("User not found!")