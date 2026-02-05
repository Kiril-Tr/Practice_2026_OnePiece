import tkinter as tk

def show_greeting():
    label.config(text="Вітаю, користувач!")

def clear_text():
    label.config(text="")

root = tk.Tk()
root.title("Events Demo")
root.geometry("400x300")

label = tk.Label(root, text="", font=("Arial", 16), fg="blue")
label.pack(pady=40)

btn_greet = tk.Button(root, text="Привітати", font=("Arial", 12), width=15, command=show_greeting)
btn_greet.pack(pady=5)

btn_clear = tk.Button(root, text="Очистити", font=("Arial", 12), width=15, command=clear_text)
btn_clear.pack(pady=5)

btn_exit = tk.Button(root, text="Вийти", font=("Arial", 12), width=15, command=root.destroy)
btn_exit.pack(pady=20)

root.mainloop()