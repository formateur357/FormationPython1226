"""Suivre la valeur capturée et la transmission du résultat."""

from functools import wraps


def compteur(prefixe):
    appels = 0

    def suivant():
        nonlocal appels
        appels += 1
        return f"{prefixe}{appels}"

    return suivant


def tracer(fonction):
    @wraps(fonction)
    def enveloppe(*args, **kwargs):
        print(f"Appel de {fonction.__name__}")
        return fonction(*args, **kwargs)
    return enveloppe


@tracer
def prix_ttc(prix, *, taux):
    return prix * (1 + taux)


def main():
    prets, retours = compteur("P"), compteur("R")
    identifiants = (prets(), prets(), retours())
    print(*identifiants)
    total = prix_ttc(10, taux=0.2)
    print(f"Résultat transmis : {total:.2f} EUR")
    assert identifiants == ("P1", "P2", "R1") and total == 12


if __name__ == "__main__":
    main()
