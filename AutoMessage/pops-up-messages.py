import tkinter as tk
from tkinter import messagebox
import time
import threading

def show_messages():
    messages = [
        "Hello, May! 😊",
        "Keep learning Python!",
        "Automation is fun!",
        "Have a great day! 🌸",
        "You are doing amazing!"
    ]
    for msg in messages:
        if stop_flag[0]:
            break
        messagebox.showinfo("Popup Message", msg)
        time.sleep(0.5)  # short delay between popups

def start_popup():
    stop_flag[0] = False
    thread = threading.Thread(target=show_messages)
    thread.start()

def stop_popup():
    stop_flag[0] = True

# GUI Window
window = tk.Tk()
window.title("Safe Popup Messages")
window.geometry("300x200")

stop_flag = [False]  # Use list to modify inside thread

label = tk.Label(window, text="Popup Message Program", font=("Arial", 14))
label.pack(pady=10)

start_btn = tk.Button(window, text="START", font=("Arial", 12), command=start_popup)
start_btn.pack(pady=5)

stop_btn = tk.Button(window, text="STOP", font=("Arial", 12), command=stop_popup)
stop_btn.pack(pady=5)

window.mainloop()


# How it works

# Press START → popups appear one by one.

# Press STOP → stops showing popups immediately.

# Safe: does not type in other apps, only shows messages.

# You can edit the messages list to show anything you want.