"""Traduire une erreur technique en erreur métier en gardant sa cause."""


class TitreInconnu(LookupError):
    pass


def stock(catalogue, titre):
    try:
        return catalogue[titre]
    except KeyError as cause:
        raise TitreInconnu(f"Titre absent : {titre}") from cause


def main():
    catalogue = {"Dune": 12}
    print("Stock connu :", stock(catalogue, "Dune"))
    try:
        stock(catalogue, "Ubik")
    except TitreInconnu as erreur:
        print("Message métier :", erreur)
        print("Cause technique :", type(erreur.__cause__).__name__)
        assert isinstance(erreur.__cause__, KeyError)
    else:
        raise AssertionError("Le titre inconnu doit produire une erreur")


if __name__ == "__main__":
    main()
