"""TP 3.5 - restaurer l'etat des prets lors d'une erreur metier."""

from contextlib import contextmanager
from datetime import date

from erreurs import BiblioError, Indisponible
from modele import Livre, Statut
from service import Adherent, Bibliotheque

@contextmanager
def transaction(biblio, *adherents):
    etat_documents = [(document, document.statut) for document in biblio]
    etat_prets = [(adherent, list(adherent.emprunts)) for adherent in adherents]
    
    try:
        yield
    except BiblioError as error:
        for document, statut in etat_documents:
            document.statut = statut
        for adherent, emprunts in etat_prets:
            adherent.emprunts[:] = emprunts
        raise BiblioError("transaction annulee") from error
    
if __name__ == "__main__":
    alice, bob = Adherent("Alice"), Adherent("Bob")
    biblio = Bibliotheque()
    biblio.ajouter(Livre("Dune"))
    biblio.ajouter(Livre("Ubik"))
    jour = date(2026, 11, 19)
    pret_bob = biblio.emprunter(bob, "Ubik", jour)
    
    try:
        with transaction(biblio, alice, bob):
            biblio.emprunter(alice, "Dune", jour)
            biblio.emprunter(alice, "Ubik", jour)
    except BiblioError as error:
        assert isinstance(error.__cause__, Indisponible)
        print(f"{error} | cause : {type(error.__cause__).__name__}")
    else:
        raise AssertionError("La transaction doit etre annule.")
    
    assert not alice.emprunts and bob.emprunts == [pret_bob]
    assert biblio["Dune"].statut is Statut.DISPONIBLE
    
    print("emprunts d'Alice : ", len(alice.emprunts))
    print([f"{d.titre}:{d.statut.value}" for d in biblio])
    
    with transaction(biblio, alice):
        biblio.emprunter(alice, "Dune", jour)
    assert len(alice.emprunts) == 1
    print("apres succes :", len(alice.emprunts))
    
    
