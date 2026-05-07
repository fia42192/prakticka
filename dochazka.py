import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt

# seznam studentů
studenti = ["Jan", "Petr", "Anna", "Eva"]

# data docházky
dochazka = {student: {"pritomen": 0, "nepritomen": 0} for student in studenti}

def ulozit():
    student = combo.get()
    stav = stav_var.get()

    if student == "":
        messagebox.showerror("Chyba", "Vyber studenta")
        return

    if stav == "":
        messagebox.showerror("Chyba", "Vyber stav")
        return

    dochazka[student][stav] += 1
    aktualizuj_vypis()

def aktualizuj_vypis():
    text.delete("1.0", tk.END)

    filtr = filtr_var.get()

    for student in studenti:
        p = dochazka[student]["pritomen"]
        n = dochazka[student]["nepritomen"]

        if filtr and p == 0:
            continue

        text.insert(tk.END, f"{student}: Přítomen {p}x, Nepřítomen {n}x\n")

def graf():
    jmena = []
    hodnoty = []

    for student in studenti:
        jmena.append(student)
        hodnoty.append(dochazka[student]["pritomen"])

    plt.bar(jmena, hodnoty)
    plt.title("Docházka - počet přítomností")
    plt.show()



def pridat():
    jmeno = novy_student.get()
    
    if jmeno == "":
        messagebox.showerror("Chyba", "Zadej jméno studenta")
        return
    
    if jmeno in studenti:
        messagebox.showerror("Chyba", "Tento student již existuje")
        return
    
    studenti.append(jmeno)
    dochazka[jmeno] = {"pritomen": 0, "nepritomen": 0}
    aktualizuj_seznam()
    aktualizuj_vypis()
    novy_student_entry.delete(0, tk.END)
    messagebox.showinfo("Úspěch", f"Student {jmeno} byl přidán")

def aktualizuj_seznam():
    combo.config(values=studenti)
# GUI
okno = tk.Tk()
okno.title("Docházka studentů")
okno.minsize(600, 550)
okno.maxsize(600, 550)

tk.Label(okno, text="Student:").pack()

combo = ttk.Combobox(okno, values=studenti)
combo.pack()

stav_var = tk.StringVar(value="pritomen")
tk.Radiobutton(okno, text="Přítomen", variable=stav_var, value="pritomen").pack()
tk.Radiobutton(okno, text="Nepřítomen", variable=stav_var, value="nepritomen").pack()

filtr_var = tk.BooleanVar()
tk.Checkbutton(okno, text="Zobraz jen přítomné", variable=filtr_var, command=aktualizuj_vypis).pack()

tk.Button(okno, text="Uložit", command=ulozit).pack()
tk.Button(okno, text="Zobraz graf", command=graf).pack()

novy_student = tk.StringVar()# proměnná pro vstup
tk.Label(okno, text="Nový student:").place(x=380, y=0)
novy_student_entry = tk.Entry(okno, textvariable=novy_student)# vytvoření vstupního pole
novy_student_entry.place(x=380, y=22)
tk.Button(okno, text="Přidat studenta", command=pridat).place(x=510, y=17)

text = tk.Text(okno, height=10, width=40)
text.pack()

okno.mainloop()