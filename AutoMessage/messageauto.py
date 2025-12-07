import time
import pyautogui

a = 5

while a < 1000:
    pyautogui.typewrite("Hey youuuuu!")
    pyautogui.press("enter")
    a += 1
    time.sleep(0.1)

