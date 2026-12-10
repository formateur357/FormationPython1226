"""TP 4.2 - extraire des evenements et valider des formats de texte."""

import re
from collections import Counter

from donnees import DOSSIER

EVENEMENT = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<heure>\d{2}:\d{2}:\d{2}) "
    r"(?P<niveau>INFO|WARNING|ERROR) (?P<action>\w+) (?P<adherent>\w+) "
    r"(?P<titre>.+?)(?: \d+ jours)?"
)

DOMAINE = r"(?:[\w-]+\.)+[a-zA-Z]{2,}"
EMAIL = re.compile(r"[\w.+-]+@" + DOMAINE)

TELEPHONE = re.compile(
    r"""
    (?:0|\+33) 
    [1-9]
    (?P<sep>[ .-]?)
    [0-9]{2}(?:(?P=sep)[0-9]{2}){3}
    """, re.VERBOSE
    
)

def extraire(lignes):
    return (match.groupdict() for ligne in lignes if (match := EVENEMENT.fullmatch(ligne)))

if __name__ == "__main__":
    lignes = (DOSSIER / "journal.txt").read_text(encoding="utf-8").splitlines()
    evenements = list(extraire(lignes))
    niveaux = Counter(evenement["niveau"] for evenement in evenements)
    titres_alice = [e["titre"] for e in evenements if (e["adherent"] == "Alice")]
    assert niveaux == {"INFO": 3, "WARNING": 1, "ERROR": 1}
    assert titres_alice == ["Dune", "Solaris", "Dune"]
    assert evenements[1]["titre"] == "Ubik"
    print(f"{len(evenements)} lignes valides sur {len(lignes)}")
    print(niveaux, titres_alice, sep="\n")
    
    contacts = "Contacts : alice@exemple.fr, bob.martin@mairie.exemple.org et support@bibliopy.io"
    adresses = EMAIL.findall(contacts)
    print(adresses)
    
    for numero, valide in (
        ("01 23 45 67 89", True), ("+33612345678", True), ("06.12.34.56.78", True),
        ("0012345678", False), ("01 23 45 67", False), ("06.12 34.56.78",  False)
    ):
        assert bool(TELEPHONE.fullmatch(numero)) == valide
        print(numero, valide)