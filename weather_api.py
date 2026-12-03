#responsible for fetching the data
import requests
#this module gives the weather of a city using the open-meteo weather api
def get_weather(latitude,longitude):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again later.")
        return None

    except requests.exceptions.ConnectionError:
        print("Could not connect to the weather server!")
        return None

    except requests.exceptions.HTTPError:
        print("HTTP error occurred")
        return None

    current = data.get("current")

    if current is None:
        return None

    return {
        "temperature": current.get("temperature_2m"),
        "relative_humidity": current.get("relative_humidity_2m"),
        "wind_speed": current.get("wind_speed_10m")
    }