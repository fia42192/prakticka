import tkinter as tk
from tkinter import ttk
from tkinter import colorchooser
import tkinter.font as tkfont


root = tk.Tk()
root.title("Úprava písma")
root.minsize(600, 550)
root.maxsize(600, 550)


notebook = ttk.Notebook(root)


tab1 = ttk.Frame(notebook)
notebook.add(tab1, text="Písmo")




pismo = tk.Label(root, text="Písmo:")
styl_pisma = tk.Label(root, text="Styl písma:")
podtrzeni_pisma = tk.Label(root, text="Podtržení:")
velikost = tk.Label(root, text="Velikost:")
barva = tk.Label(root, text="Barva:")
upravovane_pismo = tk.Label(root, text="Příklad upraveného textu", font=("Arial", 20))
vysledne_pismo = tkfont.Font(family="Arial", size=20)
upravovane_pismo.config(font=vysledne_pismo)




pismo.place(x=110, y=100)
styl_pisma.place(x=110, y=150)
podtrzeni_pisma.place(x=110, y=200)
velikost.place(x=110, y=250)
barva.place(x=110, y=300)
upravovane_pismo.place(x=150, y=400)



fonty = tkfont.families()
vybrany_font = tk.StringVar(value=fonty[0])
vybrany_font.set(fonty[14]) # Nastavení výchozího písma - Arial



font_optionmenu = tk.OptionMenu(root, vybrany_font, *fonty)
font_optionmenu.place(x=200, y=100)




rezpisma = ["Normální", "Tučné", "Kurzíva", "Tučné kurzívou"]
vybrany_rezpisma = tk.StringVar(root)
vybrany_rezpisma.set(rezpisma[0])

rez_optionmenu = tk.OptionMenu(root, vybrany_rezpisma, *rezpisma)
rez_optionmenu.place(x=200, y=150)





styl_podtrzeni = ["Žádné", "Podtržené"]
vybrany_styl_podtrzeni = tk.StringVar(root)
vybrany_styl_podtrzeni.set(styl_podtrzeni[0])

styl_optionmenu = tk.OptionMenu(root, vybrany_styl_podtrzeni, *styl_podtrzeni)
styl_optionmenu.place(x=200, y=200)


notebook.pack(expand=True, fill="both")

velikost_var = tk.IntVar(value=20)
velikost_spinbox = tk.Spinbox(root, from_=8, to=72, textvariable=velikost_var, width=5)
velikost_spinbox.place(x=200, y=250)


def apply_font_changes(*args):
    font = vybrany_font.get()
    size = int(velikost_var.get())
    style = vybrany_rezpisma.get()
    underline_value = vybrany_styl_podtrzeni.get()
    if underline_value == "Podtržené":
        podtrzeni = 1
    else:
        podtrzeni = 0

    weight = "normal"
    slant = "roman"
    if style == "Tučné":
        weight = "bold"
    elif style == "Kurzíva":
        slant = "italic"
    elif style == "Tučné kurzívou":
        weight = "bold"
        slant = "italic"

    vysledne_pismo.config(family=font, size=size, weight=weight, slant=slant, underline=podtrzeni)

#Když se změní hodnota jedné z proměnných, automaticky se spustí funkce apply_font_changes
vybrany_font.trace_add("write", apply_font_changes)
vybrany_rezpisma.trace_add("write", apply_font_changes)
vybrany_styl_podtrzeni.trace_add("write", apply_font_changes)
velikost_var.trace_add("write", apply_font_changes)




def pick_color():
    chosen_color = colorchooser.askcolor(title="Vyber barvu")
    color_button.config(bg=chosen_color[1])
    upravovane_pismo.config(fg=chosen_color[1])


color_button = tk.Button(root, text="Color", command=pick_color, width=10, font=("Arial", 12, "bold"), activebackground="Gray")
color_button.place(x=200, y=300)
# (row=10, column=0, padx=3, pady=3)

default_button_color = color_button.cget("bg") # Uloží si výchozí barvu tlačítka před úpravou barvy
normalni_pismo = "normal"
def vratit_pismo(*args):
    # upravovane_pismo.config(font = (vybrany_font.set(fonty[14]), 20), fg="black", underline = vybrany_styl_podtrzeni.set(styl_podtrzeni[0]),  weight = vybrany_rezpisma.set(rezpisma[0]))
    vybrany_font.set(fonty[14])
    vybrany_rezpisma.set(rezpisma[0])
    vybrany_styl_podtrzeni.set(styl_podtrzeni[0])
    velikost_var.set(20)
    upravovane_pismo.config(fg="black")
    color_button.config(bg=default_button_color)



vratit_button = tk.Button(root, text="Vrátit zpět", command=vratit_pismo, width=15, font=("Arial", 12, "bold"), activebackground="Gray")
vratit_button.place(x=420, y=500)
# (row=10, column=1, padx=0, pady=0)

def vratit_barvu():
    upravovane_pismo.config(fg="black")
    color_button.config(bg=default_button_color)




vratit_barvu_button = tk.Button(root, text="Obnovit barvu", command=vratit_barvu, width=15, font=("Arial", 12, "bold"), activebackground="Gray")
vratit_barvu_button.place(x=330, y=300)

root.mainloop()