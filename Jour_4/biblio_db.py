"""TP 4.3 - emprunts SQLite et requetes parametrees."""

import sqlite3

from biblio_io import charger

SCHEMA = """
CREATE TABLE livre (
    id INTEGER PRIMARY KEY,
    titre TEXT NOT NULL UNIQUE,
    auteur TEXT NOT NULL,
    annee INTEGER NOT NULL,
    prix REAL NOT NULL,
    stock INTEGER NOT NULL CHECK (stock >= 0)
);
CREATE TABLE adherent (id INTEGER PRIMARY KEY, nom TEXT NOT NULL);
CREATE TABLE emprunt (
    id INTEGER PRIMARY KEY,
    adherent_id INTEGER NOT NULL REFERENCES adherent(id),
    livre_id INTEGER NOT NULL REFERENCES livre(id),
    date_pret TEXT NOT NULL,
    date_retour TEXT
);
"""


class Indisponible(LookupError):
    """Le titre est absent ou son stock est epuise."""
    
class QuotaDepasse(ValueError):
    """Un adherent ne peut avoir plus de deux prets actifs."""
    
def connecter(chemin=":memory:"):
    conn = sqlite3.connect(chemin)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def creer_schema(conn):
    conn.executescript(SCHEMA)
    
def charger_catalogue(conn, chemin):
    with conn:
        curseur = conn.executemany(
            "INSERT INTO livre(titre, auteur, annee, prix, stock) "
            "VALUES (:titre, :auteur, :annee, :prix, :stock)",
            charger(chemin),
        )
    return curseur.rowcount

def ajouter_adherent(conn, nom):
    with conn:
        curseur = conn.execute("INSERT INTO adherent(nom) VALUES (?)", (nom,))
    return curseur.lastrowid

def emprunter(conn, adherent_id, titre, jour):
    conn.execute("BEGIN IMMEDIATE")
    with conn:
        actifs = conn.execute(
            "SELECT count(*) FROM emprunt WHERE adherent_id = ? AND date_retour IS NULL",
            (adherent_id,),
        ).fetchone()[0]
        if actifs >= 2:
            raise QuotaDepasse(f"adherent {adherent_id}")
        livre = conn.execute("SELECT id, stock FROM livre WHERE titre = ?", (titre,)).fetchone()
        if livre is None or livre["stock"] <= 0:
            raise Indisponible(titre)
        conn.execute("UPDATE livre SET stock = stock - 1 WHERE id = ?", (livre["id"],))
        curseur = conn.execute(
            "INSERT INTO emprunt(adherent_id, livre_id, date_pret) VALUES (?, ?, ?)", (adherent_id, livre["id"], jour.isoformat()),
        )
    return curseur.lastrowid

def en_retard(conn, aujourdhui):
    resultat = conn.execute(
        """
        SELECT adherent.nom, livre.titre, CAST(julianday(:jour) - julianday(date(emprunt.date_pret, '+21 days')) AS INTEGER) AS jours
        FROM emprunt
        JOIN adherent ON adherent_id = emprunt.adherent_id
        JOIN livre ON livre.id = emprunt.livre_id
        WHERE emprunt.date_retour IS NULL AND date(emprunt.date_pret, '+21 days') < :jour
        ORDER BY jours DESC, adherent.nom, livre.titre
        """,
        {"jour": aujourdhui.isoformat()},
    )
    return [tuple(ligne) for ligne in resultat]
