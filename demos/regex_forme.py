"""Distinguer préfixe, présence et validation d’une date."""

import re
from datetime import date

FORME = re.compile(r"(?P<annee>\d{4})-(?P<mois>\d{2})-(?P<jour>\d{2})")


def main():
    texte = "2026-02-31 suivi du diagnostic"
    print("Préfixe reconnu :", FORME.match(texte).groupdict())
    print("Champ complet valide :", bool(FORME.fullmatch(texte)))

    candidat = "2026-02-31"
    assert FORME.fullmatch(candidat)
    try:
        date.fromisoformat(candidat)
    except ValueError:
        print("Date impossible malgré une forme correcte")
    else:
        raise AssertionError("Le 31 février doit être refusé")

    assert FORME.search("rapport du 2026-02-28").group() == "2026-02-28"


if __name__ == "__main__":
    main()
