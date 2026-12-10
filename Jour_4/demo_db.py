"""Scénario de correction du TP 4.3."""

import sqlite3
from contextlib import closing
from datetime import date

from donnees import CATALOGUE
from biblio_db import (
    QuotaDepasse, ajouter_adherent, charger_catalogue, connecter, creer_schema, emprunter, en_retard,
)


def stock(conn, titre):
    return conn.execute("SELECT stock FROM livre WHERE titre = ?", (titre,)).fetchone()[0]


if __name__ == "__main__":
    with closing(connecter()) as conn:
        creer_schema(conn)
        print("livres chargés :", charger_catalogue(conn, CATALOGUE))
        alice, bob = ajouter_adherent(conn, "Alice"), ajouter_adherent(conn, "Bob")
        reference = date(2026, 11, 19)
        emprunter(conn, alice, "Dune", date(2026, 10, 1))
        emprunter(conn, alice, "Ubik", date(2026, 11, 10))
        emprunter(conn, bob, "Hyperion", date(2026, 11, 15))
        print("stock de Dune :", stock(conn, "Dune"))
        try:
            emprunter(conn, alice, "Solaris", reference)
        except QuotaDepasse as erreur:
            print("QuotaDepasse :", erreur)
        else:
            raise AssertionError("Quota de deux attendu.")

        avant = stock(conn, "Solaris")
        try:
            emprunter(conn, 999, "Solaris", reference)
        except sqlite3.IntegrityError as erreur:
            print("IntegrityError :", erreur)
        else:
            raise AssertionError("La clé étrangère doit bloquer l'insertion.")
        apres = stock(conn, "Solaris")
        assert avant == apres == 5
        print("stock Solaris avant/après l'échec :", avant, apres)
        retards = en_retard(conn, reference)
        assert retards == [("Alice", "Dune", 28)]
        for nom, titre, jours in retards:
            print(f"en retard : {nom} {titre} {jours} jours")
        # Même un titre contenant des guillemets reste une valeur liée au paramètre.
        resultats = conn.execute(
            "SELECT titre FROM livre WHERE titre = ?", ("Dune' OR '1'='1",)
        ).fetchall()
        assert not resultats
        print("résultats pour le titre piégé :", len(resultats))
