import tkinter as tk
from tkinter import messagebox
import ctypes

# Hide the console window (only works on Windows)


# BMI calculation formula
def bmi_formula(weight, height):
    return weight / (height ** 2)

# Determine BMI category
def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi <= 24.9:
        return "Normal weight"
    elif 25 <= bmi <= 29.9:
        return "Overweight"
    else:
        return "Obesity"

# When the button is clicked
def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror("Input Error", "Weight and height must be positive numbers.")
            return

        bmi = bmi_formula(weight, height)
        category = bmi_category(bmi)

        result_label.config(text=f"Your BMI is: {bmi:.2f}\nCategory: {category}")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values.")

# Set up the GUI window
root = tk.Tk()
root.title("BMI Calculator - Game Mode")
root.geometry("400x300")
root.configure(bg="black")  # Background to look like a game
root.attributes('-topmost', True)  # Keep window on top
root.focus_force()  # Force focus to the window

# Title
tk.Label(root, text="BMI Calculator", font=("Arial", 18, "bold"), bg="black", fg="white").pack(pady=10)

# Weight input
tk.Label(root, text="Enter your weight (kg):", bg="black", fg="white").pack()
weight_entry = tk.Entry(root)
weight_entry.pack(pady=5)

# Height input
tk.Label(root, text="Enter your height (m):", bg="black", fg="white").pack()
height_entry = tk.Entry(root)
height_entry.pack(pady=5)

# Calculate button
tk.Button(root, text="Calculate BMI", command=calculate_bmi).pack(pady=15)

# Result display
result_label = tk.Label(root, text="", font=("Arial", 12), fg="cyan", bg="black")
result_label.pack(pady=10)

# Run the GUI loop
root.mainloop()
