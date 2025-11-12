import sys
from . import api
from . import formatter

def main():
    """Handles command-line arguments and orchestrates weather data retrieval and display."""
    if len(sys.argv) != 2:
        print("Usage: python main.py <city_name>")
        sys.exit(1)

    city = sys.argv[1]
    weather_data = api.get_weather_data(city)
    formatted_report = formatter.format_weather_data(weather_data)
    print(formatted_report)