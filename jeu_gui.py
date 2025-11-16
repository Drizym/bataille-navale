#!/usr/bin/env python3
"""Bataille navale avec interface textuelle améliorée utilisant pytermgui."""

import random
import pytermgui as ptg
from grille import Grille
from bateau import PorteAvion, Croiseur, Torpilleur, SousMarin


def toutes_positions_possibles(grille, bateau_cls):
    """Retourne la liste des tuples (ligne, colonne, vertical) valides pour placer bateau_cls sans chevauchement."""
    positions = []
    for vertical in (False, True):
        for ligne in range(grille.ligne):
            for colonne in range(grille.colonne):
                b = bateau_cls(ligne, colonne, vertical=vertical)
                inside = True
                for (r, c) in b.positions:
                    if r < 0 or c < 0 or r >= grille.ligne or c >= grille.colonne:
                        inside = False
                        break
                if not inside:
                    continue
                overlap = False
                for (r, c) in b.positions:
                    if grille.grille[r * grille.colonne + c] != grille.vide:
                        overlap = True
                        break
                if not overlap:
                    positions.append((ligne, colonne, vertical))
    return positions


def placer_aleatoirement(grille, bateau_cls):
    """Place aléatoirement un bateau de la classe bateau_cls sur la grille sans chevauchement."""
    poss = toutes_positions_possibles(grille, bateau_cls)
    if not poss:
        return None
    ligne, colonne, vertical = random.choice(poss)
    b = bateau_cls(ligne, colonne, vertical=vertical)
    grille.ajoute(b)
    for (r, c) in b.positions:
        grille.grille[r * grille.colonne + c] = grille.vide
    return b


def formater_grille(grille):
    """Formate la grille pour affichage avec indices de lignes et colonnes."""
    lines = []
    # en-tête colonnes avec couleurs et espacement amélioré
    header = "[bold white]    " + "  ".join(f"[cyan]{i}" for i in range(grille.colonne))
    lines.append(header)
    lines.append("[dim]   ╔" + "═" * (grille.colonne * 3 - 1) + "╗")
    
    for i in range(grille.ligne):
        cells = []
        for j in range(grille.colonne):
            cell = grille.grille[i * grille.colonne + j]
            # colorier les cellules pour plus de visibilité
            if cell == '💣':
                cells.append(f"[red bold]{cell}")
            elif cell == 'x':
                cells.append(f"[blue bold]{cell}")
            elif cell in ('🚢', '⛴', '🚣', '🐟'):
                cells.append(f"[green bold]{cell}")
            elif cell == '⛵':
                cells.append(f"[yellow bold]{cell}")
            else:
                cells.append(f"[#87CEEB]{cell}")  # bleu ciel pour l'eau
        row = f"[bold white]{i}[/] [dim]║[/] " + "  ".join(cells) + " [dim]║"
        lines.append(row)
    
    lines.append("[dim]   ╚" + "═" * (grille.colonne * 3 - 1) + "╝")
    return "\n".join(lines)


def jeu_gui():
    """Lance le jeu avec interface pytermgui."""
    g = Grille(colonne=10, ligne=8)
    types = [PorteAvion, Croiseur, Torpilleur, SousMarin]
    bateaux = []

    # placement aléatoire
    for t in types:
        b = placer_aleatoirement(g, t)
        if b:
            bateaux.append(b)

    coups = 0
    historique = []  # historique des coups
    
    messages = {
        'PorteAvion': "🎉 Porte-avion coulé ! (4 cases)",
        'Croiseur': "🎉 Croiseur coulé ! (3 cases)",
        'Torpilleur': "🎉 Torpilleur coulé ! (2 cases)",
        'SousMarin': "🎉 Sous-marin coulé ! (2 cases)",
    }
    
    statut_messages = []

    def ajouter_message(msg):
        statut_messages.append(msg)
        if len(statut_messages) > 5:
            statut_messages.pop(0)

    with ptg.WindowManager() as manager:
        # créer les widgets avec références
        grille_display = ptg.Label(formater_grille(g))
        coups_label = ptg.Label(f"Coups tirés: {coups}")
        bateaux_label = ptg.Label("Bateaux restants: 4")
        statut_label = ptg.Label("")
        historique_label = ptg.Label("[dim]Historique: aucun tir")
        input_field = ptg.InputField("", prompt="➤ ")
        
        # fenêtre principale avec design amélioré
        window = ptg.Window(
            "",
            "[bold #FFD700]" + "═" * 68,
            "[bold #00CED1]              🚢  B A T A I L L E   N A V A L E  🚢",
            "[bold #FFD700]" + "═" * 68,
            "",
            ptg.Container(
                ptg.Label("[italic #FFA500]⚓ Grille de combat: 8 lignes × 10 colonnes"),
                ptg.Label("[dim]🎯 Mission: Couler les 4 bateaux ennemis cachés!"),
            ),
            "",
            grille_display,
            "",
            "[bold #FFD700]" + "─" * 68,
            "",
            ptg.Container(
                ptg.Splitter(
                    coups_label,
                    bateaux_label,
                ),
                historique_label,
            ),
            "",
            "[bold #FFD700]" + "─" * 68,
            "",
            ptg.Container(
                ptg.Label("[bold white]🎯 VOS COORDONNÉES:"),
                ptg.Label("[dim #CCCCCC]Entrez: ligne colonne (ex: 3 5) ⏎ Entrée ou clic Tirer"),
                ptg.Splitter(
                    input_field,
                    ptg.Button("⚡ [bold #00FF00]TIRER!", lambda *_: effectuer_tir()),
                ),
            ),
            "",
            "[bold #FFD700]" + "─" * 68,
            "",
            ptg.Container(
                ptg.Label("[bold #FF6347]📢 MESSAGES:"),
                statut_label
            ),
            "",
            "[bold #FFD700]" + "═" * 68,
            "",
            ptg.Container(
                ptg.Splitter(
                    ptg.Label("[dim italic]💡 [#87CEEB]∿=eau [red]💣=touché [blue]x=manqué [green]🚢⛴🚣🐟=coulés"),
                    ptg.Button("🚪 [bold #FF0000]QUITTER", lambda *_: manager.stop()),
                ),
            ),
            "",
            width=75,
        )
        
        # associer la touche Entrée au tir
        input_field.bind(ptg.keys.ENTER, lambda *_: effectuer_tir())

        def actualiser_affichage():
            """Met à jour l'affichage de la grille et des stats."""
            grille_display.value = formater_grille(g)
            coups_label.value = f"[bold #FFA500]⚔️  Coups tirés: [white]{coups}"
            bateaux_restants = sum(1 for b in bateaux if not b.coule(g))
            bateaux_couler = len(bateaux) - bateaux_restants
            bateaux_label.value = f"[bold #32CD32]🎯 Bateaux coulés: [white]{bateaux_couler}/{len(bateaux)}"
            
            # afficher l'historique des 5 derniers coups
            if historique:
                hist_text = "[dim]Derniers tirs: " + ", ".join(historique[-5:])
            else:
                hist_text = "[dim]Historique: aucun tir"
            historique_label.value = hist_text
            
            # afficher les derniers messages avec couleurs
            if statut_messages:
                statut_text = "\n".join(statut_messages[-4:])
            else:
                statut_text = "[dim #FFFF00]⏳ En attente de votre premier tir..."
            statut_label.value = statut_text
            
            # forcer le redraw
            window._widgets_dirty = True

        def effectuer_tir():
            nonlocal coups
            raw = input_field.value.strip()
            
            if not raw:
                ajouter_message("[red]⚠️  Saisissez des coordonnées (ex: 3 5)")
                actualiser_affichage()
                return
            
            parts = raw.split()
            if len(parts) != 2:
                ajouter_message("[red]⚠️  Format invalide! Utilisez: ligne colonne (ex: 3 5)")
                actualiser_affichage()
                return
            
            try:
                ligne = int(parts[0])
                colonne = int(parts[1])
            except ValueError:
                ajouter_message("[red]⚠️  Utilisez deux nombres entiers (0-7 et 0-9)")
                actualiser_affichage()
                return
            
            if ligne < 0 or colonne < 0 or ligne >= g.ligne or colonne >= g.colonne:
                ajouter_message(f"[red]⚠️  Hors limites! Grille: lignes 0-{g.ligne-1}, colonnes 0-{g.colonne-1}")
                actualiser_affichage()
                return
            
            index = ligne * g.colonne + colonne
            if g.grille[index] in ('x', '💣'):
                ajouter_message("[#FFA500]⚠️  Case déjà visée! Choisissez une autre cible.")
                actualiser_affichage()
                return
            
            coups += 1
            coord_str = f"({ligne},{colonne})"
            
            # vérifier si on touche un bateau
            touched_boat = None
            for b in bateaux:
                if (ligne, colonne) in b.positions:
                    touched_boat = b
                    break
            
            if touched_boat is None:
                g.tirer(ligne, colonne, touche='x')
                ajouter_message(f"[#4169E1]💨 Manqué à {coord_str} - L'eau éclabousse!")
                historique.append(f"[blue]{coord_str}✗")
            else:
                g.tirer(ligne, colonne, touche='💣')
                ajouter_message(f"[red bold]💥 TOUCHÉ à {coord_str}! Bien visé!")
                historique.append(f"[red]{coord_str}✓")
                
                if touched_boat.coule(g):
                    # révéler le bateau
                    for (r, c) in touched_boat.positions:
                        g.grille[r * g.colonne + c] = getattr(touched_boat, 'marque', '⛵')
                    msg = messages.get(type(touched_boat).__name__, "Bateau coulé!")
                    ajouter_message(f"[green bold]{msg}")
                    
                    # vérifier victoire
                    if all(b.coule(g) for b in bateaux):
                        ajouter_message(f"[bold #FFD700]" + "🎊" * 15)
                        ajouter_message(f"[bold #00FF00]🏆 VICTOIRE TOTALE en {coups} coups! 🏆")
                        ajouter_message(f"[bold #FFD700]" + "🎊" * 15)
            
            # Réinitialiser le champ de saisie - ne pas utiliser .value car read-only
            # Le champ se réinitialisera automatiquement après l'événement
            actualiser_affichage()
            
            # retourner True pour indiquer que l'événement a été traité
            return True

        actualiser_affichage()
        manager.add(window)
        manager.run()


if __name__ == '__main__':
    jeu_gui()
