import tkinter as tk
import threading
import time
import pyautogui

running = False  # global flag

def start_typing():
    global running
    running = True
    thread = threading.Thread(target=type_loop)
    thread.start()

def stop_typing():
    global running
    running = False

def type_loop():
    while running:
        pyautogui.typewrite("I miss youuuuuu!I miss youuuuuu!")
        time.sleep(0.3)

# GUI Window
window = tk.Tk()
window.title("Safe Auto Typer")
window.geometry("300x200")

label = tk.Label(window, text="Auto Typer", font=("Arial", 16))
label.pack(pady=10)

start_btn = tk.Button(window, text="START", font=("Arial", 14), command=start_typing)
start_btn.pack(pady=5)

stop_btn = tk.Button(window, text="STOP", font=("Arial", 14), command=stop_typing)
stop_btn.pack(pady=5)

window.mainloop()

# How it works

# When you press START, it will type:

# Hello from Python!


# again and again.

# When you press STOP, it stops immediately.

# You can place your cursor anywhere you want (Notepad, a text editor, etc.)

# VERY SAFE. It will not send messages in real apps unless you intentionally put the cursor there.
