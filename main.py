import random
import os
from grille import Grille
from bateau import PorteAvion, Croiseur, Torpilleur, SousMarin


# Codes ANSI pour couleurs
RESET = "\033[0m"
BOLD = "\033[1m"
BLUE = "\033[94m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"


def clear_screen():
    """Efface l'écran du terminal."""
    os.system('clear' if os.name != 'nt' else 'cls')


def afficher_titre():
    """Affiche le titre du jeu."""
    print(f"\n{BOLD}{CYAN}{'='*60}{RESET}")
    print(f"{BOLD}{CYAN}{'🚢 '*10}{RESET}")
    print(
        f"{BOLD}{BLUE}         BATAILLE NAVALE - Grille 8x10 (UI en lançant jeu_gui.py{RESET}")
    print(f"{BOLD}{CYAN}{'🚢 '*10}{RESET}")
    print(f"{BOLD}{CYAN}{'='*60}{RESET}\n")


def formater_grille(grille):
    """Formate la grille pour affichage avec indices."""
    lines = []
    # en-tête colonnes
    header = f"{BOLD}     " + \
        " ".join(f"{i}" for i in range(grille.colonne)) + RESET
    lines.append(header)
    lines.append(f"{BOLD}    " + "─" * (grille.colonne * 2 + 1) + RESET)

    for i in range(grille.ligne):
        cells = []
        for j in range(grille.colonne):
            cell = grille.grille[i * grille.colonne + j]
            # colorier les cellules
            if cell == '💣':
                cells.append(f"{RED}{cell}{RESET}")
            elif cell == 'x':
                cells.append(f"{BLUE}{cell}{RESET}")
            elif cell in ('🚢', '⛴', '🚣', '🐟', '⛵'):
                cells.append(f"{GREEN}{cell}{RESET}")
            else:
                cells.append(cell)
        row = f"{BOLD}{i}{RESET} │ " + " ".join(cells)
        lines.append(row)
    return "\n".join(lines)


def toutes_positions_possibles(grille, bateau_cls):
    """Retourne la liste des tuples (ligne, colonne, vertical) valides pour placer bateau_cls sans chevauchement."""
    positions = []
    for vertical in (False, True):
        for ligne in range(grille.ligne):
            for colonne in range(grille.colonne):
                b = bateau_cls(ligne, colonne, vertical=vertical)
                # vérifier que positions sont dans la grille
                inside = True
                for (r, c) in b.positions:
                    if r < 0 or c < 0 or r >= grille.ligne or c >= grille.colonne:
                        inside = False
                        break
                if not inside:
                    continue
                # vérifier chevauchement
                overlap = False
                for (r, c) in b.positions:
                    if grille.grille[r * grille.colonne + c] != grille.vide:
                        overlap = True
                        break
                if not overlap:
                    positions.append((ligne, colonne, vertical))
    return positions


def placer_aleatoirement(grille, bateau_cls):
    """Place aléatoirement un bateau de la classe bateau_cls sur la grille sans chevauchement.
    Retourne l'instance du bateau placé ou None si impossible."""
    poss = toutes_positions_possibles(grille, bateau_cls)
    if not poss:
        return None
    ligne, colonne, vertical = random.choice(poss)
    b = bateau_cls(ligne, colonne, vertical=vertical)
    # place temporairement la marque, puis la cachons (pour ne pas révéler au joueur)
    grille.ajoute(b)
    # cacher le bateau visuellement
    for (r, c) in b.positions:
        grille.grille[r * grille.colonne + c] = grille.vide
    return b


def afficher_grille(grille):
    """Affiche la grille formatée."""
    print(formater_grille(grille))


def afficher_stats(coups, bateaux_restants):
    """Affiche les statistiques de jeu."""
    print(f"\n{BOLD}📊 Statistiques:{RESET}")
    print(f"   Coups tirés: {YELLOW}{coups}{RESET}")
    print(f"   Bateaux restants: {YELLOW}{bateaux_restants}{RESET}")
    print()


def jeu_interactif():
    g = Grille(colonne=10, ligne=8)
    types = [PorteAvion, Croiseur, Torpilleur, SousMarin]
    bateaux = []

    # placer un bateau de chaque type aléatoirement
    for t in types:
        b = placer_aleatoirement(g, t)
        if b is None:
            print(f"Impossible de placer le bateau {t.__name__}")
        else:
            bateaux.append(b)

    coups = 0

    # messages spécifiques par type
    messages = {
        'PorteAvion': f"{GREEN}🎉 Porte-avion coulé !{RESET}",
        'Croiseur': f"{GREEN}🎉 Croiseur coulé !{RESET}",
        'Torpilleur': f"{GREEN}🎉 Torpilleur coulé !{RESET}",
        'SousMarin': f"{GREEN}🎉 Sous-marin coulé !{RESET}",
    }

    clear_screen()
    afficher_titre()
    print(f"{CYAN}4 bateaux ont été placés aléatoirement sur la grille.{RESET}")
    print(f"{CYAN}Votre mission: les couler tous !{RESET}\n")
    input("Appuyez sur Entrée pour commencer...")

    while True:
        clear_screen()
        afficher_titre()
        afficher_grille(g)

        # vérifier condition de victoire
        bateaux_restants = sum(1 for b in bateaux if not b.coule(g))
        afficher_stats(coups, bateaux_restants)

        if all(b.coule(g) for b in bateaux):
            print(f"\n{BOLD}{GREEN}{'='*60}{RESET}")
            print(f"{BOLD}{GREEN}🎊 VICTOIRE ! 🎊{RESET}")
            print(
                f"{BOLD}{GREEN}Tous les bateaux ont été coulés en {coups} coups !{RESET}")
            print(f"{BOLD}{GREEN}{'='*60}{RESET}\n")
            break

        # saisie de l'utilisateur
        try:
            raw = input(
                f"{BOLD}Entrez ligne et colonne (ex: 3 5) >{RESET} ").strip()
            if not raw:
                continue
            parts = raw.split()
            if len(parts) != 2:
                print(
                    f"{RED}⚠️  Veuillez entrer deux entiers : ligne colonne{RESET}")
                input("Appuyez sur Entrée pour continuer...")
                continue
            ligne = int(parts[0])
            colonne = int(parts[1])
        except ValueError:
            print(f"{RED}⚠️  Entrée invalide. Utilisez deux entiers.{RESET}")
            input("Appuyez sur Entrée pour continuer...")
            continue

        # validation
        if ligne < 0 or colonne < 0 or ligne >= g.ligne or colonne >= g.colonne:
            print(
                f"{RED}⚠️  Coordonnées hors de la grille (0-{g.ligne-1}, 0-{g.colonne-1}).{RESET}")
            input("Appuyez sur Entrée pour continuer...")
            continue

        index = ligne * g.colonne + colonne
        if g.grille[index] in ('x', '💣'):
            print(f"{YELLOW}⚠️  Case déjà visée.{RESET}")
            input("Appuyez sur Entrée pour continuer...")
            continue

        coups += 1

        # déterminer si on touche un bateau (parmi les positions des bateaux)
        touched_boat = None
        for b in bateaux:
            if (ligne, colonne) in b.positions:
                touched_boat = b
                break

        if touched_boat is None:
            # miss
            g.tirer(ligne, colonne, touche='x')
            print(f"\n{BLUE}💨 Manqué.{RESET}")
        else:
            # hit
            g.tirer(ligne, colonne, touche='💣')
            print(f"\n{RED}💣 Touché !{RESET}")
            if touched_boat.coule(g):
                # révéler le bateau sur la grille
                for (r, c) in touched_boat.positions:
                    g.grille[r * g.colonne +
                             c] = getattr(touched_boat, 'marque', '⛵')
                # message spécifique
                print(messages.get(type(touched_boat).__name__,
                      f"{GREEN}Bateau coulé !{RESET}"))

        input("\nAppuyez sur Entrée pour continuer...")


if __name__ == '__main__':
    jeu_interactif()
