import tkinter as tk
from PIL import Image, ImageTk  # Pillow library

# Create main window
window = tk.Tk()
window.title("Cutie Cat")
window.geometry("400x400")

# Load image (make sure you have an image named "example.jpg" in the same folder)
image = Image.open("D:/M6-Y2/Python/Turtle Python/UIFormByPy/cat.jpg")
image = image.resize((300, 300))  # Resize to fit window
photo = ImageTk.PhotoImage(image)

# Label to display image
label = tk.Label(window, image=photo)
label.pack(pady=20)

window.mainloop()
