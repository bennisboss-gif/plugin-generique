# -*- coding: utf-8 -*-
"""Moteur bas niveau .docx (python-docx) SOUS l'autorite de fabrique-de-document.

ARCHI (greffe-office) : fabrique-de-document reste chef d'orchestre (forme,
double registre technique|pour-les-nuls, palette de statut maison, QA). Ce
moteur ne decide RIEN de la forme : il execute la « mise en fichier » Word,
en appliquant l'identite maison transcrite dans palette.py.

API volontairement mince et orientee document maison, pas un wrapper exhaustif
de python-docx : on expose les briques dont la fabrique a besoin (titre, corps,
double registre, pastille de statut, tableau) et on laisse le Document python-docx
accessible pour les cas non couverts (fail-soft : on n'enferme pas l'appelant).

Produit un .docx NATIF editable (Word / LibreOffice), pas un export fige.
"""
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

from . import palette as P


def _set_cell_bg(cell, hex_color):
    """Pose un fond de cellule (shading) — non expose par l'API python-docx."""
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color.lstrip("#"))
    tc_pr.append(shd)


def _run(paragraph, text, *, font=None, size=None, color=None, bold=False, italic=False):
    r = paragraph.add_run(text)
    if font:
        r.font.name = font
        # forcer aussi la police pour les scripts est-asiatiques / fallback Word
        rpr = r._element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        rfonts.set(qn("w:ascii"), font)
        rfonts.set(qn("w:hAnsi"), font)
    if size:
        r.font.size = Pt(size)
    if color:
        r.font.color.rgb = RGBColor.from_string(color.lstrip("#"))
    r.font.bold = bold
    r.font.italic = italic
    return r


class DocxMaison:
    """Constructeur de document Word au standard maison.

    Usage type (delegue par fabrique-de-document) :
        d = DocxMaison(titre="Etat de chantier", sous_titre="greffe-office")
        d.heading("Contexte")
        d.body("Texte de corps...")
        d.double_registre("Le moteur docx", tech="python-docx pose l'OOXML",
                          nuls="On ecrit un vrai fichier Word, pas une image")
        d.status_line("Moteur .docx", "fait")
        d.table([["Format","Moteur"],["docx","python-docx"]], header=True)
        d.save("sortie.docx")
    """

    def __init__(self, titre="", sous_titre=""):
        self.doc = Document()
        self._base_style()
        if titre:
            self._title_block(titre, sous_titre)

    def _base_style(self):
        # Police de corps par defaut = repli sur (Spectral peut etre absente).
        normal = self.doc.styles["Normal"]
        normal.font.name = P.FONT_BODY_FALLBACK
        normal.font.size = Pt(11)
        normal.font.color.rgb = RGBColor.from_string(P.INK)

    def _title_block(self, titre, sous_titre):
        p = self.doc.add_paragraph()
        _run(p, titre, font=P.FONT_DISPLAY_FALLBACK, size=24, color=P.INK, bold=True)
        if sous_titre:
            ps = self.doc.add_paragraph()
            _run(ps, sous_titre, font=P.FONT_DISPLAY_FALLBACK, size=12, color=P.TEAL, bold=True)
        # filet teal sous le titre
        self._rule()

    def _rule(self):
        p = self.doc.add_paragraph()
        p_pr = p._p.get_or_add_pPr()
        p_bdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single")
        bottom.set(qn("w:sz"), "12")
        bottom.set(qn("w:space"), "1")
        bottom.set(qn("w:color"), P.TEAL)
        p_bdr.append(bottom)
        p_pr.append(p_bdr)

    def heading(self, text):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        # garde orphelin : titre colle au bloc suivant (cf SKILL.md section 7)
        p.paragraph_format.keep_with_next = True
        _run(p, text, font=P.FONT_DISPLAY_FALLBACK, size=15, color=P.TEAL, bold=True)
        return p

    def body(self, text):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        _run(p, text, font=P.FONT_BODY_FALLBACK, size=11, color=P.INK)
        return p

    def mono(self, text):
        """Bloc data/code en police mono maison (repli Consolas)."""
        p = self.doc.add_paragraph()
        _run(p, text, font=P.FONT_MONO_FALLBACK, size=10, color=P.INK)
        return p

    def status_line(self, libelle, etat):
        """Ligne avec pastille de statut coloree (max 5 etats, palette maison)."""
        p = self.doc.add_paragraph()
        _run(p, "● ", size=11, color=P.status_color(etat))  # point colore
        _run(p, libelle + "  ", font=P.FONT_BODY_FALLBACK, size=11, color=P.INK, bold=True)
        _run(p, "[" + P.status_label(etat) + "]", font=P.FONT_MONO_FALLBACK, size=9,
             color=P.status_color(etat))
        return p

    def double_registre(self, titre, tech, nuls):
        """Double registre maison en COLONNES horizontales (technique | pour-les-nuls).

        Realise par un tableau 1 ligne x 2 colonnes : gauche sombre (technique),
        droite claire (pour-les-nuls). Reprend la doctrine de la fabrique
        (SKILL.md section 3) dans le langage Word (un tableau, pas du flex CSS).
        """
        en_tete = self.doc.add_paragraph()
        en_tete.paragraph_format.space_before = Pt(8)
        en_tete.paragraph_format.keep_with_next = True
        _run(en_tete, titre, font=P.FONT_DISPLAY_FALLBACK, size=12, color=P.INK, bold=True)

        t = self.doc.add_table(rows=1, cols=2)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = True
        left, right = t.rows[0].cells

        _set_cell_bg(left, P.IRON)
        lp = left.paragraphs[0]
        _run(lp, "Lecture technique\n", font=P.FONT_MONO_FALLBACK, size=8, color=P.TEAL, bold=True)
        _run(lp, tech, font=P.FONT_MONO_FALLBACK, size=10, color="EAF0EF")

        _set_cell_bg(right, P.MIST)
        rp = right.paragraphs[0]
        _run(rp, "Pour les nuls\n", font=P.FONT_DISPLAY_FALLBACK, size=8, color=P.SLATE, bold=True)
        _run(rp, nuls, font=P.FONT_BODY_FALLBACK, size=10, italic=True, color=P.INK)
        return t

    def table(self, rows, header=False):
        """Tableau simple. rows = liste de listes de chaines. header colore la 1re ligne."""
        if not rows:
            return None
        n_cols = max(len(r) for r in rows)
        t = self.doc.add_table(rows=len(rows), cols=n_cols)
        t.style = "Table Grid"
        for i, row in enumerate(rows):
            for j in range(n_cols):
                cell = t.cell(i, j)
                txt = str(row[j]) if j < len(row) else ""
                is_head = header and i == 0
                _run(cell.paragraphs[0], txt,
                     font=(P.FONT_DISPLAY_FALLBACK if is_head else P.FONT_BODY_FALLBACK),
                     size=10, color=("FFFFFF" if is_head else P.INK), bold=is_head)
                if is_head:
                    _set_cell_bg(cell, P.TEAL)
        return t

    def save(self, path):
        self.doc.save(path)
        return path
