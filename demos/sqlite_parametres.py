"""Support p. 375–383 — transaction et paramètres avec SQLite."""

import sqlite3
from contextlib import closing

if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as connexion:
        with connexion:
            connexion.execute("CREATE TABLE livre(titre TEXT, stock INTEGER)")
            connexion.execute("INSERT INTO livre VALUES (?, ?)", ("Dune", 12))
            connexion.execute("INSERT INTO livre VALUES (?, ?)", ("L'Étranger", 4))
        requete = "SELECT stock FROM livre WHERE titre = ?"
        print(connexion.execute(requete, ("Dune",)).fetchone())
        ligne = connexion.execute(requete, ("L'Étranger",)).fetchone()
        print("Avec une apostrophe dans le titre :", ligne)
        assert ligne == (4,)
