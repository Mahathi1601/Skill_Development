WEEK 2 :

Weather Information App

Build a command-line application that accepts a city name and displays its current weather information.

How it should work:
1. Ask the user to enter a city name.
2. Find the city's geographical coordinates.
3. Send a GET request to a weather API.
4. Receive weather information in JSON format.
5. Extract the required details.
6. Display the results.
7. Handle invalid city names and API errors.

Use Open-Meteo because its basic public weather endpoints don't require an API key.

API 1: Geocoding API
Converts a city name into geographical coordinates.

API 2: Weather Forecast API
Uses those coordinates to retrieve weather information.


Features
- Search weather information by city name.
- Retrieve geographical coordinates using the Geocoding API.
- Fetch current weather using the Weather Forecast API.
- Display temperature, humidity, feels-like temperature and wind speed.
- Display weather conditions.
- Handle invalid inputs and API errors.
- Implement request timeouts.

Technologies Used
- Python
- Requests library
- REST APIs
- JSON
- Open-Meteo API

Installation
pip install requests

Check Installation
pip show requests

Run the application
python weather_app.py


APIs Used
- Open-Meteo Geocoding API
- Open-Meteo Weather Forecast API

Learning Outcomes
Learned how to make API requests, process JSON responses, work with Python dictionaries, and handle API errors.