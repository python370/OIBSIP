import random
import string
import tkinter as tk
from tkinter import messagebox

def generate_password(length, use_letters, use_digits, use_symbols):
    characters_pool = ""

    if use_letters:
        characters_pool += string.ascii_letters
    if use_digits:
        characters_pool += string.digits
    if use_symbols:
        characters_pool += string.punctuation

    if not characters_pool:
        return None  # No character types selected

    return ''.join(random.choice(characters_pool) for _ in range(length))

def on_generate():
    try:
        length = int(length_entry.get())
        if length <= 0:
            raise ValueError

        use_letters = letters_var.get()
        use_digits = digits_var.get()
        use_symbols = symbols_var.get()

        password = generate_password(length, use_letters, use_digits, use_symbols)

        if password is None:
            messagebox.showerror("Error", "Please select at least one character type.")
        else:
            result_entry.delete(0, tk.END)
            result_entry.insert(0, password)

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid positive number for password length.")

# GUI Setup
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x300")
root.resizable(False, False)

# Length input
tk.Label(root, text="Password Length:").pack(pady=5)
length_entry = tk.Entry(root)
length_entry.pack(pady=5)

# Checkboxes
letters_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=False)

tk.Checkbutton(root, text="Include Letters (a-z, A-Z)", variable=letters_var).pack(anchor='w', padx=20)
tk.Checkbutton(root, text="Include Digits (0-9)", variable=digits_var).pack(anchor='w', padx=20)
tk.Checkbutton(root, text="Include Symbols (!@#$%^&*)", variable=symbols_var).pack(anchor='w', padx=20)

# Generate button
tk.Button(root, text="Generate Password", command=on_generate).pack(pady=10)

# Result display
tk.Label(root, text="Generated Password:").pack(pady=5)
result_entry = tk.Entry(root, width=40)
result_entry.pack(pady=5)

# Run the GUI
root.mainloop()
