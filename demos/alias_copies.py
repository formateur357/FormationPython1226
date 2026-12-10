"""Observer alias, copie extérieure et copie des objets imbriqués."""

from copy import deepcopy


def main():
    catalogue = [{"titre": "Dune", "stock": 12}]
    alias = catalogue
    copie = catalogue.copy()
    copie_independante = deepcopy(catalogue)

    copie[0]["stock"] -= 1
    print("Même liste avec alias :", alias is catalogue)
    print("Même liste avec copy  :", copie is catalogue)
    print("Même livre avec copy  :", copie[0] is catalogue[0])
    print("Stocks :", [x[0]["stock"] for x in (catalogue, alias, copie, copie_independante)])
    assert [x[0]["stock"] for x in (catalogue, alias, copie, copie_independante)] == [11, 11, 11, 12]


if __name__ == "__main__":
    main()
