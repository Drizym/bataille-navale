

class Grille:
    def __init__(self, colonne, ligne):
        self.colonne = colonne
        self.ligne = ligne
        self.vide = "∿"
        self.grille = [self.vide for _ in range(colonne * ligne)]

    def afficher(self):
        for i in range(self.ligne):
            for j in range(self.colonne):
                print(self.grille[i * self.colonne + j], end=" ")
            print()

    def tirer(self, x, y):
        self.grille[y * self.colonne + x] = "x"

    def __str__(self):
        return "\n".join([" ".join(self.grille[i * self.colonne: (i + 1) * self.colonne]) for i in range(self.ligne)])
