"""TP 1.2 — calculer et vérifier les statistiques du stock."""

from decimal import Decimal

from Catalogue import CATALOGUE


def statistiques(livres):
    exemplaires = sum(livre["stock"] for livre in livres)
    valeur = sum(livre["prix"] * livre["stock"] for livre in livres)
    valeur_exacte = sum(Decimal(str(livre["prix"])) * livre["stock"] for livre in livres)
    plus_cher = max(livres, key=lambda livre: livre["prix"])
    assert Decimal(f"{valeur:.2f}") == valeur_exacte
    return len(livres), exemplaires, valeur_exacte, plus_cher


if __name__ == "__main__":
    titres, exemplaires, valeur, plus_cher = statistiques(CATALOGUE)
    assert (titres, exemplaires, valeur) == (8, 56, Decimal("462.30"))
    assert plus_cher["titre"] == "Hyperion" and plus_cher["prix"] == 10.50
    print(f"Titres : {titres}")
    print(f"Exemplaires : {exemplaires}")
    print(f"Valeur du stock : {valeur:.2f}")
    print(f"Livre le plus cher : {plus_cher['titre']} {plus_cher['prix']:.2f}")
