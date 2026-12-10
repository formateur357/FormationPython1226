"""Reprise J1 — Taper ces trois étapes avant de montrer sys.argv."""

if __name__ == "__main__":
    titre = input("Titre ? ")
    prix = float(input("Prix ? ").replace(",", "."))
    montant = f"{prix:.2f}".replace(".", ",")
    print(f"{titre:<20}{montant:>8} EUR")
