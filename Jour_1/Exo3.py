"""TP 1.3 — regrouper des titres et compter les livres par décennie."""

from collections import Counter, defaultdict

from Catalogue import CATALOGUE


def regrouper(livres):
    auteurs = defaultdict(list)
    decennies = Counter()
    for livre in livres:
        auteurs[livre["auteur"]].append(livre["titre"])
        decennies[livre["annee"] // 10 * 10] += 1
    return auteurs, decennies


if __name__ == "__main__":
    auteurs, decennies = regrouper(CATALOGUE)
    assert len(auteurs["Isaac Asimov"]) == 2
    assert decennies == {1950: 3, 1960: 3, 1980: 2}
    for auteur, titres in sorted(auteurs.items()):
        print(f"{auteur}: {', '.join(titres)}")
    for decennie, total in sorted(decennies.items()):
        print(f"{decennie}s : {total} livre(s)")
