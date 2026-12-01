
# -----------------------------------------
# MY FIRST TKINTER PROGRAM
# -----------------------------------------

import tkinter as tk

# CREATE THE MAIN WINDOW
window = tk.Tk()

# WINDOW SETTINGS
window.title("My Tkinter Playground")
window.geometry("500x400")

# CREATE A LABEL
title_label = tk.Label(
    window,
    text="Welcome to Tkinter! What is your name?:)",
    font=("Arial", 20)
)

# PLACE THE LABEL
title_label.pack(pady=20)

# CREATE A TEXT BOX
name_input = tk.Entry(window, width=30)

# PLACE THE TEXT BOX
name_input.pack(pady=10)

# FUNCTION THAT RUNS WHEN BUTTON IS CLICKED
def say_hello():
    name = name_input.get()
    message_label.config(text="Hello " + name + "!")

# CREATE A BUTTON
hello_button = tk.Button(
    window,
    text="Click Me!",
    command=say_hello
)

# PLACE THE BUTTON
hello_button.pack(pady=10)

# CREATE ANOTHER LABEL
message_label = tk.Label(
    window,
    text="Your message will appear here.",
    font=("Arial", 12)
)

message_label.pack(pady=20)

# KEEP THE WINDOW RUNNING
window.mainloop()
