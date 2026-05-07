import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

nazvy = []
ceny = []

def pridat():
    nazev = entry_nazev.get()
    
    try:
        cena = float(entry_cena.get())
        mnozstvi = int(spin.get())
    except:
        messagebox.showerror("Chyba", "Špatný vstup")
        return

    if nazev == "":
        messagebox.showerror("Chyba", "Zadej název")
        return

    celkem = cena * mnozstvi

    if sleva_var.get():
        celkem *= 0.9  # 10% sleva

    nazvy.append(nazev)
    ceny.append(celkem)

    entry_nazev.delete(0, tk.END)
    entry_cena.delete(0, tk.END)

    aktualizace()

def aktualizace():
    text.delete("1.0", tk.END)

    for i in range(len(nazvy)):
        text.insert(tk.END, f"{nazvy[i]}: {round(ceny[i],2)} Kč\n")

def graf():
    if not ceny:
        return

    plt.pie(ceny, labels=nazvy, autopct="%1.1f%%")
    plt.title("Podíl položek")
    plt.show()

# GUI
okno = tk.Tk()
okno.title("Nákup")

nadpis1 = tk.Label(okno, text="Název položky: ")
nadpis1.pack()
entry_nazev = tk.Entry(okno)
entry_nazev.pack()

nadpis2 = tk.Label(okno, text="Cena položky: ")
nadpis2.pack()
entry_cena = tk.Entry(okno)
entry_cena.pack()

nadpis3 = tk.Label(okno, text="Množství: ")
nadpis3.pack()
spin = tk.Spinbox(okno, from_=1, to=100)
spin.pack()

sleva_var = tk.BooleanVar()
tk.Checkbutton(okno, text="Sleva 10%", variable=sleva_var).pack()

tk.Button(okno, text="Přidat", command=pridat).pack()
tk.Button(okno, text="Graf", command=graf).pack()

text = tk.Text(okno, height=10)
text.pack()

okno.mainloop()