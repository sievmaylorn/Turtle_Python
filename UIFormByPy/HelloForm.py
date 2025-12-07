import tkinter as tk
from tkinter import messagebox

# Create window
window = tk.Tk()
window.title("Hello Form")
window.geometry("200x150")  # width x height

# Button click function
def on_click():
    messagebox.showinfo("Hello", "Hello from Python!")

# Create button
button = tk.Button(window, text="Click Me", command=on_click)
button.pack(pady=50)

# Run the window
window.mainloop()
