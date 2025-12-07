import tkinter as tk

def click_button(value):
    entry_var.set(entry_var.get() + str(value))

def clear_entry():
    entry_var.set("")

def calculate():
    try:
        result = eval(entry_var.get())
        entry_var.set(str(result))
    except:
        entry_var.set("Error")

# Create main window
window = tk.Tk()
window.title("Simple Calculator")
window.geometry("300x400")

# Entry (where numbers show)
entry_var = tk.StringVar()
entry = tk.Entry(window, textvariable=entry_var, font=("Arial", 18), bd=5, relief="ridge", justify="right")
entry.pack(fill="both", ipadx=8, ipady=10, pady=10, padx=10)

# Buttons
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

for row in buttons:
    frame = tk.Frame(window)
    frame.pack(expand=True, fill="both")
    for button in row:
        if button == "=":
            b = tk.Button(frame, text=button, font=("Arial", 18), command=calculate)
        else:
            b = tk.Button(frame, text=button, font=("Arial", 18), command=lambda x=button: click_button(x))
        b.pack(side="left", expand=True, fill="both")

# Clear button
clear_btn = tk.Button(window, text="C", font=("Arial", 18), bg="red", fg="white", command=clear_entry)
clear_btn.pack(expand=True, fill="both", padx=10, pady=5)

# Run the GUI
window.mainloop()
