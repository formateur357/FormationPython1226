"""TP 2.5 — squelette exécutable pour valider les relations UML."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import ClassVar


class Document(ABC):
    def __init__(self, titre):
        self.titre = titre
        self.disponible = True

    @property
    @abstractmethod
    def duree_pret(self) -> int:
        """Nombre de jours de prêt."""


class Livre(Document):
    @property
    def duree_pret(self):
        return 21


class DVD(Document):
    @property
    def duree_pret(self):
        return 7


@dataclass
class Adherent:
    nom: str
    emprunts: list["Emprunt"] = field(default_factory=list, repr=False)
    QUOTA: ClassVar[int] = 2


@dataclass
class Emprunt:
    adherent: Adherent
    document: Document


class Bibliotheque:
    def __init__(self):
        self.documents: dict[str, Document] = {}

    def ajouter(self, document):
        self.documents[document.titre] = document

    def emprunter(self, adherent, titre):
        document = self.documents[titre]
        if not document.disponible or len(adherent.emprunts) >= adherent.QUOTA:
            raise ValueError("Prêt impossible.")
        emprunt = Emprunt(adherent, document)
        adherent.emprunts.append(emprunt)
        document.disponible = False
        return emprunt


if __name__ == "__main__":
    biblio = Bibliotheque()
    biblio.ajouter(Livre("Dune"))
    alice = Adherent("Alice")
    emprunt = biblio.emprunter(alice, "Dune")
    assert emprunt in alice.emprunts and not emprunt.document.disponible
    print(f"{emprunt.document.titre} emprunté {emprunt.document.duree_pret} jours")
    try:
        Document("x")
    except TypeError as erreur:
        print(f"TypeError : {erreur}")
    else:
        raise AssertionError("Document est abstraite.")
