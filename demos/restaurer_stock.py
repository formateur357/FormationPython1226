"""Mettre en évidence l’effet d’un rollback sur l’objet d’origine."""

from contextlib import contextmanager


@contextmanager
def transaction(stock):
    precedent = stock.copy()
    try:
        yield
    except LookupError:
        stock.clear()
        stock.update(precedent)
        raise


def main():
    stock = {"Dune": 12, "Ubik": 0}
    reference = stock
    try:
        with transaction(stock):
            stock["Dune"] -= 1
            if stock["Ubik"] == 0:
                raise LookupError("Ubik indisponible")
    except LookupError as erreur:
        print(erreur, "| après annulation :", reference)

    assert reference is stock and stock == {"Dune": 12, "Ubik": 0}
    with transaction(stock):
        stock["Dune"] -= 1
    print("Après succès :", stock)
    assert stock["Dune"] == 11


if __name__ == "__main__":
    main()
