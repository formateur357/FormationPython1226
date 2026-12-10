"""TP2.2 - exporter puis verifier un aller-retour JSON"""

import json
from pathlib import Path

from donnees import CATALOGUE
from Exo2_1 import charger, filtrer

def exporter(source, dossier):
    livres = filtrer(charger(source), prix_max=8)
    dossier.mkdir(parents=True, exist_ok=True)
    chemin = dossier / "livres.json"
    with (chemin).open("w", encoding="utf-8") as fichier:
        json.dump(livres, fichier, ensure_ascii=False, indent=2)
    assert json.loads(chemin.read_text(encoding="utf-8")) == livres
    return chemin

if __name__ == "__main__":
    chemin = exporter(CATALOGUE, Path("export"))
    print(f"Fichier JSON créé : {chemin} - {chemin.stat().st_size} octets")
    print(sorted(fichier.name for fichier in chemin.parent.glob("*.json")))