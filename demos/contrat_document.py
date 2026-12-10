"""Le même appel calcule une échéance pour deux documents."""

from abc import ABC, abstractmethod
from datetime import date, timedelta


class Document(ABC):
    def __init__(self, titre):
        self.titre = titre

    @property
    @abstractmethod
    def duree_pret(self):
        """Nombre de jours accordés."""


class Livre(Document):
    @property
    def duree_pret(self):
        return 21


class DVD(Document):
    @property
    def duree_pret(self):
        return 7


def echeance(document, depart):
    return depart + timedelta(days=document.duree_pret)


def main():
    depart = date(2026, 11, 19)
    for document in (Livre("Dune"), DVD("Alien")):
        print(document.titre, echeance(document, depart))
    assert echeance(Livre("Dune"), depart) == date(2026, 12, 10)
    assert echeance(DVD("Alien"), depart) == date(2026, 11, 26)
    try:
        Document("incomplet")
    except TypeError as erreur:
        print("Contrat abstrait :", type(erreur).__name__)
    else:
        raise AssertionError("Document devrait rester abstrait")


if __name__ == "__main__":
    main()
