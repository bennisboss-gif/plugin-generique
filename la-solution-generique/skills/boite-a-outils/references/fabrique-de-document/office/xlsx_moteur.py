# -*- coding: utf-8 -*-
"""Moteur bas niveau .xlsx (openpyxl) SOUS l'autorite de fabrique-de-document.

Produit un classeur Excel NATIF editable, avec de VRAIES formules (=SUM(...),
=B2*C2, ...) stockees comme formules dans le fichier — pas des valeurs figees.
Quand Excel / LibreOffice ouvre le fichier, il RECALCULE les formules.

L'identite maison (en-tete teal, police de repli, palette de statut) vient de
palette.py. La fabrique decide de la FORME (quelles colonnes, quel double
registre, quels statuts) ; ce moteur pose les cellules et les formules.

Note de fail-soft sur les formules : openpyxl ECRIT la formule mais ne la
CALCULE pas (il n'a pas de moteur de calcul). A la relecture avec
data_only=False on relit la formule (preuve qu'elle est native) ; avec
data_only=True on ne lirait la valeur QUE si un tableur l'a deja recalculee.
On prouve donc la nativite des formules en relisant la chaine '=...'.
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

from . import palette as P

_THIN = Side(style="thin", color=P.FAINT)
_BORDER = Border(left=_THIN, right=_THIN, top=_THIN, bottom=_THIN)


class XlsxMaison:
    """Constructeur de classeur Excel au standard maison.

    Usage type (delegue par fabrique-de-document) :
        x = XlsxMaison()
        ws = x.sheet("Budget")
        x.header(ws, ["Poste", "Qte", "PU", "Total"])
        x.row(ws, ["Licences", 3, 120, None])         # 'Total' rempli par formule
        x.formula(ws, "D2", "=B2*C2")
        x.formula(ws, "D5", "=SUM(D2:D4)")
        x.save("budget.xlsx")
    """

    def __init__(self):
        self.wb = openpyxl.Workbook()
        # Workbook() cree une feuille active vide ; on la garde et la renomme
        # a la 1re feuille demandee (evite une feuille fantome).
        self._first_used = False

    def sheet(self, title):
        if not self._first_used:
            ws = self.wb.active
            ws.title = title[:31]  # Excel limite a 31 caracteres
            self._first_used = True
            return ws
        return self.wb.create_sheet(title[:31])

    def header(self, ws, labels, row=1):
        """Pose une ligne d'en-tete teal maison, texte blanc gras."""
        fill = PatternFill("solid", fgColor=P.TEAL)
        font = Font(name=P.FONT_DISPLAY_FALLBACK, bold=True, color="FFFFFF", size=11)
        for j, lab in enumerate(labels, start=1):
            c = ws.cell(row=row, column=j, value=lab)
            c.fill = fill
            c.font = font
            c.alignment = Alignment(horizontal="center", vertical="center")
            c.border = _BORDER
        ws.freeze_panes = ws.cell(row=row + 1, column=1)  # fige l'en-tete
        # largeur de colonne lisible
        for j, lab in enumerate(labels, start=1):
            ws.column_dimensions[get_column_letter(j)].width = max(14, len(str(lab)) + 4)
        return ws

    def row(self, ws, values, row=None):
        """Ajoute une ligne de donnees. None = cellule laissee vide (a remplir par formule)."""
        if row is None:
            row = ws.max_row + 1
        body_font = Font(name=P.FONT_BODY_FALLBACK, color=P.INK, size=11)
        for j, v in enumerate(values, start=1):
            c = ws.cell(row=row, column=j)
            if v is not None:
                c.value = v
            c.font = body_font
            c.border = _BORDER
        return row

    def formula(self, ws, cell_ref, formula):
        """Ecrit une VRAIE formule native dans une cellule (ex '=SUM(D2:D4)')."""
        if not formula.startswith("="):
            formula = "=" + formula
        c = ws[cell_ref]
        c.value = formula
        c.font = Font(name=P.FONT_MONO_FALLBACK, color=P.INK, size=11, bold=True)
        c.border = _BORDER
        return c

    def total_row(self, ws, label_col, label, sum_cols, first_data_row, last_data_row, row=None):
        """Ligne de total : libelle + =SUM() sur chaque colonne demandee (vraies formules)."""
        if row is None:
            row = ws.max_row + 1
        fill = PatternFill("solid", fgColor=P.MIST)
        ws.cell(row=row, column=label_col, value=label).font = Font(
            name=P.FONT_DISPLAY_FALLBACK, bold=True, color=P.INK, size=11)
        ws.cell(row=row, column=label_col).fill = fill
        for col in sum_cols:
            col_letter = get_column_letter(col)
            ref = f"{col_letter}{row}"
            f = f"=SUM({col_letter}{first_data_row}:{col_letter}{last_data_row})"
            c = self.formula(ws, ref, f)
            c.fill = fill
            c.font = Font(name=P.FONT_MONO_FALLBACK, bold=True, color=P.TEAL, size=11)
        return row

    def status_cell(self, ws, cell_ref, etat):
        """Cellule de statut coloree (palette maison a 5 etats)."""
        c = ws[cell_ref]
        c.value = P.status_label(etat)
        c.fill = PatternFill("solid", fgColor=P.status_color(etat))
        c.font = Font(name=P.FONT_MONO_FALLBACK, color="FFFFFF", bold=True, size=10)
        c.alignment = Alignment(horizontal="center")
        c.border = _BORDER
        return c

    def save(self, path):
        self.wb.save(path)
        return path
