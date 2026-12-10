# Week2 - APIs & Python for AI applications

# Day 9 - HTTP Methods and Status Codes

# HTTP --> HyperText Transfer Protocol
# communication protocol used to transfer information between clients and servers.

# When you open a website, your browser sends an HTTP request to a server, and the server sends back a response.

# HTTP: Communication without transport encryption.
# HTTPS: HTTP secured using TLS encryption.

# HTTPS Methods --> tell server what action client wants to perform
# Method	Purpose	             
# GET	    Retrieve data	
# POST	    Create data	 
# PUT	    Update data 
# PATCH	    Partially update data	 
# DELETE	Delete data	

# HTTP Status Codes
# Whenever a server responds to a request, it sends a status code.
# 200 --> OK - Request Successful
# 201 --> created - New resource created
# 204 --> no content - successful , no response body
# 400 --> bad request
# 401 --> unauthorized - authentication required or invalid
# 403 --> forbidded - access not allowed
# 404 --> not found
# 500 --> internal server error

# After receiving a request, the server sends a status code indicating the outcome
# Status codes are divided into five categories.
# 1xx --> informational --> Request received; communication continues.
# 2xx --> success  --> Request was successfully processed.
# 3xx --> redirection  --> Further action is needed to complete the request
# 4xx --> client errors  --> There is a problem with the request.
# 5xx --> server errors  --> The server failed to fulfil a valid request.

# REST API
# Representational State Transfer
# architectural style used to design APIs
# use HTTP methods to interact with resources
# exchanges info using JSON

# POSTMAN
# tool that allows you to send API requests and inspect responses without writing python code
# JSONPlaceholder is a fake testing API. These operations simulate changes and do not permanently modify a real database.

# POSTMAN Activity
# Create new HTTP Request
# GET --> https://jsonplaceholder.typicode.com/posts/1
{
    "userId": 1,
    "id": 1,
    "title": "sunt aut facere...",
    "body": "quia et suscipit..."
}
# POST --> https://jsonplaceholder.typicode.com/posts
{
    "title": "Learning APIs",
    "body": "My Day 8 AI Engineering practice",
    "userId": 1
}
# PUT --> https://jsonplaceholder.typicode.com/posts/1
{
    "id": 1,
    "title": "Updated title",
    "body": "Updated content",
    "userId": 1
}
# PATCH --> https://jsonplaceholder.typicode.com/posts/1
{
    "title": "Only title changed"
}
# DELETE --> https://jsonplaceholder.typicode.com/posts/1


# API Request in VS Code

# Step 1 : install the library
# python -m pip install requests

# Step 2: Make your first GET request

# API Request
import requests
url = "https://jsonplaceholder.typicode.com/users"
try:
    response = requests.get(url, timeout=10)
    print("Status Code:", response.status_code)
    print("Response:")
    print(response.text)
except requests.exceptions.Timeout:
    print("Request timed out!")
except requests.exceptions.RequestException as e:
    print("Error:", e)

# Step 3 : First POST Request
# POST Request
import requests
url = "https://jsonplaceholder.typicode.com/posts"
student = {
    "title": "Python Learning",
    "body": "Learning API integration",
    "userId": 1
}
response = requests.post(url, json=student)
print("Status:", response.status_code)
print(response.json())

