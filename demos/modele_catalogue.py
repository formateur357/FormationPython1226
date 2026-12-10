"""Vérifier les règles de saisie qu’utiliseront deux vues."""

import unittest
from dataclasses import dataclass, field


@dataclass
class Catalogue:
    annees: dict[str, int] = field(default_factory=dict)

    def ajouter(self, titre, annee):
        cle = titre.strip().casefold()
        if not cle:
            raise ValueError("titre vide")
        if cle in self.annees:
            raise ValueError("titre déjà présent")
        self.annees[cle] = int(annee)


class TestCatalogue(unittest.TestCase):
    def test_doublon_conserve_le_modele(self):
        catalogue = Catalogue()
        catalogue.ajouter("Dune", "1965")
        with self.assertRaisesRegex(ValueError, "déjà présent"):
            catalogue.ajouter(" DUNE ", "2026")
        self.assertEqual(catalogue.annees, {"dune": 1965})

    def test_annee_invalide(self):
        catalogue = Catalogue()
        with self.assertRaises(ValueError):
            catalogue.ajouter("Dune", "19x9")
        self.assertFalse(catalogue.annees)


if __name__ == "__main__":
    unittest.main(verbosity=2)
