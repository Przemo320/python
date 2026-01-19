import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageOps
import numpy as np
from tensorflow.keras.models import load_model

# Wczytaj model
model = load_model("mnist_model.h5")

# Parametry płótna
CANVAS_SIZE = 280
IMG_SIZE = 28

# Inicjalizacja głównego okna
root = tk.Tk()
root.title("Rozpoznawanie cyfr")
root.geometry("400x450")
root.configure(bg="#2e2e2e")

# Styl przycisków
style = ttk.Style()
style.theme_use("clam")
style.configure("TButton",
                font=("Segoe UI", 12),
                padding=10,
                foreground="white",
                background="#007acc")

# Canvas do rysowania
canvas = tk.Canvas(root, width=CANVAS_SIZE, height=CANVAS_SIZE, bg="black", cursor="cross")
canvas.pack(pady=10)

last_x, last_y = None, None

def paint(event):
    global last_x, last_y
    x, y = event.x, event.y
    if last_x and last_y:
        canvas.create_line(last_x, last_y, x, y, width=20, fill="white", capstyle=tk.ROUND, smooth=True)
    last_x, last_y = x, y

def reset_coords(event):
    global last_x, last_y
    last_x, last_y = None, None

canvas.bind("<B1-Motion>", paint)
canvas.bind("<ButtonRelease-1>", reset_coords)

# Czyszczenie płótna
def clear():
    canvas.delete("all")

# Rozpoznawanie cyfry
def predict():
    canvas.postscript(file="image.eps")
    img = Image.open("image.eps").convert("L")
    img = ImageOps.invert(img)
    img = img.resize((IMG_SIZE, IMG_SIZE))
    img = np.array(img) / 255.0
    img = img.reshape(1, IMG_SIZE, IMG_SIZE, 1)

    pred = model.predict(img)
    digit = np.argmax(pred)
    confidence = np.max(pred)

    result_label.config(text=f"Rozpoznano: {digit} (pewność: {confidence:.2f})")

# Przyciski
button_frame = tk.Frame(root, bg="#2e2e2e")
button_frame.pack(pady=10)

clear_btn = ttk.Button(button_frame, text="Wyczyść", command=clear)
clear_btn.grid(row=0, column=0, padx=10)

predict_btn = ttk.Button(button_frame, text="Rozpoznaj", command=predict)
predict_btn.grid(row=0, column=1, padx=10)

# Wynik
result_label = tk.Label(root, text="Narysuj cyfrę", font=("Segoe UI", 14), fg="white", bg="#2e2e2e")
result_label.pack(pady=10)

root.mainloop()