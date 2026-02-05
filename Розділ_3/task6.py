import tkinter as tk
from tkinter import filedialog, messagebox

is_modified = False

def mark_modified(event=None):
    global is_modified
    is_modified = True

def open_file():
    global is_modified
    filepath = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if filepath:
        txt_edit.delete(1.0, tk.END)
        with open(filepath, "r", encoding="utf-8") as input_file:
            text = input_file.read()
            txt_edit.insert(tk.END, text)
        window.title(f"Notepad - {filepath}")
        is_modified = False

def save_file():
    global is_modified
    filepath = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
    if filepath:
        with open(filepath, "w", encoding="utf-8") as output_file:
            text = txt_edit.get(1.0, tk.END)
            output_file.write(text)
        window.title(f"Notepad - {filepath}")
        is_modified = False

def on_closing():
    if is_modified:
        if messagebox.askyesno("Увага", "Є незбережені зміни. Вийти без збереження?"):
            window.destroy()
    else:
        window.destroy()

window = tk.Tk()
window.title("Notepad")
window.geometry("800x600")

txt_edit = tk.Text(window, font=("Arial", 12))
txt_edit.pack(expand=True, fill="both")
txt_edit.bind("<Key>", mark_modified)

menu_bar = tk.Menu(window)
file_menu = tk.Menu(menu_bar, tearoff=0)

file_menu.add_command(label="Відкрити", command=open_file)
file_menu.add_command(label="Зберегти", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Вийти", command=on_closing)

menu_bar.add_cascade(label="Файл", menu=file_menu)

window.config(menu=menu_bar)
window.protocol("WM_DELETE_WINDOW", on_closing)

window.mainloop()