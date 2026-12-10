"""TP 3.2 -vpret metier et parcours de catalogue."""

from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import ClassVar

from erreurs import DocumentInconnu, Indisponible, QuotaDepasse
from modele import DVD, Document, Statut, Livre

@dataclass
class Adherent:
    nom: str
    emprunts: list["Emprunt"] = field(default_factory=list, repr=False, compare=False)
    QUOTA: ClassVar[int] = 2
    
@dataclass(frozen=True)
class Emprunt:
    adherent: Adherent
    document: Document
    date_pret: date
    
    @property
    def retour_prevu(self):
        return self.date_pret + timedelta(days=self.document.duree_pret)
    
class Bibliotheque:
    def __init__(self):
        self._documents = {}
        
    def ajouter(self, document):
        if document.titre in self:
            raise ValueError(f"Titre deja present: {document.titre}")
        self._documents[document.titre] = document
        
    def emprunter(self, adherent, titre, aujourdhui):
        document = self[titre]
        if document.statut is Statut.EMPRUNTE:
            raise Indisponible(titre)
        
        if len(adherent.emprunts) >= adherent.QUOTA:
            raise QuotaDepasse(adherent.nom)
        
        emprunt = Emprunt(adherent, document, aujourdhui)
        adherent.emprunts.append(emprunt)
        document.statut = Statut.EMPRUNTE
        
        return emprunt
    
    def __iter__(self):
        return iter(sorted(self._documents.values()))
    
    def __len__(self):
        return len(self._documents)
    
    def __getitem__(self, titre):
        try:
            return self._documents[titre]
        except KeyError:
            raise DocumentInconnu(titre) from None
    def __contains__(self, titre):
        return titre in self._documents
    
if __name__ == "__main__":
    biblio = Bibliotheque()
    for document in (Livre("Dune"), Livre("Ubik"), DVD("Alien"), Livre("Solaris")):
        biblio.ajouter(document)
    
    alice, bob = Adherent("Alice"), Adherent("Bob")
    jour = date(2026, 11, 19)
    emprunt = biblio.emprunter(alice, "Dune", jour)
    
    assert emprunt.retour_prevu == date(2026, 12, 10)
    print("retour prevu :", emprunt.retour_prevu)
    
    biblio.emprunter(alice, "Alien", jour)
    for personne, titre, attendu in (
        (bob, "Dune", Indisponible),
        (alice, "Ubik", QuotaDepasse),
        (bob, "Inconnu", DocumentInconnu),
    ):
        try:
            biblio.emprunter(personne, titre, jour)
        except attendu as erreur:
            print(f"{type(erreur).__name__} : {erreur}")
        else:
            raise AssertionError(f"{attendu.__name__} attendu")