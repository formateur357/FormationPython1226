"""Tp 3.2 - exceptions metier."""

class BiblioError(Exception):
    """Racine des erreurs de BiblioPy"""
    
class DocumentInconnu(BiblioError):
    """Titre absent du catalogue"""
    
class Indisponible(BiblioError):
    """Document deja emprunte."""
    
class QuotaDepasse(BiblioError):
    """Nombre de prets actifs maximal atteint."""
