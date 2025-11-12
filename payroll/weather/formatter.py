from datetime import datetime

def format_weather_data(data):
    """Formats raw weather data into a human-readable string."""
    if not data:
        return "Could not retrieve weather information."

    city = data["name"]
    country = data["sys"]["country"]
    temperature = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    description = data["weather"][0]["description"]
    humidity = data["main"]["humidity"]
    wind_speed = data["wind"]["speed"]
    timestamp = datetime.fromtimestamp(data["dt"])

    formatted_string = (
        f"Weather in {city}, {country} ({timestamp.strftime('%Y-%m-%d %H:%M:%S')}):\n"
        f"  Temperature: {temperature}°C (Feels like: {feels_like}°C)\n"
        f"  Conditions: {description.capitalize()}\n"
        f"  Humidity: {humidity}%\n"
        f"  Wind Speed: {wind_speed} m/s"
    )
    return formatted_string