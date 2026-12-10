"""TP 1.5 — aligner les colonnes d'un rapport de stock."""

from decimal import Decimal

from Catalogue import CATALOGUE


def rapport(livres):
    entete = f"{'Titre':<16}{'Auteur':<16}{'Prix':>8}{'Stock':>6}{'Valeur':>10}"
    separation = "-" * len(entete)
    lignes = [entete, separation]
    total = Decimal("0")
    for livre in sorted(livres, key=lambda livre: livre["titre"]):
        prix = Decimal(str(livre["prix"]))
        valeur = prix * livre["stock"]
        total += valeur
        lignes.append(
            f"{livre['titre']:<16}{livre['auteur']:<16}{prix:>8.2f}"
            f"{livre['stock']:>6}{valeur:>10.2f}"
        )
    lignes.extend([separation, f"{'TOTAL':<46}{total:>10,.2f}"])
    return "\n".join(lignes)


if __name__ == "__main__":
    print(rapport(CATALOGUE))
