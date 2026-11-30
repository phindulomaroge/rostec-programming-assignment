
# ============================================
# ROSTEC TECHNICAL FET COLLEGE
# QUESTION 2: ROSTEC PRE-SCHOOL INFORMATION SYSTEM
# ============================================

import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from datetime import datetime
from tkinter import simpledialog

# Login details (demonstration account)
correct_username = "admin"
correct_password = "1234"

# Main window
root = tk.Tk()
root.title("Rostec Pre-School Information System")
root.geometry("650x450")
root.configure(bg="lightblue")
root.resizable(False, False)

# Variables
child_name = tk.StringVar()
child_surname = tk.StringVar()
child_age = tk.StringVar()
school_fees = tk.StringVar()
food_allowance = tk.StringVar()
total_fees = tk.StringVar()

# ---------------- SPLASH SCREEN ----------------

def show_splash():
    splash = tk.Toplevel(root)
    splash.title("Welcome")
    splash.geometry("400x200")
    splash.configure(bg="lightblue")

    tk.Label(
        splash,
        text="ROSTEC PRE-SCHOOL",
        font=("Comic Sans MS", 20, "bold"),
        bg="lightblue"
    ).pack(pady=25)

    tk.Label(
        splash,
        text="Welcome to our Information System",
        font=("Comic Sans MS", 12),
        bg="lightblue"
    ).pack()

    tk.Button(
        splash,
        text="Continue",
        command=splash.destroy
    ).pack(pady=20)

# ---------------- LOGIN SCREEN ----------------

def login():

    username = username_entry.get()
    password = password_entry.get()

    if username == correct_username and password == correct_password:
        messagebox.showinfo("Login", "Login successful!")
        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)
        open_main_screen()

    else:
        messagebox.showerror(
            "Login Error",
            "Incorrect username or password!"
        )

# ---------------- RESET PASSWORD ----------------

def reset_password():

    global correct_password

    old_password = simpledialog.askstring(
        "Reset Password",
        "Enter your old password:",
        show="*"
    )

    if old_password is None:
        return

    if old_password == correct_password:

        new_password = simpledialog.askstring(
            "New Password",
            "Enter your new password:",
            show="*"
        )

        if new_password:

            correct_password = new_password

            messagebox.showinfo(
                "Password",
                "Password changed successfully!"
            )

    else:
        messagebox.showerror(
            "Password Error",
            "Old password is incorrect!"
        )

# ---------------- MAIN INFORMATION SCREEN ----------------

def open_main_screen():

    login_frame.pack_forget()

    main_frame.pack(fill="both", expand=True)

    root.title("Rostec Pre-School Information System")

# ---------------- CALCULATE FEES ----------------

def calculate_fees():

    try:
        age = float(child_age.get())

        if age < 0:
            messagebox.showerror(
                "Invalid Age",
                "Age cannot be negative."
            )
            return

        # School fees according to age
        if age < 1:
            fees = 1200

        elif age <= 3:
            fees = 1000

        else:
            fees = 800

        # All children pay R200 for food
        food = 200

        # Calculate total amount
        total = fees + food

        school_fees.set(f"R{fees:.2f}")
        food_allowance.set(f"R{food:.2f}")
        total_fees.set(f"R{total:.2f}")

        messagebox.showinfo(
            "Fees Due",
            f"Child: {child_name.get()} {child_surname.get()}\n"
            f"Total fees due: R{total:.2f}"
        )

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter a valid child's age."
        )

# ---------------- PRINT STATEMENT ----------------

def print_statement():

    if not total_fees.get():
        messagebox.showwarning(
            "Statement",
            "Please calculate the fees first."
        )
        return

    statement = f"""
========================================
          ROSTEC PRE-SCHOOL
           PAYMENT STATEMENT
========================================

Date: {datetime.now().strftime('%d/%m/%Y')}

Child Name: {child_name.get()}
Child Surname: {child_surname.get()}
Child Age: {child_age.get()} years

----------------------------------------
School Fees:       {school_fees.get()}
Food Allowance:    {food_allowance.get()}
----------------------------------------
TOTAL FEES DUE:    {total_fees.get()}
========================================

Thank you for choosing Rostec Pre-School.
"""

    # Save statement as a text file
    with open("Rostec_Statement.txt", "w") as file:
        file.write(statement)

    messagebox.showinfo(
        "Statement",
        "Statement saved as Rostec_Statement.txt"
    )

# ---------------- EXIT PROGRAM ----------------

def exit_program():

    answer = messagebox.askyesno(
        "Exit",
        "Are you sure you want to exit the program?"
    )

    if answer:
        root.destroy()

# ---------------- LOGIN INTERFACE ----------------

login_frame = tk.Frame(root, bg="lightblue")
login_frame.pack(fill="both", expand=True)

tk.Label(
    login_frame,
    text="LOGIN USER",
    font=("Comic Sans MS", 18, "bold"),
    bg="lightblue"
).pack(pady=25)

tk.Label(
    login_frame,
    text="Username:",
    font=("Comic Sans MS", 12),
    bg="lightblue"
).pack()

username_entry = tk.Entry(login_frame, font=("Arial", 12))
username_entry.pack(pady=5)

tk.Label(
    login_frame,
    text="Password:",
    font=("Comic Sans MS", 12),
    bg="lightblue"
).pack()

password_entry = tk.Entry(
    login_frame,
    show="*",
    font=("Arial", 12)
)
password_entry.pack(pady=5)

button_frame = tk.Frame(login_frame, bg="lightblue")
button_frame.pack(pady=25)

tk.Button(
    button_frame,
    text="Login",
    width=12,
    command=login
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Reset Password",
    command=reset_password
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Cancel",
    width=12,
    command=lambda: root.destroy()
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="Exit",
    width=12,
    command=exit_program
).grid(row=0, column=3, padx=5)

# ---------------- CHILD INFORMATION INTERFACE ----------------

main_frame = tk.Frame(root, bg="lightblue")

tk.Label(
    main_frame,
    text="ROSTEC PRE-SCHOOL INFORMATION SYSTEM",
    font=("Comic Sans MS", 16, "bold"),
    bg="lightblue"
).pack(pady=15)

details_frame = tk.LabelFrame(
    main_frame,
    text="Child's Details",
    font=("Comic Sans MS", 12, "bold"),
    bg="lightblue",
    padx=15,
    pady=10
)
details_frame.pack(padx=20, pady=5, fill="x")

tk.Label(
    details_frame,
    text="Name:",
    bg="lightblue",
    font=("Comic Sans MS", 11)
).grid(row=0, column=0, sticky="w", pady=5)

tk.Entry(
    details_frame,
    textvariable=child_name,
    width=25
).grid(row=0, column=1, padx=10)

tk.Label(
    details_frame,
    text="Surname:",
    bg="lightblue",
    font=("Comic Sans MS", 11)
).grid(row=1, column=0, sticky="w", pady=5)

tk.Entry(
    details_frame,
    textvariable=child_surname,
    width=25
).grid(row=1, column=1, padx=10)

tk.Label(
    details_frame,
    text="Select Age:",
    bg="lightblue",
    font=("Comic Sans MS", 11)
).grid(row=2, column=0, sticky="w", pady=5)

age_combo = ttk.Combobox(
    details_frame,
    textvariable=child_age,
    values=("0.5", "1", "2", "3", "4", "5", "6"),
    width=22
)
age_combo.grid(row=2, column=1, padx=10)

# ---------------- PAYMENT DETAILS ----------------

payment_frame = tk.LabelFrame(
    main_frame,
    text="Child's Payment Details",
    font=("Comic Sans MS", 12, "bold"),
    bg="lightblue",
    padx=15,
    pady=10
)
payment_frame.pack(padx=20, pady=10, fill="x")

payment_items = [
    ("School Fees:", school_fees),
    ("Food Allowance:", food_allowance),
    ("Total Fees Due:", total_fees)
]

for row, (label, variable) in enumerate(payment_items):

    tk.Label(
        payment_frame,
        text=label,
        bg="lightblue",
        font=("Comic Sans MS", 11)
    ).grid(row=row, column=0, sticky="w", pady=5)

    tk.Entry(
        payment_frame,
        textvariable=variable,
        state="readonly",
        width=20
    ).grid(row=row, column=1, padx=10)

# ---------------- MAIN BUTTONS ----------------

tk.Button(
    main_frame,
    text="Calculate",
    width=15,
    command=calculate_fees
).pack(side="left", padx=25, pady=20)

tk.Button(
    main_frame,
    text="Print Statement",
    width=18,
    command=print_statement
).pack(side="left", padx=10)

tk.Button(
    main_frame,
    text="Exit",
    width=12,
    command=exit_program
).pack(side="left", padx=10)

# Display splash screen
show_splash()

# Start the program
root.mainloop()