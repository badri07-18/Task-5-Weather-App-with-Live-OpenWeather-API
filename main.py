
import os
import requests
from dotenv import load_dotenv
from datetime import datetime

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5"


def get_weather(city):
    url = f"{BASE_URL}/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 404:
            print("City not found. Please try again.")
            return None

        if response.status_code == 401:
            print("Invalid API key. Check your .env file.")
            return None

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        print("Network problem. Check your internet connection.")
        return None


def get_forecast(city):
    url = f"{BASE_URL}/forecast"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        print("Could not retrieve forecast information.")
        return None


def display_weather(data):
    print("\n" + "=" * 45)
    print("          CURRENT WEATHER")
    print("=" * 45)

    print("City:", data.get("name", "Unknown"))

    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]
    wind = data.get("wind", {})

    print("Temperature:", main.get("temp", "N/A"), "°C")
    print("Feels Like:", main.get("feels_like", "N/A"), "°C")
    print("Humidity:", main.get("humidity", "N/A"), "%")
    print("Weather:", weather.get("description", "N/A").title())
    print("Wind Speed:", wind.get("speed", "N/A"), "m/s")

    print("=" * 45)


def display_forecast(data):
    print("\n" + "=" * 65)
    print("                    FIVE-DAY FORECAST")
    print("=" * 65)
    print(f"{'Date':<15}{'Temperature':<18}{'Weather'}")
    print("-" * 65)

    daily_forecasts = {}

    for item in data.get("list", []):
        date = datetime.fromtimestamp(item["dt"]).strftime("%d-%m-%Y")

        # Keep one forecast entry for each date
        if date not in daily_forecasts:
            temperature = item.get("main", {}).get("temp", "N/A")
            description = item.get("weather", [{}])[0].get(
                "description", "N/A"
            ).title()

            daily_forecasts[date] = (temperature, description)

    for date, values in list(daily_forecasts.items())[:5]:
        temperature, description = values
        print(f"{date:<15}{str(temperature) + ' °C':<18}{description}")

    print("=" * 65)


def main():
    print("\n" + "=" * 55)
    print("       INTERN CIRCLE - PROJECT 05")
    print("       WEATHER APP WITH LIVE API")
    print("=" * 55)

    if not API_KEY:
        print("API key missing! Add OPENWEATHER_KEY to your .env file.")
        return

    while True:
        city = input("\nEnter city name (press Enter to quit): ").strip()

        if not city:
            print("Thank you for using the Weather App!")
            break

        weather_data = get_weather(city)

        if weather_data:
            display_weather(weather_data)

            forecast_data = get_forecast(city)

            if forecast_data:
                display_forecast(forecast_data)


if __name__ == "__main__":
    main()
