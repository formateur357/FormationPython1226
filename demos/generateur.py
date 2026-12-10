"""Support p. 160 — reprendre un compte à rebours avec yield."""


def compte_a_rebours(n):
    while n > 0:
        yield n
        n -= 1


if __name__ == "__main__":
    compte = compte_a_rebours(3)
    print("Premier next :", next(compte))
    print("Éléments restants :", list(compte))
    print("Générateur épuisé :", list(compte))
