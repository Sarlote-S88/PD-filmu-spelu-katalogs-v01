# Filmu un spēļu katalogs v0.1 (A variants - Rich)
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def paradit():
    tabula = Table(title="Katalogs")
    tabula.add_column("Nosaukums")
    tabula.add_column("Tips")
    tabula.add_column("Vērtējums")

    # Nepilnīga tabula (trūkst Nr., žanrs, statuss un krāsas)
    for i in katalogs:
        tabula.add_row(i["nosaukums"], i["tips"], str(i["vertejums"]))

    console.print(tabula)

console.print(Panel("FILMU UN SPĒĻU KATALOGS v0.1", style="bold cyan"))

while True:
    print("1 - viss, 2 - jauns, 3 - beigt")
    x = input("Ko gribi darīt? ")

    if x == "1":
        paradit()
    elif x == "2":
        n = input("nosaukums: ")
        t = input("tips: ")
        z = input("zanrs: ")
        v = int(input("vertejums: "))
        s = input("statuss: ")
        katalogs.append({"nosaukums": n, "tips": t, "zanrs": z, "vertejums": v, "statuss": s})
        console.print("[green]ok[/green]")
        
    elif x == "3":
        break