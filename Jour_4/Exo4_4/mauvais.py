import os, sys


def Calc(a, b):
    resultat = []
    x = 10
    if a == None:
        return
    for i in range(len(b)):
        resultat.append(b[i] * a)
    return resultat
