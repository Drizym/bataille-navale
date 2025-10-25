"""
Tests pour la classe Grille.
"""

from grille import Grille
import pytest
import sys
from pathlib import Path

# Ajouter le dossier parent au path pour pouvoir importer grille
sys.path.insert(0, str(Path(__file__).parent.parent))


def test_init():
    """
    Test de création d'un objet Grille.
    Vérifie qu'on peut créer une grille sans erreur.
    """
    grille = Grille(5, 8)
    assert grille is not None
