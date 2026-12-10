"""TP 1.1 - passer d'un prix HT à un prix TTC"""

import math
import sys

def formater_prix(titre: str, prix: float) -> str:
    """Formate le titre et le prix pour l'affichage"""
    montant = f"{prix:.2f}".replace(".", ",")
    return f"{titre:<20}{montant:>8} EUR"

def main() -> int:
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <titre> <prix>", file=sys.stderr)
        return 2
    titre, texte = sys.argv[1:]
    try:
        prix = float(texte.replace(",", "."))
    except ValueError:
        print(f"Erreur: <prix> doit être un nombre valide.", file=sys.stderr)
        return 2
    if not math.isfinite(prix):
        print(f"Erreur: <prix> doit être un nombre fini.", file=sys.stderr)
        return 2
    print(formater_prix(titre, prix))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())