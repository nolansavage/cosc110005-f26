
import tkinter as tk

# Create the window
window = tk.Tk()

# Give the window a title
window.title("My First Window")

# Set the window size
window.geometry("300x200")

# Display some text
label = tk.Label(window, text="Hello World!")

# Put the text inside the window
label.pack()

# Keep the window open
window.mainloop()
