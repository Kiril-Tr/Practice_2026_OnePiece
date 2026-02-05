import tkinter as tk
from tkinter import colorchooser, filedialog

current_color = "black"
current_tool = "line"
last_x, last_y = None, None

def choose_color():
    global current_color
    color = colorchooser.askcolor()[1]
    if color:
        current_color = color

def clear_canvas():
    canvas.delete("all")

def save_image():
    filepath = filedialog.asksaveasfilename(defaultextension=".ps", filetypes=[("PostScript", "*.ps")])
    if filepath:
        canvas.postscript(file=filepath)

def set_tool(tool):
    global current_tool
    current_tool = tool

def start_draw(event):
    global last_x, last_y
    last_x, last_y = event.x, event.y
    if current_tool == "circle":
        draw(event)

def draw(event):
    global last_x, last_y
    
    if current_tool == "line":
        if last_x and last_y:
            canvas.create_line(last_x, last_y, event.x, event.y, fill=current_color, width=2)
        last_x, last_y = event.x, event.y
    
    elif current_tool == "circle":
        r = 15  # Радіус кола
        canvas.create_oval(event.x - r, event.y - r, event.x + r, event.y + r, outline=current_color, width=2)

root = tk.Tk()
root.title("Graphics Editor")

frame_controls = tk.Frame(root)
frame_controls.pack(pady=5)

tk.Button(frame_controls, text="Лінія", command=lambda: set_tool("line")).pack(side=tk.LEFT, padx=5)
tk.Button(frame_controls, text="Коло", command=lambda: set_tool("circle")).pack(side=tk.LEFT, padx=5)
tk.Button(frame_controls, text="Колір", command=choose_color).pack(side=tk.LEFT, padx=5)
tk.Button(frame_controls, text="Очистити", command=clear_canvas).pack(side=tk.LEFT, padx=5)
tk.Button(frame_controls, text="Зберегти (.ps)", command=save_image).pack(side=tk.LEFT, padx=5)

canvas = tk.Canvas(root, width=600, height=400, bg="white")
canvas.pack()

canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)

root.mainloop()