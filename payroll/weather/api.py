import requests
import json

API_KEY = "YOUR_OPENWEATHERMAP_API_KEY" # Replace with your actual API key
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather_data(city):
    """Fetches weather data from OpenWeatherMap API for a given city."""
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric" # or "imperial" for Fahrenheit
    }
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status() # Raise an exception for HTTP errors
        return json.loads(response.text)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None