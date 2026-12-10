"""TP 1.4 — compter les mots d'abord avec un dict, puis avec Counter."""

from collections import Counter
from string import punctuation

TEXTE = (
    "Python est un langage simple. Python est lisibles et Python est "
    "puissant : un langage pour apprendre, un langage pour travailler."
)

def compter(texte, mots_vides=()):
    separateurs = str.maketrans({signe: " "  for signe in punctuation})
    mots = [mot for mot in texte.lower().translate(separateurs).split() if mot not in mots_vides]
    frequences = {}
    for mot in mots:
        frequences[mot] = frequences.get(mot, 0) + 1
    compteur = Counter(mots)
    assert frequences == compteur
    return compteur

if __name__ == "__main__":
    for mot, total in compter(TEXTE).most_common(5):
        print(f"{mot} : {total} occurrence(s)")