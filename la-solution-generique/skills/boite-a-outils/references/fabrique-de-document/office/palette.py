# -*- coding: utf-8 -*-
"""Palette et identite maison « Lignee des competences » pour les moteurs Office.

Source de verite visuelle = le design.css canonique de la Lignee (cf SKILL.md
fabrique-de-document, section 1). Office ne consomme PAS du CSS : python-docx /
openpyxl / python-pptx posent des couleurs RVB et des noms de police directement.
Ce module est donc le PONT : il transcrit les memes constantes maison (iron + teal,
double registre, palette de statut a 5 etats) dans la forme dont les moteurs Office
ont besoin (hex 6 chiffres sans '#', noms de police systeme).

Regle d'or (Principe souverain de la fabrique) : on ne forke jamais l'esthetique.
Si le design.css canonique change, on met a jour ICI, en un seul endroit, et les
trois moteurs (docx/xlsx/pptx) suivent.
"""

# --- Identite de base (miroir design.css canonique) ---------------------------
# Fer sombre + teal. Hex SANS '#': c'est le format attendu par python-docx
# (RGBColor.from_string) et openpyxl (PatternFill/Font color).
IRON = "13181C"   # --iron  : fond sombre, cartes techniques
INK = "191D21"    # --ink   : texte principal sombre
TEAL = "23A594"   # --teal  : accent maison, statut fait/actif
PAPER = "FFFFFF"  # fond clair (carte pour-les-nuls)
SLATE = "5E7488"  # ardoise : texte secondaire, statut ouvert
MIST = "EAF0EF"   # teal tres delave : remplissage d'en-tete clair / bandes
FAINT = "C9D4D2"  # filet/bordure discrete

# --- Palette de statut (max 5 etats, harmonisee teal, cf SKILL.md section 4) ---
# Cle = etat canonique ; valeur = hex. Memes 5 etats que la fabrique PDF.
STATUS = {
    "fait":      "23A594",  # teal   : fait / actif
    "en_cours":  "CF9A3F",  # ambre  : en cours
    "ouvert":    "5E7488",  # ardoise: ouvert
    "en_attente": "8A6FAE",  # mauve  : en attente / differe
    "bloque":    "BF5A3C",  # terre  : hold / bloque / risque
}

# Libelle lisible par etat (titre avant sigle : on n'affiche jamais la cle nue).
STATUS_LABEL = {
    "fait":      "Fait",
    "en_cours":  "En cours",
    "ouvert":    "Ouvert",
    "en_attente": "En attente",
    "bloque":    "Bloque",
}

# --- Polices -----------------------------------------------------------------
# Le design.css maison utilise Manrope (display) / Spectral (corps) /
# IBM Plex Mono (data). Ces polices ne sont PAS garanties installees cote
# Office (Word/Excel/PowerPoint substituent silencieusement). On declare donc
# une cible maison ET un repli systeme sur, pour que le fichier reste editable
# et lisible meme sans les .ttf maison installes.
FONT_DISPLAY = "Manrope"          # titres ; repli si absent :
FONT_DISPLAY_FALLBACK = "Calibri"
FONT_BODY = "Spectral"            # corps ; repli :
FONT_BODY_FALLBACK = "Cambria"
FONT_MONO = "IBM Plex Mono"       # data ; repli :
FONT_MONO_FALLBACK = "Consolas"


def hex_to_rgb(h):
    """'23A594' -> (35, 165, 148). Tolere un '#' de tete."""
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def status_color(state):
    """Retourne le hex d'un etat de statut, repli ardoise si etat inconnu."""
    return STATUS.get(state, SLATE)


def status_label(state):
    """Libelle lisible d'un etat, repli = l'etat capitalise."""
    return STATUS_LABEL.get(state, str(state).capitalize())
