from copy import deepcopy
import sys

def main():
    catalogue = [{"titre": "Dune", "stock": 12, "taille": {"dimension": (20, 15)}}, 
                 {"titre": "1984", "stock": 8, "taille": {"dimension": (18, 12)}}, 
                 {"titre": "Le Meilleur des mondes", "stock": 5, "taille": {"dimension": (22, 16)}}]
    alias = catalogue
    copie = catalogue.copy()
    copie_independante = deepcopy(catalogue)
    
    copie[0]["stock"] -= 1
    print("Meme liste avec alias :", alias is catalogue)
    print("Meme liste avec copy :", copie is catalogue)
    print("Meme liste avec copy_independante :", copie is catalogue)
    print("Meme livre avec copy[0] :", copie[0] is catalogue[0])
    print("Meme livre avec copy_independante[0] :", copie_independante[0] is catalogue[0])
    print("Stocks :", [x[0]["stock"] for x in (catalogue, alias, copie, copie_independante)])
    assert [x[0]["stock"] for x in (catalogue, alias, copie, copie_independante)] == [11, 11, 11, 12]
    
if __name__ == "__main__":
    main()