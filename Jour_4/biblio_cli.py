"""TP 4.1 - une sortie machine sur stout, des journaux sur stderr."""

import argparse
import json
import logging
from pathlib import Path

from donnees import GROS_CATALOGUE
from biblio_io import charger, filtrer

LOG = logging.getLogger("biblio")

def build_parser():
    parser = argparse.ArgumentParser(description="Consulter le catalogue BiblioPy.")
    parser.add_argument("-v", action="store_true", help="afficher les journaux de diagnostic")
    parser.add_argument("--fichier", type=Path, default=GROS_CATALOGUE, help="fichier CSV")
    commandes = parser.add_subparsers(dest="commande", required=True)
    lister = commandes.add_parser("lister", help="afficher les titres")
    lister.add_argument("--prix-max", type=float)
    lister.add_argument("--auteur")
    lister.add_argument("--format", choices=("table", "json"), default="table")
    commandes.add_parser("stats", help="resumer le stock")
    return parser

def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.v else logging.WARNING,
        format="%(levelname)s:%(name)s:%(message)s",
    )
    
    try:
        livres = charger(args.fichier)
    except FileNotFoundError:
        LOG.error("fichier introuvable : %s", args.fichier)
        return 2
    
    LOG.debug("%d titres charges depuis %s", len(livres), args.fichier)
    if args.commande == "stats":
        valeur = sum(livre["prix"] * livre["stock"] for livre in livres)
        print(f"{len(livres)} titres, valeur du stock {valeur:.2f}")
    else:
        selection = filtrer(livres, prix_max=args.prix_max, auteur=args.auteur)
        if args.format == "json":
            print(json.dumps(selection, ensure_ascii=False, indent=2))
        else:
            for livre in selection:
                print(f"{livre['titre']:<16} {livre['auteur']:<16} {livre['prix']:>5.2f}")
        return 0
    
if __name__ == "__main__":
    raise SystemExit(main())
    