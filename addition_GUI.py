# Create GUI for addition of 2 numbers

import tkinter as tk

def add_numbers():
	try:
		num1 = float(entry1.get())
		num2 = float(entry2.get())
		result = num1 + num2
		result_label.config(text = f"Result: {result}")
	except ValueError:
		result_label.config(text = "Please enter valid numbers")

addition_window = tk.Tk()
addition_window.title("Addition of two numbers")
addition_window.geometry("600x350")

label_1 = tk.Label(addition_window, text = "Enter first number to add")
label_1.grid(row = 0, column = 0, padx = 10, pady = 5)
entry1 = tk.Entry(addition_window)
entry1.grid(row = 0, column = 1)

label_2 = tk.Label(addition_window, text = "Enter second number to add")
label_2.grid(row = 1, column = 0)
entry2 = tk.Entry(addition_window)
entry2.grid(row = 1, column = 1)

button = tk.Button(addition_window, text = "Add", command = add_numbers)
button.grid(row = 2, column = 0, columnspan = 2, pady = 10)

result_label = tk.Label(addition_window, text = "Result: ")
result_label.grid(row = 3, column = 0, columnspan = 2)

addition_window.mainloop()