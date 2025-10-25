"""
User Story : "Plouf dans l'eau"

Utilisateur : un joueur
Story : On veut pouvoir gérer les tirs de l'adversaire

Actions :
    1. créer une grille à 5 lignes et 8 colonnes
    2. afficher la grille à l'écran
    3. demander à l'utilisateur de rentrer deux coordonnées x et y
    4. tirer à l'endroit indiqué sur la grille
    5. retour en 2
"""

from grille import Grille


def main():
    # 1. Créer une grille à 5 lignes et 8 colonnes
    grille = Grille(5, 8)

    while True:
        # 2. Afficher la grille à l'écran
        # grille.afficher()

        # 3. Demander à l'utilisateur de rentrer deux coordonnées x et y
        # try:
        #     x = int(input("Entrez la coordonnée x (colonne) : "))
        #     y = int(input("Entrez la coordonnée y (ligne) : "))
        # except ValueError:
        #     print("Veuillez entrer des nombres valides.")
        #     continue

        # 4. Tirer à l'endroit indiqué sur la grille
        # resultat = grille.tirer(x, y)
        # print(f"Résultat du tir : {resultat}")

        # Temporaire : sortir de la boucle pour éviter une boucle infinie
        break


if __name__ == "__main__":
    main()
