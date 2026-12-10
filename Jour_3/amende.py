"""TP 3.4 - injecter la regle de calcul selon le document"""

from abc import ABC, abstractmethod
from datetime import date

from modele import DVD, Livre, Statut
from service import Adherent, Bibliotheque

class Amende(ABC):
    @abstractmethod
    def calculer(self, jours_retard) -> float:
        """Calculer une amende pour un nombre de jours positifs ou nul."""
        
class AmendeLivre(Amende):
    def calculer(self, jours_retard):
        return round(jours_retard * 0.10, 2)

class AmendeDVD(Amende):
    def calculer(self, jours_retard):
        return min(jours_retard * 0.50, 10.0)
    
class BibliothequeAvecAmendes(Bibliotheque):
    def __init__(self, strategies):
        super().__init__()
        self._strategies = strategies
        
    def rendre(self, emprunt, aujourdhui):
        jours_retard = max(0, (aujourdhui - emprunt.retour_prevu).days)
        montant = self._strategies[type(emprunt.document)].calculer(jours_retard)
        emprunt.adherent.emprunts.remove(emprunt)
        emprunt.document.statut = Statut.DISPONIBLE
        return montant
    
if __name__ == "__main__":
    debut, retour = date(2026, 10, 1), date(2026, 11, 19)
    biblio = BibliothequeAvecAmendes({Livre: AmendeLivre(), DVD: AmendeDVD()})
    alice = Adherent("Alice")
    
    for document, attendu in ((Livre("Dune"), 2.80), (DVD("Alien"), 10.0)):
        biblio.ajouter(document)
        pret = biblio.emprunter(alice, document.titre, debut)
        montant = biblio.rendre(pret, retour)
        
        assert montant == attendu and document.statut is Statut.DISPONIBLE
        print(f"{type(document).__name__} : {pret.retour_prevu} -> {montant} $")
        
    autre = BibliothequeAvecAmendes({Livre: AmendeDVD()})
    autre.ajouter(Livre("Dune"))
    pret = autre.emprunter(alice, "Dune", debut)
    montant = autre.rendre(pret, retour)
    assert montant == 10.0
    print(f"Livre facture au tarif DVD : {montant} $")
        