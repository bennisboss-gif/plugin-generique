# -*- coding: utf-8 -*-
"""Moteurs Office bas niveau de la fabrique-de-document (greffe-office, lot B1).

Trois moteurs sous l'autorite de fabrique-de-document (chef d'orchestre) :
  - docx_moteur.DocxMaison  -> .docx natif editable (python-docx)
  - xlsx_moteur.XlsxMaison  -> .xlsx natif avec vraies formules (openpyxl)
  - pptx_moteur.PptxMaison  -> .pptx natif editable (python-pptx)

palette.py = pont d'identite maison (« Lignee des competences ») vers Office.

ARCHI : le PDF reste rendu par weasyprint (conserve). Office = ces nouveaux
moteurs. La fabrique delegue la « mise en fichier » selon le format ; elle garde
forme, double registre, palette de statut et QA.
"""
from . import palette
from .docx_moteur import DocxMaison
from .xlsx_moteur import XlsxMaison
from .pptx_moteur import PptxMaison

__all__ = ["palette", "DocxMaison", "XlsxMaison", "PptxMaison"]
