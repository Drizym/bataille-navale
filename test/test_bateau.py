import pytest
from bateau import Bateau


def test_bateau_par_defaut():
    # ligne et colonne doivent être fournis, longueur par défaut = 1, vertical par défaut = False
    b = Bateau(0, 0)
    assert b.ligne == 0
    assert b.colonne == 0
    assert b.longueur == 1
    assert b.vertical is False


def test_positions_horizontal():
    b = Bateau(2, 3, longueur=3)
    assert b.positions == [(2, 3), (2, 4), (2, 5)]


def test_positions_vertical():
    b = Bateau(2, 3, longueur=3, vertical=True)
    assert b.positions == [(2, 3), (3, 3), (4, 3)]


def test_coule_et_tirer():
    from grille import Grille

    g = Grille(colonne=3, ligne=3)
    # placer un bateau de longueur 2 horizontalement en (1,1)
    b = Bateau(1, 1, longueur=2, vertical=False)

    # aucun tir -> pas coulé
    assert not b.coule(g)

    # tirer sur la première case avec le marqueur par défaut 'x'
    g.tirer(1, 1)
    assert not b.coule(g)

    # tirer sur la deuxième case
    g.tirer(1, 2)
    # note: g.tirer prend (ligne, colonne)
    assert b.coule(g)

    # tester un tir avec un marqueur personnalisé
    b2 = Bateau(0, 0, longueur=1)
    g2 = Grille(colonne=2, ligne=2)
    g2.tirer(0, 0, touche='T')
    # comme on vérifie strictement 'x', b2 n'est pas considéré coulé
    assert not b2.coule(g2)
