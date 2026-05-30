import tkinter as tk
import random
import string
from tkinter import messagebox

# Create window
root = tk.Tk()
root.title("Password Generator")
root.geometry("500x400")
root.config(bg="orange")

# Functions
def generate_password():
    length = entry_length.get()
    
    if length == "":
        messagebox.showwarning("Warning", "Enter password length")
        return
    
    try:
        length = int(length)
    except:
        messagebox.showerror("Error", "Length must be a number")
        return

    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    
    entry_password.delete(0, tk.END)
    entry_password.insert(0, password)

def reset_fields():
    entry_name.delete(0, tk.END)
    entry_length.delete(0, tk.END)
    entry_password.delete(0, tk.END)

def accept():
    messagebox.showinfo("Saved", "Password Accepted!")

# Title
title = tk.Label(root, text=":PASSWORD GENERATOR:", font=("Arial", 16, "bold"),
                 bg="orange", fg="blue")
title.pack(pady=10)

# Username
tk.Label(root, text="Enter User Name:", bg="orange", font=("Arial", 12)).pack()
entry_name = tk.Entry(root, width=30)
entry_name.pack(pady=5)

# Password Length
tk.Label(root, text="Enter Password Length:", bg="orange", font=("Arial", 12)).pack()
entry_length = tk.Entry(root, width=30)
entry_length.pack(pady=5)

# Generated Password
tk.Label(root, text="Generated Password:", bg="orange", font=("Arial", 12)).pack()
entry_password = tk.Entry(root, width=30)
entry_password.pack(pady=5)

# Buttons
tk.Button(root, text="GENERATE PASSWORD", bg="lightgreen",
          command=generate_password).pack(pady=10)

tk.Button(root, text="ACCEPT", bg="white",
          command=accept).pack(pady=5)

tk.Button(root, text="RESET", bg="white",
          command=reset_fields).pack(pady=5)

# Run app
root.mainloop()