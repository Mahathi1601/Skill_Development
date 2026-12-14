# Week2 - APIs & Python for AI applications

# Day 13 - API Keys , Environment Variables, Error Handling

# API Keys
# unique string used by an API provider to identify or authenticate an application making requests

# API request
import requests
url = "https://api.example.com/weather"
params = {
    "city": "Hyderabad",
    "apikey": "YOUR_API_KEY"
}
response = requests.get(url, params=params)    # API Key is sent as a query parameter
print(response.json()) 

# Some APIs instead expect the key in a request header
headers = {
    "Authorization": "Bearer YOUR_API_KEY"
}


# Environment variables
# values stored outside your python source code that your application can access when it runs
# anyone who can access your src code can see the key so instead store the key outside your source code and read it when needed.
import os
api_key = os.getenv("API_KEY")
print(api_key)


# .env file --> stores environmental variables in a simple key vale format

# STEP 1 : install python-dotenv
pip install python-dotenv

# STEP 2 : create a project folder
# Day13_API_Practice/
# │
# ├── main.py
# ├── .env
# └── .gitignore

# STEP 3 : Add a variable to .env
API_KEY=my_sample_key_123

# STEP 4 : access it in python ( in main.py)
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("API_KEY")
print(api_key)

# STEP 5 : ptotect your .env file
# in .gitignore, write .env


# Error Handling in API Requests

# Common API Errors:-
# 200	OK — request successful
# 201	Created — resource created
# 400	Bad Request
# 401	Unauthorized — authentication required or invalid
# 403	Forbidden
# 404	Resource not found
# 429	Too Many Requests
# 500	Internal Server Error
# 503	Service Unavailable

# Handling errors using try-except
import requests
url = "https://jsonplaceholder.typicode.com/users"
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()   # raises HTTPError for unsuccessful response
    data = response.json()
    print(data)
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Check your internet connection")
except requests.exceptions.HTTPError:
    print("HTTP error:", response.status_code)
except requests.exceptions.RequestException as e:
    print("Something went wrong:", e)

# Practice 

# Part A — Environment variables
# 1. Install python-dotenv.
# 2. Create a .env file.
# 3. Store your name and a sample API key in it.
# 4. Read both values using os.getenv().
# 5. Print the values.
# 6. Try accessing an environment variable that doesn't exist.
# 7. Use an if condition to check whether the API key is available.

# .env
NAME=Mahathi
API_KEY=sample_api_key_12345

# main.py
import os
from dotenv import load_dotenv
load_dotenv()
name = os.getenv("NAME")
api_key = os.getenv("API_KEY")
unknown = os.getenv("UNKNOWN_VARIABLE")
print("Name:", name)
print("API Key:", api_key)
print("Unknown:", unknown)
if api_key:
    print("API key is available")
else:
    print("API key is missing")


# Part B — API error handling
# 1. Send a GET request to a valid API endpoint.
# 2. Print its status code.
# 3. Send a request to an invalid endpoint.
# 4. Handle the HTTP error using try-except.
# 5. Add a timeout to your request.
# 6. Handle connection errors.
# 7. Print an appropriate message for each error.

import requests
url1 = "https://jsonplaceholder.typicode.com/posts/1"
url2 = "https://jsonplaceholder.typicode.com/invalid"
urls = [url1, url2]
for url in urls:
    try:
        response = requests.get(url, timeout=5)
        print("\nURL:", url)
        print("Status Code:", response.status_code)
        response.raise_for_status()
        print("Response:", response.json())
    except requests.exceptions.Timeout:
        print("Error: Request timed out")
    except requests.exceptions.ConnectionError:
        print("Error: Connection failed")
    except requests.exceptions.HTTPError:
        print("Error: HTTP request failed")


# Part C — Combine everything
# Build a Python program that:
# 1. Reads an API key from .env.
# 2. Checks whether the API key exists.
# 3. Sends a GET request to an API requiring authentication.
# 4. Handles invalid API keys.
# 5. Handles timeout and connection errors.
# 6. Displays the API response if successful.
# You can use a weather API for this exercise, but don't expose your actual key.

# .env file
WEATHER_API_KEY=your_actual_api_key

# weather.py
import os
import requests
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("WEATHER_API_KEY")
if not api_key:
    print("API key is missing")
else:
    city = input("Enter city name: ")
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    try:
        response = requests.get(
            url,
            params=params,
            timeout=5
        )
        response.raise_for_status()
        data = response.json()
        print("\nWeather Details")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Weather:", data["weather"][0]["description"])
        print("Humidity:", data["main"]["humidity"], "%")
    except requests.exceptions.Timeout:
        print("Error: Request timed out")
    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to the server")
    except requests.exceptions.HTTPError:
        if response.status_code == 401:
            print("Error: Invalid API key or unauthorized access")
        elif response.status_code == 404:
            print("Error: City not found")
        else:
            print("HTTP Error:", response.status_code)
    except requests.exceptions.RequestException:
        print("Error: Something went wrong with the API request")