# Responsible for running the application

import weather_api
import location
import geocoding
import database

database.initialize_database()
print("City:")
city = input()
try:
    coords = geocoding.get_coordinates(city)

    if coords is None:
        print("We are sorry, we couldn't find the coordinates for the city.")

    else:
        latitude = coords["latitude"]
        longitude = coords["longitude"]

        place = location.get_location(latitude, longitude)
        weather = weather_api.get_weather(latitude, longitude)

        print("\nWEATHERIQ")
        print("--------------------")

        if place is None:
            print("We are sorry, we couldn't find the location.")
        else:
            print(f"City: {place['city']}")
            print(f"State: {place['state']}")
            print(f"District: {place['district']}")
            print(f"Country: {place['country']}")

        print("--------------------")

        if weather is None:
            print("We are sorry, we couldn't find the weather data.")
        else:
            city_name = place["city"] if place is not None else city
            database.save_weather(
    city_name,
    weather["temperature"],
    weather["relative_humidity"]
)
            print(f"Temperature: {weather['temperature']} °C")
            print(f"Relative Humidity: {weather['relative_humidity']} %")
            print(f"Wind Speed: {weather['wind_speed']} km/h")
except Exception as e:
    print("An error occurred while processing the request. Please try again later.", e)