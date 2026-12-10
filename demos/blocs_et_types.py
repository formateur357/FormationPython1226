"""Support p. 31–32 et 37–44 — bloc, conversion et formatage."""

if __name__ == "__main__":
    total = 0
    for valeur in (5, 7):
        total += valeur
        print("Après l'ajout :", total)
    print("Hors de la boucle :", total)
    print("Chaînes :", "12" + "8")
    print("Entiers :", int("12") + int("8"))
    titre, prix = "Dune", 9.50
    print(f"{titre} coûte {prix:.2f} €")
