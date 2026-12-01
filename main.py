import requests

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 17.385,
    "longitude": 78.4867,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
}

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
except requests.exceptions.Timeout:
    print("Request timed out. Please try again later.")
except requests.exceptions.ConnectionError:
    print("Could not connect to the weather server!")
except requests.exceptions.HTTPError:
    print("HTTP error occurred")
else:
    current=data.get("current")
    if current is None:
        print("Current data is unavailable")
    else:
        temperature = current["temperature_2m"]
        relative_humidity = current["relative_humidity_2m"]
        wind_speed = current["wind_speed_10m"]
        print(temperature)
        print(relative_humidity)
        print(wind_speed)