"""Changer le calcul sans réécrire l’opération de retour."""

from decimal import Decimal


def tarif_livre(jours: int):
    return Decimal("0.10") * jours


def tarif_dvd(jours: int):
    return min(Decimal("10.00"), Decimal("0.50") * jours)


def rendre(titre: str, jours: int, calculer):
    montant = calculer(max(0, jours))
    print(f"{titre} : {montant:.2f} EUR")
    return montant


def main():
    assert rendre("Dune", 28, tarif_livre) == Decimal("2.80")
    assert rendre("Alien", 42, tarif_dvd) == Decimal("10.00")
    assert rendre("Dune avec tarif DVD", 28, tarif_dvd) == Decimal("10.00")


if __name__ == "__main__":
    main()
