from grille import Grille
import pytest
import sys
from pathlib import Path

# Ajouter le répertoire parent au path pour permettre l'import
sys.path.insert(0, str(Path(__file__).parent.parent))


def test_init():
    grille = Grille(colonne=8, ligne=5)
    assert grille.colonne == 8
    assert grille.ligne == 5
    assert len(grille.grille) == 8 * 5


def test_afficher():
    grille = Grille(colonne=8, ligne=5)
    grille.afficher()
    assert grille.grille == ["∿" for _ in range(8 * 5)]


def test_tirer():
    grille = Grille(colonne=8, ligne=5)
    grille.tirer(0, 0)
    assert grille.grille[0] == "x"


def test_ajoute_bateau_exemples():
    # grille 2 lignes x 3 colonnes
    g = Grille(colonne=3, ligne=2)
    # initialement toute la grille est vide
    assert g.grille == ["∿"] * 6

    # placer un bateau horizontal de longueur 2 à (ligne=1, colonne=0)
    from bateau import Bateau

    g.ajoute(Bateau(1, 0, longueur=2, vertical=False))
    # representation linéaire: ligne0: indices 0,1,2 ; ligne1: indices 3,4,5
    assert g.grille == ["∿", "∿", "∿", "⛵", "⛵", "∿"]

    # tenter de placer un bateau vertical longueur 2 depuis (1,0) -> déborde (ligne 1 + 1 = 2 hors grille)
    g2 = Grille(colonne=3, ligne=2)
    g2.ajoute(Bateau(1, 0, longueur=2, vertical=True))
    assert g2.grille == ["∿"] * 6

    # tenter de placer un bateau vertical longueur 4 depuis (1,0) -> déborde
    g3 = Grille(colonne=3, ligne=2)
    g3.ajoute(Bateau(1, 0, longueur=4, vertical=True))
    assert g3.grille == ["∿"] * 6


def test_ajoute_bateaux_types_marques():
    from bateau import PorteAvion, Croiseur, Torpilleur, SousMarin

    g = Grille(colonne=6, ligne=1)  # une ligne, six colonnes
    # placer un porte-avion (longueur 4) en (0,0) horizontal -> indices 0..3
    g.ajoute(PorteAvion(0, 0, vertical=False))
    assert g.grille[0:4] == ["🚢"] * 4

    # remettre une grille propre
    g2 = Grille(colonne=6, ligne=1)
    g2.ajoute(Croiseur(0, 0, vertical=False))
    assert g2.grille[0:3] == ["⛴"] * 3

    g3 = Grille(colonne=6, ligne=1)
    g3.ajoute(Torpilleur(0, 0, vertical=False))
    assert g3.grille[0:2] == ["🚣"] * 2

    g4 = Grille(colonne=6, ligne=1)
    g4.ajoute(SousMarin(0, 0, vertical=False))
    assert g4.grille[0:2] == ["🐟"] * 2
