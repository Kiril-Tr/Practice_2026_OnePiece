import tkinter as tk

def calculate(op):
    try:
        val1 = float(entry1.get())
        val2 = float(entry2.get())
        result = 0

        if op == "+":
            result = val1 + val2
        elif op == "-":
            result = val1 - val2
        elif op == "*":
            result = val1 * val2
        elif op == "/":
            if val2 == 0:
                label_result.config(text="Error: Division by zero!", fg="red")
                return
            result = val1 / val2
        
        label_result.config(text=f"Result: {result}", fg="black")

    except ValueError:
        label_result.config(text="Error: Invalid input (numbers only)", fg="red")

root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x250")

tk.Label(root, text="Number 1:").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Number 2:").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack()

frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=15)

tk.Button(frame_buttons, text="+", width=5, command=lambda: calculate("+")).grid(row=0, column=0, padx=2)
tk.Button(frame_buttons, text="-", width=5, command=lambda: calculate("-")).grid(row=0, column=1, padx=2)
tk.Button(frame_buttons, text="*", width=5, command=lambda: calculate("*")).grid(row=0, column=2, padx=2)
tk.Button(frame_buttons, text="/", width=5, command=lambda: calculate("/")).grid(row=0, column=3, padx=2)

label_result = tk.Label(root, text="Result: -", font=("Arial", 12, "bold"))
label_result.pack(pady=10)

root.mainloop()