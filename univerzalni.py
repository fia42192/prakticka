import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Směnárna")
root.minsize(600, 550)
root.maxsize(600, 550)

# Vytvoření notebooku (záložkového widgetu)
notebook = ttk.Notebook(root)

# Vytvoření obsahu pro každou kartu
tab1 = ttk.Frame(notebook)
tab2 = ttk.Frame(notebook)

# Přidání karet do notebooku
notebook.add(tab1, text="Tab1")
notebook.add(tab2, text="Tab2")

# Umístění notebooku na hlavní okno
notebook.pack(expand=True, fill="both")

#label (nadpis)
label1 = ttk.Label(tab1, text="Tab1")
label1.pack(padx=10, pady=10)







#rozbalovaci seznam
moje_moznosti = ["Možnost 1", "Možnost 2", "Možnost 3"] # seznam hodnot do rozbalovacího menu
vybrana_hodnota = tk.StringVar(tab1)# proměnná, která bude držet vybranou hodnotu
vybrana_hodnota.set("Vyber možnost")# nastavení výchozího textu
def pri_zmene(*args):# funkce, která se spustí při změně výběru
    aktualni = vybrana_hodnota.get()  # získání vybrané hodnoty
    print("Vybral jsi:", aktualni)

vybrana_hodnota.trace_add("write", pri_zmene)# propojení proměnné s funkcí (spustí se při změně)
menu = tk.OptionMenu(tab1, vybrana_hodnota, *moje_moznosti)# vytvoření rozbalovacího seznamu (OptionMenu)
menu.pack()# umístění na okno







#button
def po_kliknuti():# funkce, která se spustí po kliknutí na tlačítko
    print("Tlačítko bylo stisknuto")

tlacitko = tk.Button(tab1, text="Klikni na mě", command=po_kliknuti)# vytvoření tlačítka
tlacitko.pack()# umístění tlačítka na okno







#radiobutton
moznosti = ["Možnost 1", "Možnost 2", "Možnost 3"]# seznam možností
choice = tk.StringVar()# proměnná, kam se uloží vybraná hodnota
def pri_zmene():# funkce při změně
    print("Vybral jsi:", choice.get())

choice.set("A")

rb = tk.Radiobutton(tab1,
                    text="Moznost1",      # text vedle tlačítka
                    variable=choice,      # společná proměnná
                    value="A",            # hodnota, která se uloží
                    command=pri_zmene)    # funkce při kliknutí

rb2 = tk.Radiobutton(tab1,
                    text="moznost2",      # text vedle tlačítka
                    variable=choice,      # společná proměnná
                    value="B",            # hodnota, která se uloží
                    command=pri_zmene)    # funkce při kliknutí
rb.pack()
rb2.pack()







#checkboxy
# proměnné pro jednotlivé checkboxy (0 = ne, 1 = ano)
check1 = tk.IntVar()
check2 = tk.IntVar()
def pri_zmene():# funkce při změně
    print("Checkbox 1:", check1.get())
    print("Checkbox 2:", check2.get())

cb1 = tk.Checkbutton(tab1, text="Možnost A", variable=check1, command=pri_zmene)# vytvoření checkboxu
cb2 = tk.Checkbutton(tab1, text="Možnost B", variable=check2, command=pri_zmene)# vytvoření checkbox
cb1.pack()
cb2.pack()








#spinbox
vybrana_hodnota = tk.StringVar()# proměnná, kam se uloží hodnota
def pri_zmene():# funkce při změně
    print("Hodnota:", vybrana_hodnota.get())
# vytvoření spinboxu (od 0 do 10)
spinbox = tk.Spinbox(tab1,
                     from_=0,            # minimální hodnota
                     to=10,              # maximální hodnota
                     textvariable=vybrana_hodnota,  # propojení s proměnnou
                     command=pri_zmene)  # funkce při klikání na šipky
spinbox.pack()









#Entry
zadana_hodnota = tk.StringVar()# proměnná pro vstup
def zpracuj_vstup():# funkce po kliknutí na tlačítko
    try:
        cislo = float(zadana_hodnota.get())  # pokus o převod na číslo
        print("Zadané číslo:", cislo)
        
    except ValueError: #error
        messagebox.showerror("Chyba", "Zadej prosím platné číslo!")

entry = tk.Entry(tab1, textvariable=zadana_hodnota)# vytvoření vstupního pole
entry.pack()

tlacitko = tk.Button(tab1, text="Potvrdit", command=zpracuj_vstup)# tlačítko pro potvrzení
tlacitko.pack()






root.mainloop() #spusteni programu