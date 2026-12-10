"""Vérifier l’équivalence d’un index, puis mesurer son coût."""

from collections import defaultdict
from timeit import timeit


def direct(titres, mot):
    return [i for i, titre in enumerate(titres) if mot in titre.casefold().split()]


def indexer(titres):
    index = defaultdict(list)
    for i, titre in enumerate(titres):
        for mot in set(titre.casefold().split()):
            index[mot].append(i)
    return index


def main():
    titres = ["Dune", "Les Robots", "La Lune"] * 4000
    index = indexer(titres)
    assert index["lune"] == direct(titres, "lune")
    print("Résultats attendus :", len(index["lune"]))
    print(f"Construire l’index : {timeit(lambda: indexer(titres), number=3) / 3:.6f} s")
    print(f"Balayer les titres : {timeit(lambda: direct(titres, 'lune'), number=10) / 10:.6f} s")
    print(f"Interroger l’index : {timeit(lambda: index.get('lune'), number=1000) / 1000:.8f} s")


if __name__ == "__main__":
    main()
