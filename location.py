import requests
#this module gives the location of a city using the openstreetmap nominatim api
def get_location(latitude, longitude):
    url = "https://nominatim.openstreetmap.org/reverse"

    params = {
        "lat": latitude,
        "lon": longitude,
        "format": "jsonv2",
        "addressdetails": 1
    }

    headers = {
        "User-Agent": "WeatherIQ/1.0"
    }

    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()

    except requests.exceptions.RequestException:
        return None

    except ValueError:
        return None

    address = data.get("address", {})
    country = address.get("country", "Unknown")
    state = address.get("state", "Unknown")
    district = address.get("state_district", "Unknown")

    city = (
        address.get("city")
        or address.get("town")
        or address.get("village")
        or address.get("municipality")
        or "Unknown"
    )

    return {
        "city": city,
        "state": state,
        "district": district,
        "country": country
    }