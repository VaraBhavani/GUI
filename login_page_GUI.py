# Creating GUI for login page

import tkinter as tk 

def login():
	user_name = entry_username.get()
	password = entry_password.get()

	if user_name != "" and password != "":
		login_label.config(text = f"Login successful, Welcome! {user_name}", fg = "green")
	else:
		login_label.config(text = "Login Failed, Please enter valid username and password.", fg = "red")

login_window = tk.Tk()
login_window.title("LOGIN PAGE")
login_window.geometry("600x450")

label_user_name = tk.Label(login_window, text = "Enter Username")
label_user_name.grid(row = 0, column = 0, padx = 10, pady = 10)

entry_username = tk.Entry(login_window)
entry_username.grid(row = 0, column = 1)

label_password = tk.Label(login_window, text = "Enter Password")
label_password.grid(row = 1, column = 0, padx = 10, pady = 10)

entry_password = tk.Entry(login_window)
entry_password.grid(row = 1, column = 1)

login_button = tk.Button(login_window, text = "Login", command = login)
login_button.grid(row = 2, column = 0, columnspan = 2, pady = 15)

login_label = tk.Label(login_window, text = "")
login_label.grid(row = 3, column = 1)

login_window.mainloop()