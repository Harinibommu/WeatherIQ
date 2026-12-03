import requests

# Gives coordinates of a city using Open-Meteo Geocoding API

def get_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        results = data.get("results")

        if not results:
            return None

        latitude = results[0]["latitude"]
        longitude = results[0]["longitude"]

        return {
            "latitude": latitude,
            "longitude": longitude
        }

    except requests.exceptions.RequestException as e:
        print("Network/API error:")
        return None

    except (ValueError, KeyError, TypeError) as e:
        print("Invalid API response:")
        return None