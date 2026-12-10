"""TP 3.3 - observer la validation, l'egalite et l'ordre"""

from modele import DVD, Livre
from service import Bibliotheque

if __name__ == "__main__":
    try:
        Livre("  ")
    except ValueError as erreur:
        print("ValueError :", erreur)
    else:
        raise AssertionError("Le titre vide doit etre rejete.")
    
    dune = Livre(" Dune ")
    assert len({dune, Livre("Dune")}) == 1
    print(repr(dune), dune == Livre("dune"))
    
    biblio = Bibliotheque()
    for document in (Livre("Ubik"), dune, DVD("Alien")):
        biblio.ajouter(document)
        
    print(len(biblio), "Dune" in biblio, "Inconnu" in biblio)
    print(list(biblio))
