"""TP 2.4 - WRAPS, FINALLY, CLOSURE, CACHE ET GROUPBY."""

from functools import wraps, lru_cache
from itertools import groupby
from time import perf_counter

from donnees import CATALOGUE, GROS_CATALOGUE
from Exo2_1 import charger

def chronometre(fonction):
    @wraps(fonction)
    def enveloppe(*args, **kwargs):
        debut = perf_counter()
        try:
            resultat = fonction(*args, **kwargs)
        finally:
            fin = perf_counter()
            print(f"{fonction.__name__} a pris {fin - debut:.6f} secondes")
        return resultat
    return enveloppe

def limiter(maximum):
    def decorateur(fonction):
        appels = 0
        @wraps(fonction)
        def enveloppe(*args, **kwargs):
            nonlocal appels
            if appels >= maximum:
                raise RuntimeError(f"Appel de {fonction.__name__} interdit après {maximum} appels")
            appels += 1
            return fonction(*args, **kwargs)
        return enveloppe
    return decorateur

def fib_naif(n):
    return n if n < 2 else fib_naif(n - 1) + fib_naif(n - 2)

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

@chronometre
@limiter(2)
def dire(texte):
    print(texte)
    
if __name__ == "__main__":
    assert chronometre(fib_naif)(24) == chronometre(fib)(24) == 46_368
    infos = fib.cache_info()
    assert (infos.hits, infos.misses) == (22, 25)
    print(infos)
    assert dire.__name__ == "dire"
    dire("premier")
    dire("deuxieme")
    try:
        dire("troisieme")
    except RuntimeError as erreur:
        print(erreur)
    
def auteur(livre):
    return livre["auteur"]

groupes = groupby(sorted(charger(GROS_CATALOGUE), key=auteur), key=auteur)
for nom, livres in groupes:
    total = sum(1 for _ in livres)
    if total > 1:
        print(f"{nom} : {total} livres")