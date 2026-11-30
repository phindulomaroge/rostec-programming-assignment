
# QUESTION 3: BASIC CALCULATOR
# This program performs basic mathematical calculations.

import tkinter as tk
from tkinter import messagebox


# Main calculator window
window = tk.Tk()
window.title("Calculator")
window.geometry("350x450")
window.resizable(False, False)

# Variables used by the calculator
display_value = tk.StringVar()
display_value.set("0")

first_number = None
current_operator = None
start_new_number = True


# Function to display numbers
def enter_number(number):
    global start_new_number

    current = display_value.get()

    if start_new_number or current == "0":
        display_value.set(number)
        start_new_number = False
    else:
        display_value.set(current + number)


# Function to enter a decimal point
def enter_decimal():
    global start_new_number

    current = display_value.get()

    if start_new_number:
        display_value.set("0.")
        start_new_number = False
    elif "." not in current:
        display_value.set(current + ".")


# Function to clear the display
def clear_display():
    global first_number, current_operator, start_new_number

    display_value.set("0")
    first_number = None
    current_operator = None
    start_new_number = True


# Function to delete the last digit
def backspace():
    global start_new_number

    current = display_value.get()

    if not start_new_number:
        current = current[:-1]

        if current == "" or current == "-":
            current = "0"

        display_value.set(current)


# Function to change the sign of a number
def change_sign():
    current = float(display_value.get())

    display_value.set(str(-current))


# Function to perform calculations
def calculate():
    global first_number, current_operator, start_new_number

    if first_number is None or current_operator is None:
        return

    second_number = float(display_value.get())

    try:
        if current_operator == "+":
            answer = first_number + second_number

        elif current_operator == "-":
            answer = first_number - second_number

        elif current_operator == "*":
            answer = first_number * second_number

        elif current_operator == "/":
            if second_number == 0:
                messagebox.showerror(
                    "Error", "Cannot divide by zero!"
                )
                clear_display()
                return

            answer = first_number / second_number

        # Display the answer
        display_value.set(str(answer))

        first_number = answer
        current_operator = None
        start_new_number = True

    except ValueError:
        messagebox.showerror("Error", "Invalid calculation!")


# Function to select an operator
def select_operator(operator):
    global first_number, current_operator, start_new_number

    if current_operator is not None and not start_new_number:
        calculate()

    first_number = float(display_value.get())
    current_operator = operator
    start_new_number = True


# Function to quit the calculator
def exit_calculator():
    answer = messagebox.askyesno(
        "Exit",
        "Are you sure you want to quit the calculator?"
    )

    if answer:
        window.destroy()


# Create the menu
menu_bar = tk.Menu(window)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Exit", command=exit_calculator)

menu_bar.add_cascade(label="File", menu=file_menu)
window.config(menu=menu_bar)


# Create the display box
display = tk.Entry(
    window,
    textvariable=display_value,
    font=("Comic Sans MS", 20),
    justify="right",
    state="readonly"
)
display.grid(row=0, column=0, columnspan=4,
             padx=10, pady=15, ipady=10, sticky="nsew")


# Create calculator buttons
buttons = [
    ("C", 1, 0, clear_display),
    ("⌫", 1, 1, backspace),
    ("+/-", 1, 2, change_sign),
    ("-", 1, 3, lambda: select_operator("-")),

    ("1", 2, 0, lambda: enter_number("1")),
    ("2", 2, 1, lambda: enter_number("2")),
    ("3", 2, 2, lambda: enter_number("3")),
    ("+", 2, 3, lambda: select_operator("+")),

    ("4", 3, 0, lambda: enter_number("4")),
    ("5", 3, 1, lambda: enter_number("5")),
    ("6", 3, 2, lambda: enter_number("6")),
    ("×", 3, 3, lambda: select_operator("*")),

    ("7", 4, 0, lambda: enter_number("7")),
    ("8", 4, 1, lambda: enter_number("8")),
    ("9", 4, 2, lambda: enter_number("9")),
    ("÷", 4, 3, lambda: select_operator("/")),

    ("0", 5, 0, lambda: enter_number("0")),
    (".", 5, 1, enter_decimal),
    ("=", 5, 2, calculate)
]


# Add buttons to the calculator window
for (text, row, column, command) in buttons:

    if text == "=":
        button = tk.Button(
            window,
            text=text,
            font=("Comic Sans MS", 14),
            command=command
        )
        button.grid(row=row, column=column,
                    columnspan=2, padx=5, pady=5,
                    sticky="nsew")
    else:
        button = tk.Button(
            window,
            text=text,
            font=("Comic Sans MS", 14),
            command=command
        )
        button.grid(row=row, column=column,
                    padx=5, pady=5, sticky="nsew")


# Make the buttons expand evenly
for row in range(1, 6):
    window.grid_rowconfigure(row, weight=1)

for column in range(4):
    window.grid_columnconfigure(column, weight=1)


# Ask for confirmation when the window close button is clicked
window.protocol("WM_DELETE_WINDOW", exit_calculator)


# Start the calculator program
window.mainloop()
