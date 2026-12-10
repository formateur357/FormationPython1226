"""Lire une condition, une valeur absente et un motif structurel."""


def lire_commande(commande):
    match commande:
        case {"action": "emprunter", "titre": titre, "stock": stock} if stock is None:
            return f"{titre} : stock inconnu"
        case {"action": "emprunter", "titre": titre, "stock": stock} if stock > 0:
            return f"{titre} : emprunt possible"
        case {"action": "emprunter", "titre": titre, "stock": stock} if stock == 0:
            return f"{titre} : épuisé"
        case _:
            return "commande inconnue"


def main():
    resultats = []
    for stock in (None, 0, 3):
        resultat = lire_commande({"action": "emprunter", "titre": "Dune", "stock": stock})
        print(resultat)
        resultats.append(resultat)
    assert resultats == ["Dune : stock inconnu", "Dune : épuisé", "Dune : emprunt possible"]
    assert lire_commande({"action": "mettre à jour"}) == "commande inconnue"


if __name__ == "__main__":
    main()
