# Week2 - APIs & Python for AI applications

# Day 8 - Introduction to APIs and HTTP

# API --> Application Programming Interfaces
# allows two diff applications to communicate with each other

# Process
# 1. Client sends request throught API
# 2. API send it to the server
# 3. Server processes the request and sends response to the client through API
# Request --> API --> Response

# API acts as communication interface between application and server

# Term	    Meaning
# Client	Application sending the request
# Server	Application processing the request
# Request	Message sent by the client
# Response	Message returned by the server

# HTTP --> HyperText Transfer Protocol
# communication protocol used to transfer information between clients and servers.

# When you open a website, your browser sends an HTTP request to a server, and the server sends back a response.

# HTTP: Communication without transport encryption.
# HTTPS: HTTP secured using TLS encryption.

# HTTPS Methods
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

# 1xx --> informational
# 2xx --> success
# 3xx --> redirection
# 4xx --> client errors
# 5xx --> server errors

# REST API
# Representational State Transfer
# architectural style used to design APIs
# use HTTP methods to interact with resources
# exchanges info using JSON

# POSTMAN
# tool that allows you to send API requests and inspect responses without writing python code
# JSONPlaceholder is a fake testing API. It simulates creating data rather than permanently saving it.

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

