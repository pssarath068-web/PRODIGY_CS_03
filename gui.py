import tkinter as tk
from main import check_password, get_strength

def evaluate():
    pwd = entry.get()
    score, feedback, entropy = check_password(pwd)
    strength = get_strength(score, entropy)

    result.config(text=f"Strength: {strength} | Entropy: {entropy}")

    suggestions.delete(0, tk.END)
    for f in feedback:
        suggestions.insert(tk.END, f)

root = tk.Tk()
root.title("Password Checker")

entry = tk.Entry(root, show="*", width=40)
entry.pack(pady=10)

btn = tk.Button(root, text="Check Password", command=evaluate)
btn.pack()

result = tk.Label(root, text="")
result.pack(pady=5)

suggestions = tk.Listbox(root, width=50)
suggestions.pack(pady=10)

root.mainloop()
