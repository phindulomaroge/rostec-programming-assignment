
# ==========================================
# ROSTEC TECHNICAL FET COLLEGE
# QUESTION 3: CYLINDER VOLUME CALCULATOR
# ==========================================

import tkinter as tk
from tkinter import messagebox
import math

# Function to calculate cylinder volume
def calculate_volume():

    try:
        # Get radius and height from the user
        radius = float(radius_entry.get())
        height = float(height_entry.get())

        # Check that values are not negative
        if radius < 0 or height < 0:
            messagebox.showerror(
                "Input Error",
                "Radius and height cannot be negative!"
            )
            return

        # Calculate volume using V = pi * r squared * h
        volume = math.pi * radius ** 2 * height

        # Display the answer
        result_entry.delete(0, tk.END)
        result_entry.insert(0, f"{volume:.2f} cm³")

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid numbers!"
        )


# Function to clear all input fields
def clear_fields():

    radius_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    result_entry.delete(0, tk.END)


# Function to exit the program
def exit_program():

    answer = messagebox.askyesno(
        "Exit",
        "Are you sure you want to exit?"
    )

    if answer:
        root.destroy()


# Create main window
root = tk.Tk()
root.title("Cylinder Volume Calculator")
root.geometry("450x400")
root.configure(bg="lightblue")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="CYLINDER VOLUME CALCULATOR",
    font=("Arial", 16, "bold"),
    bg="lightblue"
)
title.pack(pady=20)

# Formula
formula = tk.Label(
    root,
    text="Volume = π × Radius² × Height",
    font=("Arial", 13),
    bg="lightblue"
)
formula.pack(pady=10)

# Radius input
tk.Label(
    root,
    text="Enter Radius (cm):",
    font=("Arial", 11),
    bg="lightblue"
).pack()

radius_entry = tk.Entry(root, font=("Arial", 12))
radius_entry.pack(pady=5)

# Height input
tk.Label(
    root,
    text="Enter Height (cm):",
    font=("Arial", 11),
    bg="lightblue"
).pack()

height_entry = tk.Entry(root, font=("Arial", 12))
height_entry.pack(pady=5)

# Calculate button
tk.Button(
    root,
    text="Calculate Volume",
    width=20,
    command=calculate_volume
).pack(pady=12)

# Result
tk.Label(
    root,
    text="Volume:",
    font=("Arial", 11, "bold"),
    bg="lightblue"
).pack()

result_entry = tk.Entry(
    root,
    font=("Arial", 12),
    justify="center"
)
result_entry.pack(pady=5)

# Clear and Exit buttons
tk.Button(
    root,
    text="Clear",
    width=12,
    command=clear_fields
).pack(pady=5)

tk.Button(
    root,
    text="Exit",
    width=12,
    command=exit_program
).pack(pady=5)

# Run the program
root.mainloop()
