"""Observer les groupes consécutifs et le cache d’une même entrée."""

from functools import lru_cache
from itertools import groupby


@lru_cache(maxsize=4)
def normaliser(titre):
    print("Calcul pour", titre)
    return titre.strip().casefold()


def groupes(lignes):
    return [(auteur, list(titres)) for auteur, titres in groupby(lignes)]


def main():
    auteurs = ["Asimov", "Herbert", "Asimov"]
    print("Groupes sans tri :", groupes(auteurs))
    print("Groupes triés :", groupes(sorted(auteurs)))
    print("Deux appels :", normaliser(" DUNE "), normaliser(" DUNE "))
    print(normaliser.cache_info())
    assert len(groupes(auteurs)) == 3 and len(groupes(sorted(auteurs))) == 2
    assert normaliser.cache_info().hits == 1


if __name__ == "__main__":
    main()
