"""Lire trois assertions sur une règle de stock indépendante."""

import unittest


def emprunter(stock):
    if stock <= 0:
        raise ValueError("stock épuisé")
    return stock - 1


class TestEmprunt(unittest.TestCase):
    def test_premier_emprunt(self):
        self.assertEqual(emprunter(12), 11)

    def test_borne(self):
        self.assertEqual(emprunter(1), 0)

    def test_epuise(self):
        with self.assertRaisesRegex(ValueError, "stock épuisé"):
            emprunter(0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
