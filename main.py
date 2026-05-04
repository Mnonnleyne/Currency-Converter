
import tkinter as tk
from tkinter import messagebox
import requests
import json
import os

API_KEY = "PASTE_YOUR_API_KEY_HERE"
URL = "https://v6.exchangerate-api.com/v6/"

FILE = "history.json"
history = []

def load():
    global history
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            history = json.load(f)

def save():
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=4)

def update():
    listbox.delete(0, tk.END)
    for h in history:
        listbox.insert(tk.END, h)

def convert():
    amount = amount_entry.get().strip()
    from_c = from_var.get()
    to_c = to_var.get()

    try:
        amount = float(amount)
        if amount <= 0:
            raise ValueError
    except:
        messagebox.showerror("Ошибка", "Введите положительное число")
        return

    if API_KEY == "PASTE_YOUR_API_KEY_HERE":
        messagebox.showerror("Ошибка", "Вставь API ключ")
        return

    try:
        response = requests.get(f"{URL}{API_KEY}/latest/{from_c}")
        data = response.json()
        rate = data["conversion_rates"][to_c]
        result = amount * rate
    except:
        messagebox.showerror("Ошибка", "Ошибка API или интернета")
        return

    text = f"{amount} {from_c} = {round(result,2)} {to_c}"
    result_var.set(text)

    history.append(text)
    update()
    save()

root = tk.Tk()
root.title("Currency Converter")

result_var = tk.StringVar()
tk.Label(root, textvariable=result_var, font=("Arial", 14)).pack(pady=10)

tk.Label(root, text="Сумма").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

currencies = ["USD","EUR","RUB","GBP","JPY"]

from_var = tk.StringVar(value="USD")
to_var = tk.StringVar(value="EUR")

tk.Label(root, text="Из").pack()
tk.OptionMenu(root, from_var, *currencies).pack()

tk.Label(root, text="В").pack()
tk.OptionMenu(root, to_var, *currencies).pack()

tk.Button(root, text="Конвертировать", command=convert).pack(pady=10)

listbox = tk.Listbox(root, width=40)
listbox.pack(pady=10)

load()
update()

root.mainloop()
