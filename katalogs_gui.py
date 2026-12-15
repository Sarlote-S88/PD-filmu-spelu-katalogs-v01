# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox, ttk  # importe biblioteku messagebox, kas rada pazinojumus un  ttk, kā tk bet ar modernākiem elementiem


katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]


def augstakais_vert():
    augstakais = 0
    for vert in katalogs:
        if vert["vertejums"]>augstakais:
            augstakais = vert["vertejums"]

    augst_vert = ""

    for vert in katalogs:
        if vert["vertejums"]==augstakais:
            augst_vert += (
                f"Augstakais vertejums: {vert['nosaukums']} | {vert['vertejums']}\n"
            )

    messagebox.showinfo("Augstākais vērtējums filmai/spēlei", augst_vert)
    return augstakais
            

def meklet_sarakst():
    m = ievade_meklet.get().strip()
    if m =="":
        messagebox.showerror("Kļūda", "Meklēšanas lauks nedrīkst būt tukšs!")
        return
    
    rezultati = ""

    for ieraksts in katalogs: #atrod tos kas sakrīt ar to, kas katalogā
        if m.lower() in ieraksts["nosaukums"].lower(): #ja meklētais ir starp ieraksta nosaukumu
            rezultati += f"{ieraksts['nosaukums']} | {ieraksts['tips']} | {ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | {ieraksts['statuss']}\n" #to pievieno kā vienu no rezultātiem
            
    if rezultati =="":#ja rezultāti tukši
        messagebox.showinfo("Meklēšanas rezultāts", f"Nekas netika atrasts ar nosaukumu: {m}")

    else: #savādāk, ja ir, tad parāda visus rezultātus
        messagebox.showinfo("Meklēšanas rezultāts", f"Atrasts:\n{rezultati}")
    

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)

    for numurs, ieraksts in enumerate(katalogs, start=1): #enumerate () funkcija atgriež katram ievadītajam vērtību un indeksu, start=1 nozīmē, ka skaitīšana sākas no 1

#numurs saglabā indeksu
#ieraksts saglabā vērtību

        teksts = (
            f"{numurs}. {ieraksts['nosaukums']} |"
            f"{ieraksts['tips']} |"
            f"{ieraksts['zanrs']} |"
            f"{ieraksts['vertejums']}/10 |"
            f"{ieraksts['statuss']}"
        )

        saraksta_logs.insert(tk.END, teksts)

def pievienot_ierakstu():
    n = ievade_nosaukums.get()
    t = tips_var.get()
    z = ievade_zanrs.get()
    v = ievade_vertejums.get()
    s = statuss_var.get()


    #pārliecināsies, ka visi lauki ir aizpildīti
    if n.strip() == "" or z.strip() == "" or v.strip() == "": #ja nosaukums, žanrs vai vērtējums ir tukšs, tad parādās showerror kastīte ar X un šo tekstu
        messagebox.showerror("Kļūda", "Lūdzu, aizpildi visus laukus!")
        return

    try: #šis pārliecinās, ka vērtējums ir skaitlis
        v=int(v)
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim!") #parādās showerror kastīte ar X un šo tekstu
        return

    if v < 0 or v > 10: #pārbauda vai vērtējums ir no 0 līdz 10
        messagebox.showerror("Kļūda", "Vērtējumam jābūt skaitlim no 0 līdz 10!")
        return

#ieraktu pievieno katalogam
    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    ievade_nosaukums.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)

    tips_var.set("Filma")
    statuss_var.set("Plānots")

    atjaunot_sarakstu()

    messagebox.showinfo("Veiksmīgi", "Ieraksts pievienots katalogam!")


logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.2")
logs.geometry("560x670") #loga izmērs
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
saraksta_ramis.pack(pady=8) #pack norāda kur likt rāmīti, pady norāda attālumu no augšas un apakšas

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

meklet_ramis = tk.Frame(logs, bg="#B56576")
meklet_ramis.pack(pady=8)

tk.Label(
    meklet_ramis,
        text="Ieraksti filmas/spēles vārdu: ",
        bg="#EAAC8B"
    ).pack(pady=4)

ievade_meklet = tk.Entry(
    meklet_ramis,
    width= 28,
    bg="#FFFFFF"
    ) #tk.Entry() izveido vienu rindiņu, kur var ievadīt tekstu.

ievade_meklet.pack(side=tk.LEFT, padx=7, pady=4) #x for x koord, y for y koord, paradīsies no keisās puses


#Ievade

tips_var = tk.StringVar() #stringvar ir tkinter funkcija kas ļauj saglabāt vērtību ko ievada un to var izmantot lai saņemtu šo vērtību vēlāk
tips_var.set("Filma")#set izvelas default opciju kas te ir filma

statuss_var = tk.StringVar()
statuss_var.set("Plānots")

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
    text="Tips",
    bg="#EAAC8B").grid(row=1, column=0, sticky="w", padx=8, pady=4)

ievade_tips = tk.OptionMenu( #tips filma vai spele tagad ir options, starp tiem jāizvēlas
    formas_ramis,
    tips_var,
    "Filma",
    "Spēle")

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


ievade_statuss = tk.OptionMenu(
    formas_ramis,
    statuss_var,
    "Pabeigts",
    "Plānots")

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

tk.Button(
    pogu_ramis,
    text="Augstākais vērtējums",
    bg="#355070",
    fg="white",
    font=("Arial", 10, "bold"),
    width=20,
    command=augstakais_vert).grid(row=0, column=1, padx=8, pady=6)

tk.Button(
    meklet_ramis,
    text="Meklēt",
    bg="#6D597A",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15,
    command=meklet_sarakst).pack(padx=7, pady=4)

atjaunot_sarakstu()
logs.mainloop()