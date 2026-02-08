# Creating GUI to get temperature of a given city

import tkinter as tk 
import requests

def get_temperature():
	city_name = entry_city_name.get()
	api_url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid=8b6d7113ab3e4596ce60a84d019cfde2&units=metric"
	response = requests.get(api_url).json()
	if city_name == "":
		temperature_label.config(text="Please enter a city name.", fg="red")
		return
	if response.get("cod") == 200:
		temperature = response["main"]["temp"]
		temperature_label.config(text = f"Temperature in {city_name} is {temperature} degrees.", fg = "green")
	else:
		temperature_label.config(text = "City not found.", fg = "red")

temperature_window = tk.Tk()
temperature_window.title("Get Temperature")
temperature_window.geometry("600x450")

city_name_label = tk.Label(temperature_window, text = "Enter city name: ")
city_name_label.grid(row = 0, column = 0, pady = 10, padx = 10)

entry_city_name = tk.Entry(temperature_window)
entry_city_name.grid(row = 0, column = 1, pady = 10, padx = 10)

temperature_label = tk.Label(temperature_window, text = "")
temperature_label.grid(row = 1, column = 0, columnspan = 2)

temperature_button = tk.Button(temperature_window, text = "get temperature", command = get_temperature)
temperature_button.grid(row = 2, column = 0, columnspan = 2, padx = 10)

temperature_window.mainloop()