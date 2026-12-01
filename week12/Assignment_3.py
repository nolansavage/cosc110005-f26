# MAIN INFORMATION
# Course: COSC 1100-05
# Name: Assignment 3 - Pizza Cutting GUI Application
# Author: Nolan Savage
# Date: 2026-12-1
# Group: (individual)


# --------------------------------- PROGRAM DESCRIPTION ----------------------------------- #

# My program will allow the user to enter in the diameter of a pizza
# and then calculate the number of slices the pizza can be cut into.
# It will also calculate and display the area of each slice. The program
# will be using a built in python library called tkinter. It is a graphical
# user interface.


# --------------------------------- MY PSEUDOCODE ---------------------------------------- #




# ----------------------------------------------------------------------------------------- #




# --------------------------------- INPUT ------------------------------------------------- #

# Importing the tkinter library
import tkinter as tk
import math
# Create the main application window
window = tk.Tk()

# Setting the window title and size
window.title("Pizza Cutting Calculator")
window.geometry("400x250")


# Creating a label for the pizza diameter
diameter_label = tk.Label(window, text="Enter Pizza Diameter (inches):")
diameter_label.grid(row=0, column=0, padx=10, pady=10)


# Create an entry box for the pizza diameter
diameter_entry = tk.Entry(window)
diameter_entry.grid(row=0, column=1, padx=10, pady=10)


# Create labels to display the calculation results
slices_result_label = tk.Label(window, text="")
slices_result_label.grid(row=1, column=0, columnspan=2, pady=5)

area_result_label = tk.Label(window, text="")
area_result_label.grid(row=2, column=0, columnspan=2, pady=5)


# Create a label for displaying error messages
error_message_label = tk.Label(window, text="")
error_message_label.grid(row=3, column=0, columnspan=2, pady=5)



# ----------------------------------------------------------------------------------------- #


# --------------------------------- PROCESS ----------------------------------------------- #


# Function to calculate the pizza slices and area
def calculate_pizza():

    # Get the diameter entered by the user
    diameter = diameter_entry.get()

    # Check if the diameter is a number
    try:
        diameter = float(diameter)

    except ValueError:
        error_message_label.config(
            text="ERROR: Please enter a numeric diameter."
        )
        slices_result_label.config(text="")
        area_result_label.config(text="")
        return

    # Check if the diameter is between 6 and 36 inches
    if diameter < 6 or diameter > 36:
        error_message_label.config(
            text="ERROR: Diameter must be between 6 and 36 inches."
        )
        slices_result_label.config(text="")
        area_result_label.config(text="")
        return

    # Determine how many slices the pizza needs
    if diameter < 8:
        number_of_slices = 4

    elif diameter < 12:
        number_of_slices = 6

    elif diameter < 14:
        number_of_slices = 8

    elif diameter < 16:
        number_of_slices = 10

    elif diameter < 20:
        number_of_slices = 12

    else:
        number_of_slices = 16

    # Calculate the radius and total pizza area
    radius = diameter / 2
    pizza_area = math.pi * radius ** 2

    # Calculate the area of each slice
    slice_area = pizza_area / number_of_slices

    # Display the results
    error_message_label.config(text="")

    slices_result_label.config(
        text=f'A {diameter}" pizza is cut into {number_of_slices} slices.'
    )

    area_result_label.config(
        text=f'Each slice has an area of {slice_area:.2f}" squared.'
    )


# Function to clear the form
def clear_form():

    # Remove anything entered in the diameter box
    diameter_entry.delete(0, tk.END)

    # Clear the result and error messages
    slices_result_label.config(text="")
    area_result_label.config(text="")
    error_message_label.config(text="")

    # Put the cursor back in the diameter entry box
    diameter_entry.focus()

# ------------------------------------------------------------------------------------- #


# --------------------------------- OUTPUT -------------------------------------- #

# Importing Hovertip to provide helpful descriptions
from idlelib.tooltip import Hovertip


# Creating the Calculate button
calculate_button = tk.Button(
    window,
    text="Calculate",
    command=calculate_pizza
)
calculate_button.grid(row=4, column=0, padx=10, pady=15)


# Creating the Clear button
clear_button = tk.Button(
    window,
    text="Clear",
    command=clear_form
)
clear_button.grid(row=4, column=1, padx=10, pady=15)


# Creating the Exit button
exit_button = tk.Button(
    window,
    text="Exit",
    command=window.destroy
)
exit_button.grid(row=5, column=0, columnspan=2, pady=5)


# Adding helpful tooltips to the entry box and buttons
Hovertip(diameter_entry, "Enter a pizza diameter between 6 and 36 inches.")
Hovertip(calculate_button, "Calculate the pizza slices and area.")
Hovertip(clear_button, "Clear the form and start a new calculation.")
Hovertip(exit_button, "Close the pizza calculator.")


# Allow the Enter key to activate the Calculate button
window.bind("<Return>", lambda event: calculate_button.invoke())

# Allow keyboard shortcuts for all three buttons
window.bind("<Alt-c>", lambda event: calculate_button.invoke())
window.bind("<Alt-l>", lambda event: clear_button.invoke())
window.bind("<Alt-x>", lambda event: exit_button.invoke())


# Keep the application window running
window.mainloop()


# ------------------------------------------------------------------------------- #