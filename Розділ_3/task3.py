import tkinter as tk

def save_data():
    name = entry_name.get()
    gender = gender_var.get()
    agreed = terms_var.get()
    
    if agreed:
        result_text = f"Name: {name}\nGender: {gender}\nAgreed: Yes"
    else:
        result_text = "Error: You must agree to the terms!"
    
    label_result.config(text=result_text)

root = tk.Tk()
root.title("User Questionnaire")
root.geometry("300x300")

tk.Label(root, text="Name:").grid(row=0, column=0, padx=10, pady=10)
entry_name = tk.Entry(root)
entry_name.grid(row=0, column=1, columnspan=2)

tk.Label(root, text="Gender:").grid(row=1, column=0, padx=10, pady=10)
gender_var = tk.StringVar(value="Male")
tk.Radiobutton(root, text="Male", variable=gender_var, value="Male").grid(row=1, column=1)
tk.Radiobutton(root, text="Female", variable=gender_var, value="Female").grid(row=1, column=2)

terms_var = tk.BooleanVar()
tk.Checkbutton(root, text="I agree with terms", variable=terms_var).grid(row=2, column=0, columnspan=3, pady=10)

tk.Button(root, text="Save", command=save_data).grid(row=3, column=0, columnspan=3, pady=10)

label_result = tk.Label(root, text="", fg="green")
label_result.grid(row=4, column=0, columnspan=3)

root.mainloop()