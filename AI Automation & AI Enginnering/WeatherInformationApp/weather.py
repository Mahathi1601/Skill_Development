import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

def get_city_coordinates(city):
    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    try:
        response = requests.get(
            GEO_URL,
            params=params,
            timeout=10
        )
        response.raise_for_status()
        data = response.json()

        if not data.get("results"):
            print("\nCity not found. Please enter a valid city name.")
            return None

        city_data = data["results"][0]
        latitude = city_data["latitude"]
        longitude = city_data["longitude"]
        city_name = city_data["name"]
        country = city_data.get("country", "Unknown")

        return latitude, longitude, city_name, country

    except requests.exceptions.Timeout:
        print("\nRequest timed out. Please try again.")
    except requests.exceptions.ConnectionError:
        print("\nUnable to connect. Check your internet connection.")
    except requests.exceptions.HTTPError:
        print("\nGeocoding API returned an HTTP error.")
    except ValueError:
        print("\nUnable to read the API response.")

    return None


def get_weather(latitude, longitude):

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m",
            "weather_code"
        ],
        "timezone": "auto"
    }

    try:
        response = requests.get(
            WEATHER_URL,
            params=params,
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        current = data["current"]
        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        feels_like = current["apparent_temperature"]
        wind_speed = current["wind_speed_10m"]
        weather_code = current["weather_code"]
        observation_time = current["time"]

        return (
            temperature,
            humidity,
            feels_like,
            wind_speed,
            weather_code,
            observation_time
        )
    except requests.exceptions.Timeout:
        print("\nWeather request timed out.")
    except requests.exceptions.ConnectionError:
        print("\nUnable to connect. Check your internet connection.")
    except requests.exceptions.HTTPError:
        print("\nWeather API returned an HTTP error.")
    except (ValueError, KeyError, TypeError):
        print("\nUnable to process the weather API response.")

    return None

def get_weather_condition(code):

    weather_conditions = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        56: "Freezing drizzle",
        57: "Dense freezing drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        66: "Light freezing rain",
        67: "Heavy freezing rain",
        71: "Slight snowfall",
        73: "Moderate snowfall",
        75: "Heavy snowfall",
        77: "Snow grains",
        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        85: "Slight snow showers",
        86: "Heavy snow showers",
        95: "Thunderstorm",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail"
    }

    return weather_conditions.get(code, "Unknown weather condition")


def main():

    print("=" * 45)
    print("       WEATHER INFORMATION APP")
    print("=" * 45)
    city = input("\nEnter city name: ").strip()

    if not city:
        print("\nCity name cannot be empty.")
        return

    print("\nFetching city information...")
    city_info = get_city_coordinates(city)
    if city_info is None:
        return
    latitude, longitude, city_name, country = city_info
    print("Fetching weather information...")
    weather_info = get_weather(latitude, longitude)
    if weather_info is None:
        return
    (
        temperature,
        humidity,
        feels_like,
        wind_speed,
        weather_code,
        observation_time
    ) = weather_info
    condition = get_weather_condition(weather_code)
    print("\n" + "=" * 45)
    print("           CURRENT WEATHER")
    print("=" * 45)
    print(f"City              : {city_name}")
    print(f"Country           : {country}")
    print(f"Date and Time     : {observation_time}")
    print(f"Weather Condition : {condition}")
    print(f"Temperature       : {temperature} °C")
    print(f"Feels Like        : {feels_like} °C")
    print(f"Humidity          : {humidity} %")
    print(f"Wind Speed        : {wind_speed} km/h")
    print("=" * 45)
    print("       Thank you for using our app!")
    print("=" * 45)

if __name__ == "__main__":
    main()
