# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox, ttk  # importe biblioteku messagebox, kas rada pazinojumus un  ttk, kā tk bet ar modernākiem elementiem


katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

#def parbaudse():

#def augstakais_vert():

#def meklet_sarakst():

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for ieraksts in katalogs:
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10"
        saraksta_logs.insert(tk.END, teksts)

def pievienot_ierakstu():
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
logs.title("Filmu un spēļu katalogs v0.2")
logs.geometry("520x600") #loga izmērs
logs.config(bg="#6D597A") #loga fona krāsa. config ir funkcija, kas ļauj mainīt loga parametrus

virsraksts = tk.Label( #label ir funkcija, kas rada tekstu logā, logs norāda kur ielikt label

    logs, text="Filmu un spēļu katalogs", #uzrādas virsraksts ar šo tekstu
    font=("Arial", 16, "bold"), #fonts, izmērs, stils
    bg="#355070", #fona krāsa
    fg="white", #teksta krāsa
    pady=10 #pady ir attālums no augšas un apakšas
 )

virsraksts.pack(fill=tk.X) #fill=tk.X izstiepj pa visu loga platumu
#pack () tā skaisti sabāž visu in order, fill aizņem visu horizontali, pady liek vertikali apkart, left, right iebāž pa kreisi,labi

#tk.label() parada tekstu, tk.Button() izveido pogu, tk.Entry() izveido vienas rindinas lauku, tk.Listbox() izveido sarakstu, tk.OptionMenu() idk yet, tk.Checkbutton() izveido izvēles rūtiņu, tk.Frame() izveido rāmīti
#.grid() izveido tabulu, .place() izveido vietu, .config() maina parametru, .get() iegūst vērtību, .delete() dzēš vērtību, .insert() ievieto vērtību


#Saraksts
saraksta_ramis = tk.Frame(logs, bg="#B56576")
saraksta_ramis.pack(pady=8)

tk.Label(
    
    saraksta_ramis,
    text="Mans katalogs",
    bg="#EAAC8B",
    font=("Courier New", 12, "bold")

).pack()

saraksta_logs = tk.Listbox(
    saraksta_ramis,
    width=55,
    height=10,
    font =("Courier New", 10)
)

saraksta_logs.pack(pady=5)

#Ievade

formas_ramis = tk.Frame(logs, bg="#B56576")
formas_ramis.pack(pady=15)

tk.Label(
    formas_ramis,
    text="Nosaukums:",
    bg="#EAAC8B").grid(row=0, column=0, sticky="w", padx=8, pady=4)

ievade_nosaukums = tk.Entry(formas_ramis, width=28)
ievade_nosaukums.grid(row=0, column=1, padx=8, pady=4)

tk.Label(
    formas_ramis,
    text="Tips (Filma/Spēle):",
    bg="#EAAC8B").grid(row=1, column=0, sticky="w", padx=8, pady=4)

ievade_tips = tk.Entry(formas_ramis, width=28)
ievade_tips.grid(row=1, column=1, padx=8, pady=4)

tk.Label(
    formas_ramis,
    text="Žanrs:",
    bg="#EAAC8B"
).grid(row=2, column=0, sticky="w", padx=8, pady=4)

ievade_zanrs = tk.Entry(formas_ramis)
ievade_zanrs.grid(row=2, column=1, padx=8, pady=4)

tk.Label(formas_ramis,
        text="Vērtējums (0-10):",
        bg="#EAAC8B"
    ).grid(row=3, column=0, sticky="w", padx=8, pady=4)

ievade_vertejums = tk.Entry(formas_ramis, width=28)
ievade_vertejums.grid(row=3, column=1, padx=8, pady=4)

tk.Label(formas_ramis,
        text="Statuss (Pabeigts/Plānots):",
        bg="#EAAC8B"
    ).grid(row=4, column=0, sticky="w", padx=8, pady=4)

ievade_statuss = tk.Entry(formas_ramis, width=28)
ievade_statuss.grid(row=4, column=1, padx=8, pady=4)

#Poga
pogu_ramis = tk.Frame(logs, bg="#EAAC8B")
pogu_ramis.pack(pady=10)

tk.Button(
    pogu_ramis,
    text="Pievienot",
    bg="#39744e",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15,
    command=pievienot_ierakstu).grid(row=0, column=0, padx=8, pady=6)


atjaunot_sarakstu()
logs.mainloop()