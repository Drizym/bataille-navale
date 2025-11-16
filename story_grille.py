from grille import Grille

grille = Grille(colonne=8, ligne=5)

grille.afficher()

x, y = input("Entrez les coordonnées de la case à attaquer (x y): ").split()
x, y = int(x), int(y)

grille.tirer(x, y)

print(grille)
