import weather_api
weather=weather_api.get_weather()

if weather is None:
    print("Can't get the weather data.")
else:
    print(weather)