"""TP 3.1 - abstraction, et heritage"""

from abc import ABC, abstractmethod
from enum import Enum

from functools import total_ordering

class Statut(Enum):
    DISPONIBLE = "disponible"
    EMPRUNTE = "emprunte"

@total_ordering
class Document(ABC):
    def __init__(self, titre):
        self._titre = titre.strip()
        if not self._titre:
            raise ValueError("Le titre ne peut pas etre vide")
        self.statut = Statut.DISPONIBLE
        
    @property
    def titre(self):
        return self._titre
    
    @property
    @abstractmethod
    def duree_pret(self) -> int:
        """Nombre de jours autorises pour un pret"""
        
    def __repr__(self):
        return f"{type(self).__name__}({self.titre!r})"
    
    def __eq__(self, autre):
        if not isinstance(autre, Document):
            return NotImplemented
        return (type(self), self.titre.casefold()) == (type(autre), autre.titre.casefold())
    
    def __hash__(self):
        return hash((type(self), self.titre.casefold()))
    
    def __lt__(self, autre):
        if not isinstance(autre, Document):
            return NotImplemented
        return (self.titre.casefold(), type(self).__name__) < (
            autre.titre.casefold(), type(autre).__name__
        )

class Livre(Document):
    def __init__(self, titre, auteur=""):
        super().__init__(titre)
        self.auteur = auteur
        
    @property
    def duree_pret(self):
        return 21
    
class DVD(Document):
    @property
    def duree_pret(self):
        return 7
    
if __name__ == "__main__":
    livre, dvd = Livre("Dune", "Franck Herbert"), DVD("Alien")
    assert isinstance(Livre, Document)
    assert issubclass(Livre, Document)
    print(livre.duree_pret, dvd.duree_pret, livre.statut.value)
    print([classe.__name__ for classe in Livre.__mro__])
    try:
        Document("x")
    except TypeError as erreur:
        print(f"TypeError: {erreur}")
    else:
        raise AssertionError("Document est abstraite.")