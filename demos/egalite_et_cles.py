"""Choisir une identité stable pour les ensembles et les clés."""

from dataclasses import dataclass


@dataclass(frozen=True)
class IdentiteLivre:
    titre_normalise: str

    @classmethod
    def depuis_titre(cls, titre):
        return cls(titre.strip().casefold())


def main():
    dune = IdentiteLivre.depuis_titre("Dune")
    autre = IdentiteLivre.depuis_titre(" DUNE ")
    stock = {dune: 12}
    print("Même valeur :", dune == autre)
    print("Même objet :", dune is autre)
    print("Stock avec une autre clé égale :", stock[autre])
    print("Éléments dans l’ensemble :", len({dune, autre}))
    assert dune == autre and dune is not autre and stock[autre] == 12


if __name__ == "__main__":
    main()
