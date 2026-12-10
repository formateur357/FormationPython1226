"""Suivre un clic Qt jusqu’à la mise à jour d’une étiquette."""

import argparse

from PySide6.QtCore import Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QLabel, QPushButton, QVBoxLayout, QWidget


class Compteur(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("BiblioPy · Signal Qt")
        self.stock = 0
        self.affichage = QLabel("0 exemplaire")
        self.bouton = QPushButton("Ajouter un exemplaire")
        self.bouton.clicked.connect(self.ajouter)
        disposition = QVBoxLayout(self)
        disposition.addWidget(self.affichage)
        disposition.addWidget(self.bouton)

    def ajouter(self):
        self.stock += 1
        self.affichage.setText(f"{self.stock} exemplaire(s)")


def main():
    parseur = argparse.ArgumentParser()
    parseur.add_argument("--test", action="store_true")
    options = parseur.parse_args()
    app = QApplication([])
    fenetre = Compteur()
    fenetre.show()
    if options.test:
        QTest.mouseClick(fenetre.bouton, Qt.MouseButton.LeftButton)
        assert fenetre.stock == 1 and fenetre.affichage.text() == "1 exemplaire(s)"
        print("Clic Qt vérifié : 1 exemplaire")
        return 0
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
