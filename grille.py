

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

    def tirer(self, ligne, colonne, touche='x'):
        """Marque la grille au point (ligne, colonne) avec le caractère `touche` (par défaut 'x').

        Les paramètres sont dans l'ordre (ligne, colonne).
        """
        self.grille[ligne * self.colonne + colonne] = touche

    def ajoute(self, bateau):
        """Place le bateau sur la grille en remplaçant par '⛵' les positions occupées.

        Le placement ne se fait que si TOUTES les positions du bateau sont à l'intérieur
        des dimensions de la grille. Sinon la grille reste inchangée.
        """
        # vérifier que toutes les positions sont valides
        for (r, c) in bateau.positions:
            # r correspond à la ligne, c à la colonne
            if r < 0 or c < 0 or r >= self.ligne or c >= self.colonne:
                return

        # déterminer la marque à utiliser (si le bateau a un attribut 'marque')
        marque = getattr(bateau, 'marque', "⛵")
        # si tout est valide, placer le bateau
        for (r, c) in bateau.positions:
            self.grille[r * self.colonne + c] = marque

    def __str__(self):
        return "\n".join([" ".join(self.grille[i * self.colonne: (i + 1) * self.colonne]) for i in range(self.ligne)])
