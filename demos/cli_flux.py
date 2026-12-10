"""Garder une réponse JSON exploitable et journaliser sur stderr."""

import argparse
import json
import logging


def main(argv=None):
    parseur = argparse.ArgumentParser(description=__doc__)
    parseur.add_argument("--prix-max", type=float, default=10)
    parseur.add_argument("-v", action="store_true")
    args = parseur.parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.v else logging.WARNING)

    catalogue = [{"titre": "Dune", "prix": 9.9}, {"titre": "Ubik", "prix": 6.9}]
    selection = [livre for livre in catalogue if livre["prix"] <= args.prix_max]
    logging.debug("%d titre(s) retenu(s) sur %d", len(selection), len(catalogue))
    print(json.dumps(selection, ensure_ascii=False))


if __name__ == "__main__":
    main()
