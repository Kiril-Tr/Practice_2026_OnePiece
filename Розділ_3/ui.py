import tkinter as tk
import logic

class AppWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Модульна програма")
        self.root.geometry("300x200")

        tk.Label(root, text="Введіть число:").pack(pady=10)
        
        self.entry = tk.Entry(root)
        self.entry.pack(pady=5)

        self.btn = tk.Button(root, text="Обчислити квадрат", command=self.process_input)
        self.btn.pack(pady=10)

        self.result_label = tk.Label(root, text="")
        self.result_label.pack(pady=10)

    def process_input(self):
        user_input = self.entry.get()
        result = logic.calculate_square(user_input)
        self.result_label.config(text=result)