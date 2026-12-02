#reponsible for running the application
import weather_api
import location
print("Latitude :")
latitude=float(input())
print("Longitude :")
longitude=float(input())
weather=weather_api.get_weather(latitude, longitude)

if weather is None:
    print("Can't get the weather data.")
else:
    place= location.get_location(latitude, longitude)
print("WEATHERIQ")
print("--------------------")
if place is None:
    print("Location data not available.")
else:
 print("Location:", place["city"], place["state"])
 print("Country:", place["country"])
print("District:", place["district"])
print("--------------------")
if weather is None:
   print("weather data is not available.")
else:
 print("Temperature:", weather["temperature"], "°C")
print("Humidity:", weather["relative_humidity"], "%")
print("Wind speed:", weather["wind_speed"], "km/h")