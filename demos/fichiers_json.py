"""Lire un vrai CSV, typer une ligne et faire un aller-retour JSON."""

import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory


def main():
    with TemporaryDirectory() as temporaire:
        dossier = Path(temporaire)
        csv_path = dossier / "catalogue.csv"
        csv_path.write_text('titre,stock\n"L’Étranger, édition poche",4\n', encoding="utf-8")

        with csv_path.open(encoding="utf-8", newline="") as fichier:
            ligne = next(csv.DictReader(fichier))
        print("Type en entrée :", type(ligne["stock"]).__name__)
        livre = {"titre": ligne["titre"], "stock": int(ligne["stock"])}

        json_path = dossier / "catalogue.json"
        json_path.write_text(json.dumps(livre, ensure_ascii=False, indent=2), encoding="utf-8")
        relu = json.loads(json_path.read_text(encoding="utf-8"))
        print("Titre relu :", relu["titre"])
        print("Type en sortie :", type(relu["stock"]).__name__)
        assert relu == livre and relu["stock"] == 4


if __name__ == "__main__":
    main()
