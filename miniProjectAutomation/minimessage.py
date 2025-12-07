import time

messages = [
    "Hello May! 🌸",
    "Keep learning every day!",
    "You’re doing great!",
    "Stay positive!",
    "Python is fun! 🐍"
]

for msg in messages:
    print("Sending preview:", msg)
    time.sleep(0.5)  # delay to simulate automation


# Explanation

# messages = list of texts

# for msg in messages: loops through each one

# print() shows it (safe preview)

# time.sleep(0.5) waits half a second → looks like automation