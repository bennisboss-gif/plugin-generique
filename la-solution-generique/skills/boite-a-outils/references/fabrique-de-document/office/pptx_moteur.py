# -*- coding: utf-8 -*-
"""Moteur bas niveau .pptx (python-pptx) SOUS l'autorite de fabrique-de-document.

Produit une presentation PowerPoint NATIVE editable (chaque forme reste un objet
PowerPoint deplaçable/modifiable, pas une image aplatie). L'identite maison
(fond iron, accents teal, titres, palette de statut) vient de palette.py.

La fabrique decide de la FORME (combien de slides, quels titres, double registre
quand un point se lit a deux niveaux) ; ce moteur pose les slides et les formes.
Compose avec le gabarit « Carrousel social » de la fabrique : ici c'est la
MECANIQUE pptx native, la doctrine carrousel reste dans le SKILL.md.
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

from . import palette as P

# 16:9 par defaut (taille standard widescreen).
_SLIDE_W = Inches(13.333)
_SLIDE_H = Inches(7.5)


def _rgb(hex_color):
    return RGBColor(*P.hex_to_rgb(hex_color))


class PptxMaison:
    """Constructeur de presentation PowerPoint au standard maison.

    Usage type (delegue par fabrique-de-document) :
        d = PptxMaison()
        d.title_slide("Greffe Office", "fabrique-de-document")
        s = d.content_slide("Les trois moteurs")
        d.bullets(s, ["docx -> python-docx", "xlsx -> openpyxl", "pptx -> python-pptx"])
        d.status_slide("Greffe livree", "fait")
        d.save("deck.pptx")
    """

    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width = _SLIDE_W
        self.prs.slide_height = _SLIDE_H
        self._blank = self.prs.slide_layouts[6]  # layout vide = on maitrise tout

    def _add_slide(self, bg_hex=None):
        slide = self.prs.slides.add_slide(self._blank)
        if bg_hex:
            fill = slide.background.fill
            fill.solid()
            fill.fore_color.rgb = _rgb(bg_hex)
        return slide

    def _textbox(self, slide, left, top, width, height, text, *,
                 size=18, color=P.INK, bold=False, font=None, align=PP_ALIGN.LEFT,
                 italic=False):
        tb = slide.shapes.add_textbox(left, top, width, height)
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = align
        run = p.add_run()
        run.text = text
        f = run.font
        f.size = Pt(size)
        f.bold = bold
        f.italic = italic
        f.color.rgb = _rgb(color)
        f.name = font or P.FONT_BODY_FALLBACK
        return tb

    def _accent_bar(self, slide, top=Inches(1.55), color=P.TEAL):
        """Filet teal maison sous un titre."""
        bar = slide.shapes.add_shape(
            1,  # MSO_SHAPE.RECTANGLE
            Inches(0.9), top, Inches(2.4), Pt(4))
        bar.fill.solid()
        bar.fill.fore_color.rgb = _rgb(color)
        bar.line.fill.background()
        return bar

    def title_slide(self, titre, sous_titre=""):
        """Slide d'accroche : fond iron sombre, titre teal."""
        slide = self._add_slide(bg_hex=P.IRON)
        self._textbox(slide, Inches(0.9), Inches(2.6), Inches(11.5), Inches(1.6),
                      titre, size=44, color="FFFFFF", bold=True,
                      font=P.FONT_DISPLAY_FALLBACK)
        if sous_titre:
            self._textbox(slide, Inches(0.9), Inches(4.2), Inches(11.5), Inches(0.8),
                          sous_titre, size=20, color=P.TEAL, bold=True,
                          font=P.FONT_DISPLAY_FALLBACK)
        self._accent_bar(slide, top=Inches(4.0))
        return slide

    def content_slide(self, titre):
        """Slide de contenu : fond clair, titre teal + filet."""
        slide = self._add_slide(bg_hex=P.PAPER)
        self._textbox(slide, Inches(0.9), Inches(0.6), Inches(11.5), Inches(1.0),
                      titre, size=30, color=P.INK, bold=True,
                      font=P.FONT_DISPLAY_FALLBACK)
        self._accent_bar(slide)
        return slide

    def bullets(self, slide, items, top=Inches(2.0)):
        """Liste a puces sur une slide de contenu."""
        tb = slide.shapes.add_textbox(Inches(0.95), top, Inches(11.4), Inches(4.8))
        tf = tb.text_frame
        tf.word_wrap = True
        for i, item in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(10)
            run = p.add_run()
            run.text = "•  " + item
            run.font.size = Pt(20)
            run.font.color.rgb = _rgb(P.INK)
            run.font.name = P.FONT_BODY_FALLBACK
        return tb

    def double_registre(self, titre, tech, nuls):
        """Slide double registre maison : deux cartes cote a cote (technique | pour-les-nuls).

        Transpose la doctrine de la fabrique (SKILL.md section 3) en deux formes
        PowerPoint : carte sombre a gauche (technique), carte claire a droite.
        """
        slide = self.content_slide(titre)
        # carte technique (sombre)
        left = slide.shapes.add_shape(1, Inches(0.9), Inches(2.0), Inches(5.7), Inches(4.6))
        left.fill.solid()
        left.fill.fore_color.rgb = _rgb(P.IRON)
        left.line.fill.background()
        ltf = left.text_frame
        ltf.word_wrap = True
        ltf.vertical_anchor = MSO_ANCHOR.TOP
        lp = ltf.paragraphs[0]
        r1 = lp.add_run(); r1.text = "Lecture technique\n"
        r1.font.size = Pt(12); r1.font.bold = True; r1.font.color.rgb = _rgb(P.TEAL)
        r1.font.name = P.FONT_MONO_FALLBACK
        r2 = lp.add_run(); r2.text = tech
        r2.font.size = Pt(16); r2.font.color.rgb = _rgb("EAF0EF")
        r2.font.name = P.FONT_MONO_FALLBACK
        # carte pour-les-nuls (claire)
        right = slide.shapes.add_shape(1, Inches(6.8), Inches(2.0), Inches(5.7), Inches(4.6))
        right.fill.solid()
        right.fill.fore_color.rgb = _rgb(P.MIST)
        right.line.color.rgb = _rgb(P.FAINT)
        rtf = right.text_frame
        rtf.word_wrap = True
        rtf.vertical_anchor = MSO_ANCHOR.TOP
        rp = rtf.paragraphs[0]
        s1 = rp.add_run(); s1.text = "Pour les nuls\n"
        s1.font.size = Pt(12); s1.font.bold = True; s1.font.color.rgb = _rgb(P.SLATE)
        s1.font.name = P.FONT_DISPLAY_FALLBACK
        s2 = rp.add_run(); s2.text = nuls
        s2.font.size = Pt(16); s2.font.italic = True; s2.font.color.rgb = _rgb(P.INK)
        s2.font.name = P.FONT_BODY_FALLBACK
        return slide

    def status_slide(self, libelle, etat):
        """Slide de cloture avec pastille de statut maison."""
        slide = self._add_slide(bg_hex=P.IRON)
        col = P.status_color(etat)
        dot = slide.shapes.add_shape(9, Inches(0.9), Inches(3.0), Inches(0.5), Inches(0.5))  # OVAL
        dot.fill.solid(); dot.fill.fore_color.rgb = _rgb(col); dot.line.fill.background()
        self._textbox(slide, Inches(1.6), Inches(2.95), Inches(10.5), Inches(1.2),
                      libelle, size=32, color="FFFFFF", bold=True,
                      font=P.FONT_DISPLAY_FALLBACK)
        self._textbox(slide, Inches(1.6), Inches(4.1), Inches(10.5), Inches(0.8),
                      "[" + P.status_label(etat) + "]", size=18, color=col, bold=True,
                      font=P.FONT_MONO_FALLBACK)
        return slide

    def save(self, path):
        self.prs.save(path)
        return path
