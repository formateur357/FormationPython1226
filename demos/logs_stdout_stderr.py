"""Vérifier stdout, stderr et le statut depuis un processus appelant."""

import argparse
import json
import logging
import subprocess
import sys
from pathlib import Path


def enfant(argv):
    parseur = argparse.ArgumentParser()
    parseur.add_argument("--prix-max", type=float, required=True)
    args = parseur.parse_args(argv)
    logging.basicConfig(level=logging.DEBUG)
    catalogue = [{"titre": "Dune", "prix": 9.9}, {"titre": "Ubik", "prix": 6.9}]
    selection = [livre for livre in catalogue if livre["prix"] <= args.prix_max]
    logging.debug("%d titre(s) retenu(s)", len(selection))
    print(json.dumps(selection, ensure_ascii=False))


def lancer(prix_max):
    return subprocess.run(
        [sys.executable, str(Path(__file__).resolve()), "--enfant", "--prix-max", prix_max],
        capture_output=True,
        text=True,
        check=False,
        timeout=5,
    )


def main():
    valide = lancer("8")
    print("Données reçues sur stdout :", valide.stdout.strip())
    print("Diagnostic reçu sur stderr :", valide.stderr.strip())
    assert valide.returncode == 0 and json.loads(valide.stdout)[0]["titre"] == "Ubik"
    assert "DEBUG" in valide.stderr

    invalide = lancer("abc")
    print("Code pour un prix invalide :", invalide.returncode)
    assert invalide.returncode == 2 and not invalide.stdout


if __name__ == "__main__":
    if sys.argv[1:2] == ["--enfant"]:
        enfant(sys.argv[2:])
    else:
        main()
