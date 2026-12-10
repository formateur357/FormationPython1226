"""Provoquer une erreur métier locale et contrôler l’atomicité SQLite."""

import sqlite3
from contextlib import closing


def main():
    with closing(sqlite3.connect(":memory:")) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.executescript(
            """
            CREATE TABLE livre (titre TEXT PRIMARY KEY, stock INTEGER CHECK (stock >= 0));
            CREATE TABLE pret (titre TEXT REFERENCES livre(titre));
            INSERT INTO livre VALUES ('Dune', 12);
            """
        )
        try:
            with conn:
                conn.execute("UPDATE livre SET stock = stock - 1 WHERE titre = ?", ("Dune",))
                conn.execute("INSERT INTO pret VALUES (?)", ("Titre absent",))
        except sqlite3.IntegrityError as erreur:
            print("Emprunt refusé :", erreur)
        else:
            raise AssertionError("La clé étrangère doit bloquer l’insertion")
        stock = conn.execute("SELECT stock FROM livre WHERE titre = ?", ("Dune",)).fetchone()[0]
        print("Stock après annulation :", stock)
        assert stock == 12


if __name__ == "__main__":
    main()
