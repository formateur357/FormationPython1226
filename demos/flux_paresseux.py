"""Rendre les lectures réellement effectuées visibles à chaque next."""

from itertools import islice


def lire():
    for titre, prix in (("Dune", 12), ("Ubik", 7), ("Solaris", 8), ("Hyperion", 15)):
        print("Lu :", titre)
        yield titre, prix


def main():
    lignes = lire()
    print("Générateur créé sans lire de titre")
    bon_marche = (titre for titre, prix in lignes if prix <= 8)
    deux = list(islice(bon_marche, 2))
    print("Deux résultats :", deux)
    assert deux == ["Ubik", "Solaris"]
    print("Reste à lire :", list(lignes))
    assert list(lignes) == []


if __name__ == "__main__":
    main()
