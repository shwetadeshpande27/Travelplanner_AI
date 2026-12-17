import requests


def get_weather(city):
    """
    Get current weather information using wttr.in.
    """

    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = requests.get(
            url,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        current = data["current_condition"][0]

        weather = {
            "city": city,
            "temperature_c": current["temp_C"],
            "feels_like_c": current["FeelsLikeC"],
            "humidity": current["humidity"],
            "weather_description": current["weatherDesc"][0]["value"],
            "wind_speed_kmph": current["windspeedKmph"]
        }

        return weather

    except Exception as e:

        return {
            "city": city,
            "error": str(e)
        }