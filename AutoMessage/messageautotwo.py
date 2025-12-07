import time
import pyautogui

print("You have 5 seconds to open Notepad...")
time.sleep(5)

for i in range(5):
    pyautogui.typewrite(f"Hello from Python #{i+1}\n")
    time.sleep(0.3)
