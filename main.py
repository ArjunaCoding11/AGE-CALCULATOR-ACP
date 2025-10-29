import tkinter as tk
from tkinter import messagebox
from datetime import date, datetime


def calculate_age():
    try:
        dob_str = dob_entry.get()
        dob = datetime.strptime(dob_str, "%d/%m/%Y").date()
        today = date.today()

        # Calculate difference
        years = today.year - dob.year
        months = today.month - dob.month
        days = today.day - dob.day

        # Adjust if the current month/day is before the birth month/day
        if days < 0:
            months -= 1
            prev_month = (today.month - 1) or 12
            prev_year = today.year if today.month != 1 else today.year - 1
            days += (date(prev_year, prev_month + 1, 1) - date(prev_year, prev_month, 1)).days

        if months < 0:
            years -= 1
            months += 12

        messagebox.showinfo("Your Age", f"You are {years} years, {months} months, and {days} days old.")
    
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter the date in DD/MM/YYYY format!")


root = tk.Tk()
root.title("Age Calculator")
root.geometry("350x200")
root.resizable(False, False)

# Labels and Entry
title_label = tk.Label(root, text="Age Calculator")
title_label.pack(pady=10)

dob_label = tk.Label(root, text="Enter your Date of Birth (DD/MM/YYYY):")
dob_label.pack(pady=5)

dob_entry = tk.Entry(root,width=20, justify='center')
dob_entry.pack(pady=5)

# Button
calc_button = tk.Button(root, text="Calculate Age", command=calculate_age, bg="#4CAF50", fg="white")
calc_button.pack(pady=10)

# Run the app
root.mainloop()
