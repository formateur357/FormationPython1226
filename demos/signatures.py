"""Défaut mutable, argument nommé et test en deux appels."""


def ajouter_partage(titre, titres=[]):  # Piège intentionnel pour cette démo.
    titres.append(titre)
    return titres


def ajouter(titre, *, titres=None):
    if titres is None:
        titres = []
    titres.append(titre)
    return titres


def main():
    premier = ajouter_partage("Dune")
    second = ajouter_partage("Ubik")
    print("Défaut partagé :", premier is second, premier)
    assert premier is second

    premier, second = ajouter("Dune"), ajouter("Ubik")
    print("Défauts indépendants :", premier, second)
    print("Liste fournie explicitement :", ajouter("Solaris", titres=second))
    assert premier == ["Dune"] and second == ["Ubik", "Solaris"]


if __name__ == "__main__":
    main()
