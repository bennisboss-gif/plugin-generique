#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""retouche_pdf.py : retouche MESURÉE d'un PDF texte (contrat, devis, proforma), sans re-générer le document.

Chaque remplacement est rédigé (redaction) sur la ligne exacte puis réinséré avec la même police, la même taille
et la même justification ; le reste du PDF n'est pas touché, et on le PROUVE au pixel près.

Usage : python retouche_pdf.py spec.json
Spec JSON :
{
  "source": "in.pdf", "sortie": "out.pdf",
  "remplacements": [
    {"page": 2, "trouve": "les jeudi, vendredi et samedi", "par": "du lundi au samedi"},               # une ligne
    {"page": 6, "trouve": "1 440 €", "par": "2 880 €", "centre": true},                                # cellule centrée
    {"page": 6, "trouve": "selon le planning", "lignes": 6, "remplace": [["les jeudi, vendredi et samedi", "du lundi au samedi"], ["1er septembre", "11 septembre"]]}  # paragraphe reflué
  ]
}
Codes retour : 0 conforme (preuve pixel à zéro hors zones), 1 violation (texte introuvable, ligne qui déborde, pixels hors zone), 2 garde en défaut (dépendance ou fichier absent).
"""
import json, os, sys, glob

def _die(code, msg):
    print(("ERREUR " if code == 1 else "GARDE ") + msg); sys.exit(code)

try:
    import pymupdf as fitz
except ImportError:
    try:
        import fitz
    except ImportError:
        _die(2, "pymupdf absent : pip install pymupdf")

FONT_DIRS = [r"C:\Windows\Fonts", "/usr/share/fonts/truetype/crosextra", "/usr/share/fonts", os.path.expanduser("~/.fonts")]
FAMILLES = {  # (regular, bold, italic, bolditalic) : Calibri d'abord, Carlito (métriques Calibri) sinon
    "calibri": ("calibri.ttf", "calibrib.ttf", "calibrii.ttf", "calibriz.ttf"),
    "carlito": ("Carlito-Regular.ttf", "Carlito-Bold.ttf", "Carlito-Italic.ttf", "Carlito-BoldItalic.ttf"),
}

_CACHE_POLICES = {}

def trouver_police(nom_span):
    """Choisit le fichier de police selon le nom du span (Bold/Italic) parmi les familles disponibles."""
    gras, ital = "bold" in nom_span.lower(), "italic" in nom_span.lower() or "oblique" in nom_span.lower()
    idx = 3 if (gras and ital) else 2 if ital else 1 if gras else 0
    if idx in _CACHE_POLICES:
        return _CACHE_POLICES[idx]
    for fam, fichiers in FAMILLES.items():
        for d in FONT_DIRS:
            hits = glob.glob(os.path.join(d, "**", fichiers[idx]), recursive=True)
            if hits:
                _CACHE_POLICES[idx] = (fitz.Font(fontfile=hits[0]), fam)
                return _CACHE_POLICES[idx]
    _die(2, "aucune police Calibri/Carlito trouvée dans " + ", ".join(FONT_DIRS))

def _norm(t):
    return t.replace("\u00a0", " ").replace("\u202f", " ").replace("\u2009", " ")

def lignes_page(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            spans = [dict(s, text=_norm(s["text"])) for s in l["spans"] if s["text"]]
            if not spans:
                continue
            der = spans[-1]; f_der, _ = trouver_police(der["font"])  # bord droit VISIBLE : sans l'espace final
            n_esp = len(der["text"]) - len(der["text"].rstrip())
            x1_vis = der["bbox"][2] - n_esp * f_der.text_length(" ", fontsize=der["size"])
            out.append({"spans": spans, "bbox": fitz.Rect(l["bbox"]), "texte": "".join(s["text"] for s in spans),
                        "y": spans[0]["origin"][1], "x0": spans[0]["origin"][0], "x1": x1_vis})
    out.sort(key=lambda L: (round(L["y"], 1), L["x0"]))
    return out

def colonne(lignes):
    """Bord droit de la colonne = médiane des bords droits des lignes pleines (≥ 90 % de la plus large)."""
    larg = [L["x1"] - L["x0"] for L in lignes]
    if not larg:
        return None
    seuil = 0.9 * max(larg)
    droits = sorted(L["x1"] for L, w in zip(lignes, larg) if w >= seuil)
    return droits[len(droits) // 2] if droits else None

def texte_largeur(font, t, size):
    return font.text_length(t, fontsize=size)

def ecrire_justifie(tw, font, size, y, texte, x0, x1):
    mots = texte.split(" "); ww = [texte_largeur(font, m, size) for m in mots]
    sp = texte_largeur(font, " ", size)
    if len(mots) == 1:
        tw.append((x0, y), texte, font=font, fontsize=size); return
    gap = sp + ((x1 - x0) - sum(ww) - sp * (len(mots) - 1)) / (len(mots) - 1)
    x = x0
    for m, wl in zip(mots, ww):
        tw.append((x, y), m, font=font, fontsize=size); x += wl + gap

def glouton(font, size, texte, largeur):
    mots = texte.split(" "); lignes, cur = [], []
    for m in mots:
        if cur and texte_largeur(font, " ".join(cur + [m]), size) > largeur:
            lignes.append(" ".join(cur)); cur = [m]
        else:
            cur.append(m)
    lignes.append(" ".join(cur)); return lignes

def main(spec_path):
    try:
        spec = json.load(open(spec_path, encoding="utf-8"))
        doc = fitz.open(spec["source"])
    except Exception as e:
        _die(2, f"spec ou source illisible : {e}")
    original = fitz.open(spec["source"])
    zones = {}; attendus = []; police_utilisee = None
    for r in spec["remplacements"]:
        pno = r["page"] - 1; page = doc[pno]; lignes = lignes_page(page)
        X1 = colonne(lignes)
        cibles = [L for L in lignes if r["trouve"] in L["texte"]]
        if len(cibles) != 1:
            _die(1, f"page {r['page']} : {len(cibles)} ligne(s) contiennent {r['trouve']!r} (il en faut exactement 1)")
        L = cibles[0]; i0 = lignes.index(L)
        span_ref = next(s for s in L["spans"] if r["trouve"] in s["text"]) if any(r["trouve"] in s["text"] for s in L["spans"]) else L["spans"][0]
        size = span_ref["size"]; font, fam = trouver_police(span_ref["font"]); police_utilisee = fam
        tw = fitz.TextWriter(page.rect); rects = []; masque = []
        if "lignes" in r:  # paragraphe reflué : N lignes à partir de la ligne trouvée
            bloc = lignes[i0:i0 + r["lignes"]]
            if any(len(b["spans"]) > 1 for b in bloc):
                _die(1, f"page {r['page']} : le paragraphe mélange plusieurs polices, refluer ligne par ligne")
            texte = " ".join(b["texte"].strip() for b in bloc)
            for a, b in r.get("remplace", []):
                if a not in texte:
                    _die(1, f"page {r['page']} : {a!r} introuvable dans le paragraphe")
                texte = texte.replace(a, b); attendus.append((pno, b))
            pas = (bloc[-1]["y"] - bloc[0]["y"]) / (len(bloc) - 1) if len(bloc) > 1 else size * 1.25
            x0 = bloc[0]["x0"]; nouvelles = glouton(font, size, texte, X1 - x0)
            if len(nouvelles) > len(bloc):
                _die(1, f"page {r['page']} : le paragraphe passerait de {len(bloc)} à {len(nouvelles)} lignes, raccourcir le texte")
            for b in bloc:
                rects.append(b["bbox"])
            masque.append(fitz.Rect(x0, bloc[0]["bbox"].y0, X1 + 1, bloc[0]["bbox"].y0 + pas * len(nouvelles) + 2))
            y = bloc[0]["y"]
            for k, ln in enumerate(nouvelles):
                if k == len(nouvelles) - 1:
                    tw.append((x0, y), ln, font=font, fontsize=size)
                else:
                    ecrire_justifie(tw, font, size, y, ln, x0, X1)
                y += pas
        else:
            if len(L["spans"]) > 1 and not r.get("centre"):
                # ligne à plusieurs spans (gras + normal) : on ne retouche que le span porteur, on réécrit la ligne span par span
                x = L["x0"]; nouveau_total = ""
                for s in L["spans"]:
                    f_s, _ = trouver_police(s["font"]); t = s["text"]
                    if s is span_ref:
                        t = t.replace(r["trouve"], r["par"])
                    tw.append((x, s["origin"][1]), t, font=f_s, fontsize=s["size"]); x += texte_largeur(f_s, t, s["size"]); nouveau_total += t
                if x > X1 + 0.5:
                    _die(1, f"page {r['page']} : la ligne déborde de {x - X1:.1f} pt, raccourcir {r['par']!r}")
                rects.append(L["bbox"]); masque.append(fitz.Rect(L["x0"], L["bbox"].y0, max(x, L["x1"]), L["bbox"].y1))
            else:
                s = span_ref; nouveau = s["text"].replace(r["trouve"], r["par"]); nb = fitz.Rect(s["bbox"])
                if r.get("centre"):
                    cx = (nb.x0 + nb.x1) / 2; w = texte_largeur(font, nouveau.strip(), size)
                    tw.append((cx - w / 2, s["origin"][1]), nouveau.strip(), font=font, fontsize=size)
                    rects.append(nb); masque.append(fitz.Rect(min(nb.x0, cx - w / 2 - 1), nb.y0, max(nb.x1, cx + w / 2 + 1), nb.y1))
                else:
                    suivante = lignes[i0 + 1] if i0 + 1 < len(lignes) else None
                    justifiee = abs(L["x1"] - X1) < 1.5 and suivante is not None and (suivante["y"] - L["y"]) < size * 1.6
                    w = texte_largeur(font, nouveau.rstrip(), size)
                    if L["x0"] + w > X1 + 0.5:
                        _die(1, f"page {r['page']} : la ligne déborde de {L['x0'] + w - X1:.1f} pt, raccourcir {r['par']!r}")
                    if justifiee:
                        ecrire_justifie(tw, font, size, s["origin"][1], nouveau.strip(), L["x0"], X1); x_fin = X1
                    else:
                        tw.append((L["x0"], s["origin"][1]), nouveau.rstrip(), font=font, fontsize=size); x_fin = L["x0"] + w
                    rects.append(L["bbox"]); masque.append(fitz.Rect(L["x0"], L["bbox"].y0, max(x_fin + 1, L["x1"]), L["bbox"].y1))
            attendus.append((pno, r["par"]))
        for rc in rects:
            rr = fitz.Rect(rc); rr.y0 += 0.8; rr.y1 -= 0.8
            page.add_redact_annot(rr, fill=False)
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        tw.write_text(page)
        zones.setdefault(pno, []).extend(rects + masque)
    doc.subset_fonts()
    doc.save(spec["sortie"], garbage=3, deflate=True)

    # ---- preuve : texte attendu présent, texte cible absent, zéro pixel changé hors zones
    out = fitz.open(spec["sortie"]); rapport = {"police": police_utilisee, "pages": {}}
    for pno, t in attendus:
        if t.strip() and t.strip() not in out[pno].get_text():
            _die(1, f"page {pno + 1} : texte attendu absent après retouche : {t!r}")
    try:
        import numpy as np
    except ImportError:
        print("GARDE numpy absent : preuve pixel non jouée"); print(json.dumps(rapport, ensure_ascii=False)); sys.exit(2)
    DPI = 150; sc = DPI / 72
    for i in range(len(out)):
        a = original[i].get_pixmap(dpi=DPI); b = out[i].get_pixmap(dpi=DPI)
        A = np.frombuffer(a.samples, np.uint8).reshape(a.h, a.w, a.n); B = np.frombuffer(b.samples, np.uint8).reshape(b.h, b.w, b.n)
        if A.shape != B.shape:
            _die(1, f"page {i + 1} : dimensions différentes après retouche")
        diff = (A != B).any(axis=2); mask = np.zeros_like(diff)
        for z in zones.get(i, []):
            mask[max(0, int(z.y0 * sc) - 4):int(z.y1 * sc) + 4, max(0, int(z.x0 * sc) - 4):int(z.x1 * sc) + 4] = True
        hors = int((diff & ~mask).sum()); rapport["pages"][i + 1] = {"zones": len(zones.get(i, [])), "pixels_hors_zones": hors}
        if hors:
            ys, xs = np.where(diff & ~mask)
            _die(1, f"page {i + 1} : {hors} pixels changés HORS zones (y {ys.min() / sc:.1f}-{ys.max() / sc:.1f}, x {xs.min() / sc:.1f}-{xs.max() / sc:.1f})")
    print("OK " + json.dumps(rapport, ensure_ascii=False)); sys.exit(0)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        _die(2, "usage : python retouche_pdf.py spec.json")
    main(sys.argv[1])
