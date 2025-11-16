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
