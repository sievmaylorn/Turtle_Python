import tkinter as tk

# Create window (form)
window = tk.Tk()
window.title("My Python Form")
window.geometry("400x200")  # width x height

# Add a label
label = tk.Label(window, text="Hello, Sievmay!", font=("Arial", 16))
label.pack(pady=20)  # add padding vertically

# Add an entry (text box)
entry = tk.Entry(window, font=("Arial", 14))
entry.pack()

# Add a button
def button_click():
    label.config(text=f"Hello, {entry.get()}!")

button = tk.Button(window, text="Click Me", font=("Arial", 14), command=button_click)
button.pack(pady=10)

# Run the form
window.mainloop()


