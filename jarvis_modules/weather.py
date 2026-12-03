import os
import requests

from jarvis_modules.config import DEFAULT_CITY

OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY', '')
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def detect_city():
    """Guess the current city from the public IP address, or None on failure."""
    try:
        import geocoder
        return geocoder.ip('me').city
    except Exception:
        return None


def weather(city=None):
    """Return a spoken-style weather summary for `city`.

    If no city is given, the location is detected from the IP address and
    falls back to JARVIS_DEFAULT_CITY.
    """
    if not OPENWEATHER_API_KEY:
        return "The weather API key is not configured."
    city = city or detect_city() or DEFAULT_CITY
    try:
        response = requests.get(
            BASE_URL,
            params={"q": city, "appid": OPENWEATHER_API_KEY},
            timeout=10,
        )
        data = response.json()
    except (requests.RequestException, ValueError):
        return "Not able to get the weather information right now."
    if str(data.get("cod")) != "200":
        return "Weather information not found."
    temperature = round(data["main"]["temp"] - 273.15)
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]
    return (f"Temperature in {city} is {temperature} degrees celsius, "
            f"humidity is {humidity} percent, weather is {description}")
