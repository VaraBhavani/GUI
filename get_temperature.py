# Calling an api to get temperature

import requests

city_name = input("Enter city name to get temperature: ")
url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid=8b6d7113ab3e4596ce60a84d019cfde2&units=metric"

response = requests.get(url).json()
if response.get("cod") == 200:
	temperature = response["main"]["temp"]
	print(f"Temperature in {city_name} is {temperature}. ")
else:
	print("City not found. ")
