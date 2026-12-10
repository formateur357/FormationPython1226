"""TP2.1 - Charger et Filtrer le catalogue"""

import csv
from collections.abc import Iterator
from typing import TypedDict
from pathlib import Path

from  donnees import CATALOGUE

class Livre(TypedDict):
    """Représente un livre du catalogue"""
    titre: str
    auteur: str
    annee: int
    prix: float
    stock: int

def lire_livres(chemin: str | Path) -> Iterator[Livre]:
    with Path(chemin).open(encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter=",")
        for ligne in lecteur:
            yield Livre(
                titre=ligne["titre"],
                auteur=ligne["auteur"],
                annee=int(ligne["annee"]),
                prix=float(ligne["prix"]),
                stock=int(ligne["stock"]),
            )
    
def charger(chemin: str | Path) -> list[Livre]:
    return list(lire_livres(chemin))

def filtrer(livres: list[Livre], *, prix_max=None, auteur=None) -> list[Livre]:
    """Filtre les livres selon le prix et l'auteur"""
    return [
        livre for livre in livres
        if (prix_max is None or livre["prix"] <= prix_max)
        and (auteur is None or livre["auteur"] == auteur)
    ]
    # resultat = livres
    # if prix_max is not None:
    #     resultat = [livre for livre in resultat if livre["prix"] <= prix_max]
    # if auteur is not None:
    #     resultat = [livre for livre in resultat if livre["auteur"] == auteur]
    # return resultat

def titres(livres):
    return [livre["titre"] for livre in livres]

if __name__ == "__main__":
    livres = charger(CATALOGUE)
    assert len(livres) == 8
    assert filtrer(livres) == livres
    prix = titres(filtrer(livres, prix_max=8))
    auteur = titres(filtrer(livres, auteur="Isaac Asimov"))
    deux = titres(filtrer(livres, prix_max=8, auteur="Isaac Asimov"))
    assert prix == ["Solaris", "Ubik", "Les Robots", "Fahrenheit 451"]
    assert auteur == ["Fondation", "Les Robots"]
    assert deux == ["Les Robots"]
    print("prix <= 8 :", prix)
    print("auteur 'Isaac Asimov' :", auteur)
    print("prix <= 8 et auteur 'Isaac Asimov' :", deux)
    try:
        filtrer(livres, prix_max="8")
    except TypeError as e:
        print("TypeError:", e)
    else:
        raise AssertionError("Le filtre doit etre passe par son nom.")