"""TP 2.3 - comparer un traitement en flux a une lecture en memoire"""

import csv
import inspect
import tracemalloc
from contextlib import closing
from itertools import islice, cycle
from pathlib import Path
from tempfile import TemporaryDirectory

from donnees import GROS_CATALOGUE, CATALOGUE
from Exo2_1 import titres, lire_livres


def creer_gros_csv(chemin, lignes=100_000):
    with CATALOGUE.open(encoding="utf-8", newline="") as entree:
        lecteur = csv.reader(entree)
        entete = next(lecteur)
        donnees = list(lecteur)
    with chemin.open("w", encoding="utf-8", newline="") as sortie:
        redacteur = csv.writer(sortie)
        redacteur.writerow(entete)
        redacteur.writerows(islice(cycle(donnees), lignes))
        
def pic(fonction):
    tracemalloc.start()
    try:
        quantite = fonction()
        _, pic = tracemalloc.get_traced_memory()
        return quantite, pic
    finally:
        tracemalloc.stop()

if __name__ == "__main__":
    with closing(lire_livres(GROS_CATALOGUE)) as iterateur:
        assert inspect.getgeneratorstate(iterateur) == "GEN_CREATED"
        print(inspect.getgeneratorstate(iterateur))
        premier = next(iterateur)
        assert inspect.getgeneratorstate(iterateur) == "GEN_SUSPENDED"
        print(f"{inspect.getgeneratorstate(iterateur)} - {premier['titre']}")
    with closing(lire_livres(GROS_CATALOGUE)) as iterateur:
        bon_marche = (livre for livre in iterateur if livre["prix"] < 8)
        premiers =titres(islice(bon_marche, 2))
    assert premiers == ["Solaris", "Ubik"]
    print(premiers)
    stock = sum(livre["stock"] for livre in lire_livres(GROS_CATALOGUE))
    assert stock == 10_032_888
    print(f"Stock total : {stock}")
    
    with TemporaryDirectory() as repertoire:
        gros_csv = Path(repertoire) / "gros_catalogue.csv"
        creer_gros_csv(gros_csv)
        nombre_liste, pic_liste = pic(lambda: len(list(lire_livres(gros_csv))))
        nombre_flux, pic_flux = pic(lambda: sum(1 for _ in lire_livres(gros_csv)))
    assert nombre_liste == nombre_flux == 100_000
    assert pic_liste > pic_flux
    print(f"{nombre_flux:,} lignes | liste : {pic_liste / 2**20:.2f} Mio | flux : {pic_flux / 2**20:.2f} Mio")
