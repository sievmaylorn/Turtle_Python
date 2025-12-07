import tkinter as tk
from tkinter import messagebox

# Function to check login
def check_login():
    username = entry_username.get()
    password = entry_password.get()
    
    # Simple demo login check
    if username == "May" and password == "1234":
        messagebox.showinfo("Login", "Login Successful! ✅")
    else:
        messagebox.showerror("Login", "Incorrect Username or Password ❌")

# Create main window
window = tk.Tk()
window.title("Login Form")
window.geometry("300x200")

# Labels
tk.Label(window, text="Username:", font=("Arial", 12)).pack(pady=5)
entry_username = tk.Entry(window, font=("Arial", 12))
entry_username.pack(pady=5)

tk.Label(window, text="Password:", font=("Arial", 12)).pack(pady=5)
entry_password = tk.Entry(window, font=("Arial", 12), show="*")
entry_password.pack(pady=5)

# Login button
login_btn = tk.Button(window, text="Login", font=("Arial", 12), command=check_login)
login_btn.pack(pady=10)

window.mainloop()


# How it works

# Enter Username and Password

# Click Login

# It checks your input:

# Correct: "May" / "1234" → shows Login Successful

# Wrong: shows Incorrect Username or Password

# show="*" hides the password as you type