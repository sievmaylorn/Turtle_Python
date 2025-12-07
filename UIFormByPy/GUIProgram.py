import tkinter as tk
from tkinter import messagebox

# Create main window
window = tk.Tk()
window.title("My First Python GUI")
window.geometry("300x200")

# Label
label = tk.Label(window, text="Hello May! ❤️", font=("Arial", 14))
label.pack(pady=20)

# Button function
def show_message():
    messagebox.showinfo("Message", "You clicked the button!")

# Button
button = tk.Button(window, text="Click Me", command=show_message)
button.pack()

# Run the window
window.mainloop()
