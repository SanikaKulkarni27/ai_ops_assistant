import os
import requests
from dotenv import load_dotenv

load_dotenv()

def get_weather(city):
    api_key = os.getenv("WEATHER_API_KEY")
    if not api_key:
        return {"error": "WEATHER_API_KEY not set in .env"}

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    res = requests.get(url, params=params, timeout=10)

    if res.status_code != 200:
        return {"error": f"{res.status_code} {res.text}"}

    data = res.json()

    return {
        "city": city,
        "temperature_c": data["main"]["temp"],
        "description": data["weather"][0]["description"]
    }
