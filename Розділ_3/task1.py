import tkinter as tk

root = tk.Tk()
root.title("Перша програма")
root.geometry("1024x768")

label = tk.Label(root, text="Hello, world!", font=("Arial", 30))
label.pack(pady=200)

btn = tk.Button(root, text="Закрити", font=("Arial", 15), command=root.destroy)
btn.pack(pady=20)

root.mainloop()