"""TP 4.4 - exemple annote et corrige pour les trois analyseurs."""

def multiplier(facteur: float | None, valeurs: list[float]) -> list[float]:
    """Multiplier chaque valeur, ou renvoyer une liste vide sans facteur."""
    if facteur is None:
        return []
    return [valeur * facteur for valeur in valeurs]