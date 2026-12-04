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

# PROGRAM START

#     INITIALIZE

#         Importing the required Python libraries.

#         Create the main application window.

#         Set the window title, dimensions and appearance.

#         Create the widgets needed for the application:
#             - Label describing the pizza diameter.
#             - Entry box is for the diameter.
#             - Label for displaying the results.
#             - Label is for displaying error messages.
#             - Calculate button.
#             - Clear button.
#             - Exit button.

#         Arranging all widgets using the grid geometry manager.

#         Set the initial state of the application:
#             - Entry box is empty.
#             - Results labels are empty.
#             - Error message is hidden or empty.

#         Adding tooltips to provide helpful information about the widgets.

#         Setting up keyboard accessibility:
#             - Enter key activates the Calculate button.
#             - Assign keyboard shortcuts to all three buttons.
#             - Ensure the tab key moves through the controls in a
#               logical order.

#     INPUT

#         When the user enters a pizza diameter and clicks Calculate:

#             Retrieve the value entered in the diameter entry box.


#     PROCESS

#         Check whether the entered value is numeric.

#         IF the entered value is not numeric THEN

#             Display:
#             "ERROR: Please enter a numeric diameter."

#         ELSE

#             Convert the entered value into a number.

#             Check whether the diameter is between 6 and 36 inches.

#             IF the diameter is outside this range THEN

#                 Display:
#                 "ERROR: Diameter must be between 6 and 36 inches."

#             ELSE

#                 Determine the number of pizza slices:

#                     IF diameter is less than 8 THEN
#                         Set number of slices to 4.

#                     ELSE IF diameter is less than 12 THEN
#                         Set number of slices to 6.

#                     ELSE IF diameter is less than 14 THEN
#                         Set number of slices to 8.

#                     ELSE IF diameter is less than 16 THEN
#                         Set number of slices to 10.

#                     ELSE IF diameter is less than 20 THEN
#                         Set number of slices to 12.

#                     ELSE
#                         Set number of slices to 16.

#                 Calculate the radius by dividing the diameter by 2.

#                 Calculate the total pizza area using:
#                     Area = PI multiplied by radius squared.

#                 Calculating the area of each slice by dividing
#                 the total pizza area by the number of slices.

#     OUTPUT

#                 Display the number of slices in a results label.

#                 Display the area of each slice in square inches,
#                 rounded to 2 decimal places.

#                 Clear any previous error message.

#             END OF IF

#         END OF IF

#     CLEAR BUTTON

#         When user clicks Clear:

#             Delete the contents of the diameter entry box.

#             Clear the results labels.

#             Clear any displayed error messages.

#             Return the application to its original state.

#             Set the keyboard focus back to the diameter entry box.

#     EXIT BUTTON


#         When the user clicks Exit:

#             Close the application window.

#             End the program.


# END OF PROGRAM




# ----------------------------------------------------------------------------------------- #




# --------------------------------- INPUT ------------------------------------------------- #

# Importing the tkinter library
import tkinter as tk
import math
# Create the main application window
window = tk.Tk()

# Setting the window title and size
window.title("Pizza Cutting Calculator")
window.geometry("500x350")


# Creating a label for the pizza diameter
diameter_label = tk.Label(window, text="Enter Pizza Diameter (inches):")
diameter_label.grid(row=0, column=0, padx=10, pady=10)


# Creating an entry box for the pizza diameter
diameter_entry = tk.Entry(window)
diameter_entry.grid(row=0, column=1, padx=10, pady=10)


# Creating labels to display the calculation results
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


# Lets the user hit "Enter" to activate the Calculate button
window.bind("<Return>", lambda event: calculate_button.invoke())

# Allow keyboard shortcuts for all three buttons
window.bind("<Alt-c>", lambda event: calculate_button.invoke())
window.bind("<Alt-l>", lambda event: clear_button.invoke())
window.bind("<Alt-x>", lambda event: exit_button.invoke())


# Keep the application window running
window.mainloop()


# ------------------------------------ DESK CHECKS ------------------------------------------- #


# Test 1:
# Input: 14
# Expected result: 10 slices, 15.39 square inches per slice.

# Test 2:
# Input: happy
# Expected result: ERROR: Please enter a numeric diameter.

# Test 3:
# Input: 20
# Expected result: 16 slices, 19.63 square inches per slice.

# Test 4:
# Input: 7.5
# Expected result: 4 slices, 11.04 square inches per slice.

# Test 5:
# Input: 40
# Expected result: ERROR: Diameter must be between 6 and 36 inches.

# Test 6:
# Input: 12
# Expected result: 8 slices, 14.14 square inches per slice.

# Test 7:
# Input: 36
# Expected result: 16 slices, 63.62 square inches per slice.

# ------------------------------------------------------------------------------- #








