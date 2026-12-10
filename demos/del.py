x = 42

del x

# print(x)  # This will raise a NameError since x has been deleted

liste = [1, 2, 3, 4, 5]
del liste[2]  # This will delete the element at index 2 (value 3)
print(liste)  # This will print [1, 2, 4, 5]   

del liste[2:]
print(liste)

livre = {
    "titre": "Dune",
    "annee": 1965
}

del livre["annee"]
print(livre)

class Livre:
    def __init__(self):
        self.annee = 2000
        
l = Livre()

del l.annee

# print(l.annee)
# Attribute Error

Livre2 = type("Livre2", (), {"annee": 2000})

del Livre2.annee

# print(Livre2.annee)
# Error

a = [10, 20, 30]
b = a

del a
print(b)

class Livre3:
    def __del__(self):
        print("Finalisation du livre3")
        
a = Livre3()
b = a
    
del a # rien ne s'affiche
del b # Finalisation du livre3