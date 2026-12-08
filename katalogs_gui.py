# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox, ttk

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    tikai_planoti = filtra_var.get()  

    for nr, ieraksts in enumerate(piemera_dati, start=1):
        if tikai_planoti and ieraksts["statuss"] != "Plānots":
            continue  

        teksts = f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) — [{ieraksts['statuss']}]"
        saraksta_logs.insert(tk.END, teksts)


def pievienot_ierakstu():
    nosaukums = ievade_nosaukums.get().strip()  # .strip() noņem liekās atstarpes
        tips = tips_var.get()                       # Nolasa OptionMenu (StringVar)
        statuss = statuss_combobox.get()
    n = ievade_nosaukums.get()
    t = ievade_tips.get()
    z = ievade_zanrs.get()
    v = int(ievade_vertejums.get())
    s = ievade_statuss.get()

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    ievade_nosaukums.delete(0, tk.END)
    ievade_tips.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.delete(0, tk.END)
    atjaunot_sarakstu()

logs = tk.Tk()
logs.title("Tkinter (interaktīvs paraugs)")
logs.geometry("560x500")
logs.configure(bg="#9AADC0")
logs.resizable(False, False)


virsraksts = tk.Label(
    logs,
    text="Tkinter",
    font=("Arial", 15, "bold"),
    bg="#3862A1",
    fg="white",
    pady=10
)
virsraksts.pack(fill=tk.X)

formas_ramis = tk.Frame(logs, bg="#b9c8d8")
formas_ramis.pack(pady=12)

tk.Label(formas_ramis, text="Nosaukums (Entry):", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(
    row=0, column=0, sticky="w", padx=8, pady=4
)

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("450x500")

tk.Label(logs, text="Mans katalogs").pack()

saraksta_logs = tk.Listbox(logs, width=55, height=10)
saraksta_logs.pack(pady=5)

tk.Label(logs, text="Nosaukums:").pack()
ievade_nosaukums = tk.Entry(logs)
ievade_nosaukums.pack()

tk.Label(logs, text="Tips (Filma/Spēle):").pack()
ievade_tips = tk.Entry(logs)
ievade_tips.pack()

tk.Label(logs, text="Žanrs:").pack()
ievade_zanrs = tk.Entry(logs)
ievade_zanrs.pack()

tk.Label(logs, text="Vērtējums (0-10):").pack()
ievade_vertejums = tk.Entry(logs)
ievade_vertejums.pack()

tk.Label(logs, text="Statuss (Pabeigts/Plānots):").pack()
ievade_statuss = tk.Entry(logs)
ievade_statuss.pack()

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).pack(pady=10)

atjaunot_sarakstu()
logs.mainloop()