# Bataille Navale

Version simplifiée du jeu de bataille navale en Python.

## Installation

```bash
# Créer un environnement virtuel
python -m venv .venv

# Activer l'environnement virtuel
source .venv/bin/activate  # Sur macOS/Linux
# ou
.venv\Scripts\activate  # Sur Windows

# Installer les dépendances
pip install -r requirements.txt
```

## Lancer les tests

```bash
pytest
# ou avec couverture
pytest --cov=. --cov-report=html
```

## Structure du projet

- `grille.py` : Classe Grille pour gérer le terrain de jeu
- `main.py` : Programme principal du jeu
- `story_grille.py` : User story "Plouf dans l'eau" pour tester la grille
- `test/` : Dossier contenant tous les tests pytest

## Développement

Le projet suit la boucle de programmation :
1. Coder une petite fonctionnalité
2. Vérifier dans un programme de test (`story_*.py`)
3. Convertir la vérification en test unitaire

