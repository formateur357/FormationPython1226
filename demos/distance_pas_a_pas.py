"""Afficher chaque ligne de calcul d’une distance d’édition."""

from typing import NamedTuple


class Ligne(NamedTuple):
    origine: str
    couts: list[int]


def calculer(a, b):
    precedente = list(range(len(b) + 1))
    yield Ligne("∅", precedente)
    for i, gauche in enumerate(a, 1):
        courante = [i]
        for j, droite in enumerate(b, 1):
            suppression = precedente[j] + 1
            insertion = courante[j - 1] + 1
            substitution = precedente[j - 1] + (gauche != droite)
            courante.append(min(suppression, insertion, substitution))
        yield Ligne(gauche, courante)
        precedente = courante


def main():
    gauche, droite = "dune", "dunes"
    print("     ", "  ".join("∅" + droite))
    lignes = list(calculer(gauche, droite))
    for origine, couts in lignes:
        print(f"{origine:>3}   " + "  ".join(map(str, couts)))
    print("Distance :", lignes[-1].couts[-1])
    assert lignes[-1].couts[-1] == 1
    assert list(calculer("kitten", "sitting"))[-1].couts[-1] == 3


if __name__ == "__main__":
    main()
