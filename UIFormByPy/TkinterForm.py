import tkinter as tk

window = tk.Tk()
window.title("My Form")
window.geometry("300x200")

label = tk.Label(window, text="Hello Python GUI")
label.pack()

button = tk.Button(window, text="Click Me")
button.pack()

window.mainloop()
