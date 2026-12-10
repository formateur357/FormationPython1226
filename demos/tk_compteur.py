"""Support p. 447–454 — un événement pilote une variable liée."""

import argparse
import tkinter as tk

if __name__ == "__main__":
    parseur = argparse.ArgumentParser()
    parseur.add_argument("--test", action="store_true")
    args = parseur.parse_args()

    fenetre = tk.Tk()
    fenetre.title("Démo BiblioPy")
    total = tk.IntVar(value=0)
    tk.Label(fenetre, textvariable=total, padx=25, pady=10).pack()
    bouton = tk.Button(fenetre, text="Ajouter un exemplaire", command=lambda: total.set(total.get() + 1))
    bouton.pack(padx=10, pady=5)
    if args.test:
        fenetre.withdraw()
        bouton.invoke()
        assert total.get() == 1
        print("Le bouton a incrémenté le compteur.")
        fenetre.destroy()
    else:
        fenetre.mainloop()
