"""Observer les frontières d’une chaîne et d’une liste."""

def main():
    titre = "Dune"
    print("Dernier caractère :", titre[-1])
    print("Entre les bornes 1 et 3 :", titre[1:3])
    print("Tranche au-delà de la fin :", repr(titre[4:9]))
    assert titre[1:3] == "un" and titre[4:9] == ""
    try:
        titre[4]
    except IndexError:
        print("Indice 4 : hors limites")
    else:
        raise AssertionError("L’indice doit être hors limites")


if __name__ == "__main__":
    main()
