"""Support p. 238–239 — valider un prix au moment de l'affectation."""


class Livre:
    def __init__(self, prix):
        self.prix = prix

    @property
    def prix(self):
        return self._prix

    @prix.setter
    def prix(self, valeur):
        if valeur < 0:
            raise ValueError("Le prix doit être positif ou nul.")
        self._prix = valeur


if __name__ == "__main__":
    livre = Livre(9.90)
    try:
        livre.prix = -1
    except ValueError as erreur:
        print(erreur)
    print(f"Prix conservé : {livre.prix:.2f}")
