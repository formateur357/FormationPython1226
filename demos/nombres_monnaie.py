"""Comparer le float, Decimal et les centimes entiers sur un total."""

from decimal import Decimal, ROUND_HALF_UP


def main():
    approximation = 0.1 + 0.2
    exact = Decimal("0.1") + Decimal("0.2")
    prix_centimes, exemplaires = 990, 12
    valeur = prix_centimes * exemplaires
    arrondi = Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    print("Somme en float   :", approximation)
    print("Somme en Decimal :", exact)
    print(f"Valeur de Dune   : {valeur // 100},{valeur % 100:02d} EUR")
    print("Arrondi choisi   :", arrondi)
    assert exact == Decimal("0.3") and valeur == 11_880 and arrondi == Decimal("2.68")


if __name__ == "__main__":
    main()
