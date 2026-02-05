import tkinter as tk
from tkinter import ttk, colorchooser
import os

SETTINGS_FILE = "settings.txt"

def save_color(color):
    with open(SETTINGS_FILE, "w") as f:
        f.write(color)

def load_and_apply_color():
    if os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, "r") as f:
            color = f.read().strip()
            root.config(bg=color)
            style.configure("TFrame", background=color)

def choose_bg_color():
    color = colorchooser.askcolor(title="Choose Background Color")[1]
    if color:
        root.config(bg=color)
        style.configure("TFrame", background=color)
        save_color(color)

root = tk.Tk()
root.title("Tabbed App with Settings")
root.geometry("400x300")

style = ttk.Style()
style.theme_use('clam') 

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill='both')

tab1 = ttk.Frame(notebook)
notebook.add(tab1, text="Головна")
tk.Label(tab1, text="Введіть ваші дані:", font=("Arial", 12)).pack(pady=10)
tk.Entry(tab1).pack(pady=5)
tk.Button(tab1, text="Надіслати").pack(pady=5)

tab2 = ttk.Frame(notebook)
notebook.add(tab2, text="Налаштування")
tk.Label(tab2, text="Змінити колір фону:", font=("Arial", 12)).pack(pady=20)
tk.Button(tab2, text="Вибрати колір", command=choose_bg_color).pack()

tab3 = ttk.Frame(notebook)
notebook.add(tab3, text="Про програму")
tk.Label(tab3, text="Програма: My Python App\nАвтор: Student\nВерсія: 1.0", font=("Arial", 12)).pack(pady=50)

load_and_apply_color()

root.mainloop()