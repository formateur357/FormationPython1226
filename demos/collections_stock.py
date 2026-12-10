"""Choisir une collection selon la question posée."""

from collections import Counter, defaultdict


def main():
    livres = [("Dune", "Herbert", 12), ("Fondation", "Asimov", 7), ("Les Robots", "Asimov", 4)]
    titres_par_auteur = defaultdict(list)
    exemplaires_par_auteur = Counter()
    for titre, auteur, stock in livres:
        titres_par_auteur[auteur].append(titre)
        exemplaires_par_auteur[auteur] += stock

    disponibles = {titre for titre, _, stock in livres if stock > 0}
    print("Titres d’Asimov :", titres_par_auteur["Asimov"])
    print("Exemplaires d’Asimov :", exemplaires_par_auteur["Asimov"])
    print("Deux titres en commun :", sorted(disponibles & {"Dune", "Les Robots"}))
    assert len(titres_par_auteur["Asimov"]) == 2 and exemplaires_par_auteur["Asimov"] == 11


if __name__ == "__main__":
    main()
