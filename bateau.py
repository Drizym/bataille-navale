

class Bateau:
    def __init__(self, ligne, colonne, longueur=1, vertical=False):
        self.ligne = ligne
        self.colonne = colonne
        self.longueur = longueur
        self.vertical = vertical

    @property
    def positions(self):
        """Liste des positions occupées par le bateau (tuple ligne, colonne).

        Triée par ligne croissante si vertical, ou par colonne croissante si horizontal.
        """
        pos = []
        for i in range(self.longueur):
            if self.vertical:
                pos.append((self.ligne + i, self.colonne))
            else:
                pos.append((self.ligne, self.colonne + i))
        return pos

    def coule(self, grille):
        """Retourne True si toutes les cases occupées par le bateau dans la grille
        contiennent 'x' (touché). Le paramètre `grille` est une instance de Grille
        ou un objet avec l'attribut `grille` (liste de caractères).
        """
        # accepter à la fois 'x' et '💣' comme marqueurs de touches
        for (r, c) in self.positions:
            if grille.grille[r * grille.colonne + c] not in ('x', '💣'):
                return False
        return True


class PorteAvion(Bateau):
    def __init__(self, ligne, colonne, vertical=False):
        super().__init__(ligne, colonne, longueur=4, vertical=vertical)
        self.marque = "🚢"


class Croiseur(Bateau):
    def __init__(self, ligne, colonne, vertical=False):
        super().__init__(ligne, colonne, longueur=3, vertical=vertical)
        self.marque = "⛴"


class Torpilleur(Bateau):
    def __init__(self, ligne, colonne, vertical=False):
        super().__init__(ligne, colonne, longueur=2, vertical=vertical)
        self.marque = "🚣"


class SousMarin(Bateau):
    def __init__(self, ligne, colonne, vertical=False):
        super().__init__(ligne, colonne, longueur=2, vertical=vertical)
        self.marque = "🐟"
