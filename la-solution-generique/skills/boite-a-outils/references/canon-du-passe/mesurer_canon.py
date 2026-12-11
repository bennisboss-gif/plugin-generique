#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mesurer_canon.py : la sonde de la compétence canon-du-passe.

Trois verbes, zéro jugement :

  mesure  <pdf> [--json out.json]      lit la COUVERTURE (page 1) et la CLÔTURE (dernière page)
                                        par pixels et rend chaque élément en FRACTIONS DE PAGE.
  compare <canon.json> <pdf> [--tol 0.5] [--ecarts ecarts.json]
                                        mesure le pdf puis compare chaque élément au canon ;
                                        écart > tol (en points de % de page) = FAIL, code 1 ;
                                        tout élément hors canon = FAIL sauf s'il est listé dans
                                        --ecarts (les ÉCARTS POUR VETO du chantier).
  cote    <image> [--canon canon.json]  écart-type de luminance sous le médaillon à DROITE et
                                        à GAUCHE du canon ; rend le côté recommandé par la règle
                                        du ratio 1,5, sinon PLANCHE.

Deux modes, choisis par la STRUCTURE de la page, jamais par le nom du fichier :
  - page aplatie (une seule image pleine page, aucun texte) = mode PIXELS : les références validées
    sont des PDF aplatis, on mesure ce qu'on voit ;
  - page portant des objets (texte vectoriel, image du médaillon, filet dessiné) = mode STRUCTURE :
    positions exactes lues dans le PDF, aucun seuil de couleur. Un rendu chaud (photo au couchant)
    sature le masque or du mode pixels ; le mode structure n'a pas ce défaut.

Éléments cherchés (le canon du genre « paysage, photo pleine page ») :
  cover    : medaillon (or), filet (blanc, fin), titre (blanc, grand), sousligne (blanc, petit)
  cloture  : medaillon (or), titre (blanc, grand, facultatif), lignebasse (blanc, petit)

Rendu à 1923 px de large (largeur de mesure du 25/08/2026, session Chat 2026-08-25#15).
Dépendances : pymupdf, numpy, scipy (ndimage.label).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

try:
    import pymupdf as fitz
except ImportError:  # anciens paquets
    import fitz  # type: ignore
from scipy import ndimage

LARGEUR_RENDU = 1923


# --------------------------------------------------------------------------- rendu
def rendre(pdf: str, page: str) -> np.ndarray:
    doc = fitz.open(pdf)
    idx = 0 if page == "cover" else len(doc) - 1
    p = doc[idx]
    z = LARGEUR_RENDU / p.rect.width
    pix = p.get_pixmap(matrix=fitz.Matrix(z, z), alpha=False)
    arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]
    return arr.copy()


def charger_image(chemin: str) -> np.ndarray:
    from PIL import Image

    im = Image.open(chemin).convert("RGB")
    w, h = im.size
    if w != LARGEUR_RENDU:
        im = im.resize((LARGEUR_RENDU, round(h * LARGEUR_RENDU / w)))
    return np.asarray(im).copy()


# --------------------------------------------------------------------------- masques
def masque_or(rgb: np.ndarray) -> np.ndarray:
    r = rgb[:, :, 0].astype(int)
    g = rgb[:, :, 1].astype(int)
    b = rgb[:, :, 2].astype(int)
    return (r > 90) & (r > g) & (g > b) & ((r - b) > 30) & ((g - b) > 10)


def masque_blanc(rgb: np.ndarray) -> np.ndarray:
    mn = rgb.min(axis=2).astype(int)
    mx = rgb.max(axis=2).astype(int)
    return (mn > 200) & ((mx - mn) < 45)


def composantes(mask: np.ndarray):
    lab, n = ndimage.label(mask)
    objs = ndimage.find_objects(lab)
    out = []
    for i, sl in enumerate(objs, start=1):
        if sl is None:
            continue
        y0, y1 = sl[0].start, sl[0].stop
        x0, x1 = sl[1].start, sl[1].stop
        area = int((lab[sl] == i).sum())
        out.append({"x0": x0, "x1": x1, "y0": y0, "y1": y1, "w": x1 - x0, "h": y1 - y0, "area": area})
    return out


# --------------------------------------------------------------------------- mesure
def pct(v: float, ref: float) -> float:
    return round(100.0 * v / ref, 1)


def trouver_medaillon(rgb: np.ndarray, W: int, H: int):
    """Le médaillon est un ANNEAU d'or fin (monogramme [societe] dans un cercle). On ne cherche pas une
    tache pleine : on convole le masque or avec un anneau fin de rayon R (5 px de large), pour des
    diamètres de 6 à 14 % de W par pas de 0,2 % W, et on garde le centre et le rayon de score
    maximal. Score = densité sur l'anneau moins la plus forte des densités des deux bandes
    voisines (R-11..R-5 px dedans, R+5..R+11 px dehors) : un anneau a du vide des deux côtés,
    un aplat d'or (pont de bateau, façade) n'en a pas. Seuils : densité annulaire >= 0,12 et
    chaque bande voisine < 0,5 fois la densité annulaire."""
    from scipy.signal import fftconvolve

    mask = masque_or(rgb).astype(np.float32)
    meilleur = None
    for diam in np.arange(0.06 * W, 0.14 * W + 1, 0.002 * W):
        R = diam / 2.0
        k = int(np.ceil(R)) + 12
        yy, xx = np.mgrid[-k:k + 1, -k:k + 1]
        rr = np.sqrt(xx ** 2 + yy ** 2)
        noyaux = {
            "a": ((rr >= R - 2.5) & (rr <= R + 2.5)),
            "in": ((rr >= R - 11) & (rr <= R - 5)),
            "out": ((rr >= R + 5) & (rr <= R + 11)),
        }
        dens = {n: fftconvolve(mask, k_.astype(np.float32) / k_.sum(), mode="same") for n, k_ in noyaux.items()}
        score = dens["a"] - np.maximum(dens["in"], dens["out"])
        j = int(np.argmax(score))
        cy_px, cx_px = divmod(j, W)
        cand = {"cx_px": cx_px, "cy_px": cy_px, "diam_px": float(diam), "score": float(score[cy_px, cx_px]),
                "dens": float(dens["a"][cy_px, cx_px]), "in": float(dens["in"][cy_px, cx_px]), "out": float(dens["out"][cy_px, cx_px])}
        if meilleur is None or cand["score"] > meilleur["score"]:
            meilleur = cand
    m = meilleur
    if m is None or m["dens"] < 0.12 or m["in"] >= 0.5 * m["dens"] or m["out"] >= 0.5 * m["dens"]:
        return None
    r = m["diam_px"] / 2
    px = {"x0": int(m["cx_px"] - r), "x1": int(m["cx_px"] + r), "y0": int(m["cy_px"] - r), "y1": int(m["cy_px"] + r)}
    return {"cx": pct(m["cx_px"], W), "cy": pct(m["cy_px"], H), "diam": pct(m["diam_px"], W), "dens": round(m["dens"], 2), "_px": px}


def masque_details_clairs(rgb: np.ndarray, seuil: int) -> np.ndarray:
    """Pixels CLAIRS et FINS : chapeau haut-de-forme (structure 9x9) sur la luminance. Un trait de
    lettre ou un filet (1 à 7 px de large) ressort ; un mur blanc, un ciel, une coque (grandes zones
    claires) ne ressortent pas. seuil = hauteur minimale du détail au-dessus de son voisinage."""
    lum = (0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]).astype(np.float32)
    th = ndimage.white_tophat(lum, size=(9, 9))
    return (th > seuil) & (lum > 130)


def rangees_blanches(rgb: np.ndarray, W: int, H: int, xc_px: float, y_min_px: float, demi_bande: float, seuil: int = 45):
    """Détails clairs dans la bande verticale centrée sur xc_px, sous y_min_px et au-dessus de
    97 % de H (la bande blanche de pied, présente sur les références, est mesurée à part),
    regroupés en rangées (écart vertical > 6 px = nouvelle rangée)."""
    mask = masque_details_clairs(rgb, seuil)
    x0 = int(max(0, xc_px - demi_bande))
    x1 = int(min(W, xc_px + demi_bande))
    y_max = int(0.97 * H)
    sub = np.zeros_like(mask)
    sub[int(y_min_px):y_max, x0:x1] = mask[int(y_min_px):y_max, x0:x1]
    comps = [c for c in composantes(sub) if c["area"] >= 3]
    comps.sort(key=lambda c: c["y0"])
    rangs = []
    for c in comps:
        if rangs and c["y0"] <= rangs[-1]["y1"] + 6:
            r = rangs[-1]
            r["x0"] = min(r["x0"], c["x0"]); r["x1"] = max(r["x1"], c["x1"])
            r["y0"] = min(r["y0"], c["y0"]); r["y1"] = max(r["y1"], c["y1"])
            r["n"] += 1; r["comps"].append(c)
        else:
            rangs.append({"x0": c["x0"], "x1": c["x1"], "y0": c["y0"], "y1": c["y1"], "n": 1, "comps": [c]})
    # Une rangée de TEXTE : au moins 3 composantes, dont au moins 60 % partagent la même ligne de
    # pied (y1 à ±3 px de la médiane) : des capitales s'alignent, des toits et des fenêtres non.
    out = []
    for r in rangs:
        if r["n"] >= 3:
            y1s = np.array([c["y1"] for c in r["comps"]])
            r["alignement"] = float((np.abs(y1s - np.median(y1s)) <= 3).mean())
            if r["alignement"] >= 0.6:
                out.append(r)
    return out


def trouver_filet(rgb: np.ndarray, W: int, H: int, xc_px: float, y_min_px: float, demi_bande: float):
    """Le filet est un trait horizontal clair de 1 à 4 px de haut, centré sur l'axe du médaillon,
    long d'au moins 8 % de W. Chapeau haut-de-forme VERTICAL (structure 7x1) : seuls les traits
    plus fins que 7 px ressortent, quel que soit le fond. Retourne la rangée ou None."""
    lum = (0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]).astype(np.float32)
    th = ndimage.white_tophat(lum, size=(7, 1))
    mask = (th > 30) & (lum > 150)
    x0 = int(max(0, xc_px - demi_bande)); x1 = int(min(W, xc_px + demi_bande))
    y_max = int(0.97 * H)
    meilleurs = []
    for y in range(int(y_min_px), y_max):
        ligne = mask[y, x0:x1]
        # plus longue série de vrais, centrée à ±2 % W de l'axe
        best_len, best_start, cur, start = 0, 0, 0, 0
        for i, v in enumerate(ligne):
            if v:
                if cur == 0:
                    start = i
                cur += 1
                if cur > best_len:
                    best_len, best_start = cur, start
            else:
                cur = 0
        if best_len >= 0.08 * W:
            cx = x0 + best_start + best_len / 2
            if abs(cx - xc_px) <= 0.02 * W:
                meilleurs.append((y, best_len, cx))
    if not meilleurs:
        return None
    # regrouper les y contigus
    ys = [m[0] for m in meilleurs]
    y0 = ys[0]; y1 = ys[0]
    for y in ys[1:]:
        if y <= y1 + 1:
            y1 = y
        else:
            break
    sel = [m for m in meilleurs if y0 <= m[0] <= y1]
    if (y1 - y0 + 1) > 4:
        return None
    larg = max(m[1] for m in sel); cx = float(np.mean([m[2] for m in sel]))
    return {"cy": pct((y0 + y1) / 2, H), "cx": pct(cx, W), "larg": pct(larg, W), "ep_px": int(y1 - y0 + 1)}


def bande_basse(rgb: np.ndarray, W: int, H: int):
    """Bande claire pleine largeur au pied de page (présente sur les deux références) :
    lignes où >= 90 % des pixels sont clairs et peu saturés, cherchées sous 90 % de H."""
    mn = rgb.min(axis=2).astype(int); mx = rgb.max(axis=2).astype(int)
    clair = ((mn > 200) & ((mx - mn) < 45)).mean(axis=1)
    ys = [y for y in range(int(0.9 * H), H) if clair[y] >= 0.9]
    if not ys:
        return None
    return {"y0": pct(min(ys), H), "haut": pct(max(ys) - min(ys) + 1, H)}


def classer_rangees(rangs, W: int, H: int, xc_px: float, avec_titre: bool):
    """Rangées de texte centrées sur l'axe du médaillon (±2 % W), de hauteur 8 px à 3,5 % H :
    la première est le titre, la suivante la sous-ligne."""
    out = {}
    for r in rangs:
        h = r["y1"] - r["y0"]
        w = r["x1"] - r["x0"]
        cx = (r["x0"] + r["x1"]) / 2
        if h < 8 or h > 0.035 * H or w < 0.03 * W or abs(cx - xc_px) > 0.02 * W:
            continue
        item = {"cx": pct(cx, W), "cy": pct((r["y0"] + r["y1"]) / 2, H), "haut": pct(h, H), "larg": pct(w, W), "alignement": round(r["alignement"], 2)}
        if avec_titre and "titre" not in out:
            out["titre"] = item
        elif "sousligne" not in out:
            out["sousligne"] = item
    return out


def mesurer_page(rgb: np.ndarray, page: str) -> dict:
    H, W = rgb.shape[:2]
    res = {"page": page, "W_px": W, "H_px": H}
    med = trouver_medaillon(rgb, W, H)
    if med is None:
        res["medaillon"] = None
        return res
    px = med.pop("_px")
    res["medaillon"] = med
    xc = (px["x0"] + px["x1"]) / 2
    rangs = rangees_blanches(rgb, W, H, xc, px["y1"] + 4, demi_bande=0.16 * W)
    cls = classer_rangees(rangs, W, H, xc, avec_titre=True)
    filet = trouver_filet(rgb, W, H, xc, px["y1"] + 4, demi_bande=0.16 * W)
    if filet:
        cls["filet"] = filet
    if page == "cloture":
        # en clôture le titre est facultatif ; la ligne basse est la rangée la plus basse
        basses = [r for r in rangs if (r["y1"] - r["y0"]) >= 6 and (r["x1"] - r["x0"]) >= 0.03 * W]
        if basses:
            r = max(basses, key=lambda r: r["y1"])
            cls["lignebasse"] = {"cx": pct((r["x0"] + r["x1"]) / 2, W), "cy": pct((r["y0"] + r["y1"]) / 2, H), "haut": pct(r["y1"] - r["y0"], H), "larg": pct(r["x1"] - r["x0"], W)}
            if "titre" in cls and abs(cls["titre"]["cy"] - cls["lignebasse"]["cy"]) < 0.5:
                del cls["titre"]
            cls.pop("sousligne", None)
    res.update(cls)
    res["bande_basse"] = bande_basse(rgb, W, H)
    return res


ROMAIN_RE = None


def _est_millesime_romain(texte: str) -> bool:
    import re
    t = texte.replace(" ", "")
    return re.search(r"M{1,2}[CDLXVI]{2,}", t) is not None


def mesurer_page_structure(pdf: str, page: str):
    """Mode STRUCTURE : objets du PDF. Rend None si la page est aplatie (une seule image pleine
    page et aucun texte) : le mode pixels prend alors le relais."""
    doc = fitz.open(pdf)
    p = doc[0 if page == "cover" else len(doc) - 1]
    W, H = p.rect.width, p.rect.height
    images = p.get_image_info()
    spans = []
    for blk in p.get_text("dict")["blocks"]:
        if blk["type"] != 0:
            continue
        for ln in blk["lines"]:
            for sp in ln["spans"]:
                if sp["text"].strip():
                    spans.append(sp)
    petites = [im for im in images if (im["bbox"][2] - im["bbox"][0]) < 0.5 * W]
    if not spans and not petites:
        return None
    res = {"page": page, "mode": "structure", "W_pt": round(W, 1), "H_pt": round(H, 1)}
    # médaillon : image carrée (aspect 0,9 à 1,1) de 6 à 14 % W
    med = None
    for im in petites:
        b = im["bbox"]; w = b[2] - b[0]; h = b[3] - b[1]
        if 0.06 * W <= w <= 0.14 * W and 0.9 <= w / max(h, 1e-6) <= 1.1:
            med = {"cx": pct((b[0] + b[2]) / 2, W), "cy": pct((b[1] + b[3]) / 2, H), "diam": pct(w, W)}
    res["medaillon"] = med
    # filet : rectangle plein de moins de 3 pt de haut et de 8 à 40 % W de large
    for dr in p.get_drawings():
        r = dr["rect"]
        if r.height < 3 and 0.08 * W <= r.width <= 0.40 * W and dr.get("fill") is not None:
            res["filet"] = {"cy": pct((r.y0 + r.y1) / 2, H), "cx": pct((r.x0 + r.x1) / 2, W), "larg": pct(r.width, W), "ep_pt": round(r.height, 2)}
            break
    # rangées de texte : spans regroupés par centre y (±0,3 % H)
    spans.sort(key=lambda sp: (sp["bbox"][1] + sp["bbox"][3]) / 2)
    rangs = []
    for sp in spans:
        cy = (sp["bbox"][1] + sp["bbox"][3]) / 2
        if rangs and abs(cy - rangs[-1]["cy_pt"]) <= 0.003 * H:
            r = rangs[-1]
            r["x0"] = min(r["x0"], sp["bbox"][0]); r["x1"] = max(r["x1"], sp["bbox"][2])
            r["size"] = max(r["size"], sp["size"]); r["texte"] += sp["text"]
        else:
            rangs.append({"cy_pt": cy, "x0": sp["bbox"][0], "x1": sp["bbox"][2], "size": sp["size"], "texte": sp["text"]})
    rangees = [{"cx": pct((r["x0"] + r["x1"]) / 2, W), "cy": pct(r["cy_pt"], H), "taille_pt": round(r["size"], 1), "larg": pct(r["x1"] - r["x0"], W), "texte": r["texte"].strip()[:60]} for r in rangs]
    res["rangees"] = rangees
    if rangees:
        if page == "cover":
            titre = max(rangees, key=lambda r: r["taille_pt"])
            res["titre"] = titre
            apres = [r for r in rangees if r["cy"] > titre["cy"]]
            if apres:
                res["sousligne"] = apres[0]
        else:
            millesimes = [r for r in rangees if _est_millesime_romain(r["texte"])]
            if millesimes:
                res["lignebasse"] = millesimes[-1]
            grands = [r for r in rangees if r["taille_pt"] >= 24]
            if grands:
                res["titre"] = grands[0]
    return res


def mesurer(pdf: str) -> dict:
    out = {"source": Path(pdf).name}
    for page in ("cover", "cloture"):
        m = mesurer_page_structure(pdf, page)
        if m is None:
            m = mesurer_page(rendre(pdf, page), page)
            m["mode"] = "pixels"
        out[page] = m
    return out


def imprimer(m: dict) -> None:
    for page in ("cover", "cloture"):
        d = m[page]
        dim = f"{d['W_px']}x{d['H_px']} px" if "W_px" in d else f"{d['W_pt']}x{d['H_pt']} pt"
        print(f"[{m['source']}] {page} (mode {d.get('mode', 'pixels')}, {dim})")
        for k in ("medaillon", "filet", "titre", "sousligne", "lignebasse", "bande_basse"):
            if k in d and d[k]:
                print(f"  {k:10s} " + "  ".join(f"{a}={v}" for a, v in d[k].items()))
            elif k in d:
                print(f"  {k:10s} ABSENT")
        for r in d.get("rangees", []):
            print(f"  rangée    cy={r['cy']} taille={r['taille_pt']}pt larg={r['larg']} '{r['texte']}'")


# --------------------------------------------------------------------------- compare
CLES_COMPAREES = {
    "medaillon": ("cx", "cy", "diam"),
    "filet": ("cy", "larg"),
    "titre": ("cy",),
    "sousligne": ("cy",),
    "lignebasse": ("cy",),
}


def comparer(canon: dict, m: dict, tol: float, miroir_ok: bool = True, ecarts=()) -> int:
    """Chaque élément du canon doit exister dans la mesure et tomber à ±tol points de % de page.
    Le miroir (side=left) est admis : cx est comparé à cx OU à 100-cx. Un élément listé dans les
    écarts journalisés (clé "<page>.<élément>") est rendu 'veto', jamais FAIL : il attend l'humain."""
    echecs = 0
    cles_veto = [a.split(" : ")[0].strip() for a in ecarts]
    for page in ("cover", "cloture"):
        c = canon.get(page, {})
        d = m.get(page, {})
        for elt, cles in CLES_COMPAREES.items():
            if elt not in c:
                continue
            if elt not in d or not d[elt]:
                if f"{page}.{elt}" in canon.get("facultatif", []):
                    print(f"ok   {page}.{elt} : facultatif, absent du rendu")
                    continue
                print(f"FAIL {page}.{elt} : attendu, ABSENT du rendu")
                echecs += 1
                continue
            for k in cles:
                if k not in c[elt]:
                    continue
                att = c[elt][k]
                obt = d[elt].get(k)
                if obt is None:
                    print(f"FAIL {page}.{elt}.{k} : non mesuré")
                    echecs += 1
                    continue
                ecart = abs(obt - att)
                if k == "cx" and miroir_ok:
                    ecart = min(ecart, abs(obt - (100 - att)))
                ok = ecart <= tol
                if not ok and f"{page}.{elt}" in cles_veto:
                    print(f"veto {page}.{elt}.{k} : attendu {att} mesuré {obt} écart {ecart:.1f}, journalisé pour veto")
                    continue
                print(f"{'ok  ' if ok else 'FAIL'} {page}.{elt}.{k} : attendu {att} mesuré {obt} écart {ecart:.1f} (tol {tol})")
                if not ok:
                    echecs += 1
    # la bande de pied n'est mesurable qu'en mode pixels ; en mode structure elle n'est pas un objet
    for page in ("cover", "cloture"):
        d = m.get(page, {})
        if canon.get(page, {}).get("bande_basse") and d.get("mode") == "pixels" and not d.get("bande_basse"):
            print(f"FAIL {page}.bande_basse : attendue, ABSENTE du rendu")
            echecs += 1
    # G3 en mode structure : toute rangée de texte qui n'est ni le titre, ni la sous-ligne, ni la ligne
    # basse est HORS CANON ; elle passe seulement si le canon la liste dans admis_sous_veto.
    # Écarts admis : entrées "<page>.<élément> : <raison>" ou "<page>.contient:<motif> : <raison>"
    # (motif cherché dans le texte de la rangée, espaces retirés, sans casse). Source : le canon
    # (admis_sous_veto, rare) et le fichier --ecarts du chantier (ÉCARTS POUR VETO journalisés).
    admis = list(canon.get("admis_sous_veto", [])) + list(ecarts)
    cles_admises = [a.split(" : ")[0].strip() for a in admis]

    def admis_texte(page, texte):
        t = texte.replace(" ", "").lower()
        return any(c.startswith(f"{page}.contient:") and c.split("contient:", 1)[1].replace(" ", "").lower() in t for c in cles_admises)

    for page in ("cover", "cloture"):
        d = m.get(page, {})
        if d.get("mode") != "structure":
            continue
        # un élément nommé présent dans le rendu mais absent du canon de cette page
        for k in ("titre", "sousligne", "lignebasse", "filet"):
            if d.get(k) and k not in canon.get(page, {}):
                cle = f"{page}.{k}"
                if cle in cles_admises:
                    print(f"veto {cle} : hors canon, admis sous veto")
                else:
                    print(f"FAIL {cle} : HORS CANON (absent de la référence), ni journalisé ni admis")
                    echecs += 1
        connus = [d.get(k) for k in ("titre", "sousligne", "lignebasse") if d.get(k)]
        for r in d.get("rangees", []):
            if r in connus:
                continue
            cle = f"{page}.texte@{r['cy']}"
            if cle in cles_admises or admis_texte(page, r["texte"]):
                print(f"veto {cle} : hors canon, admis sous veto : '{r['texte']}'")
            else:
                print(f"FAIL {cle} : HORS CANON, ni journalisé ni admis : '{r['texte']}'")
                echecs += 1
    print(f"VERDICT : {'CONFORME' if echecs == 0 else f'NON CONFORME ({echecs} écart(s))'}")
    return 0 if echecs == 0 else 1


# --------------------------------------------------------------------------- côté
def cote(image: str, canon: dict | None) -> int:
    rgb = charger_image(image)
    H, W = rgb.shape[:2]
    cov = (canon or {}).get("cover", {}).get("medaillon", {"cx": 74.3, "cy": 36.5, "diam": 10.2})
    cy = cov["cy"] / 100 * H
    r = cov["diam"] / 100 * W / 2
    lum = (0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2])
    yy, xx = np.mgrid[0:H, 0:W]
    res = {}
    for nom, cxp in (("right", cov["cx"]), ("left", 100 - cov["cx"])):
        cx = cxp / 100 * W
        disque = ((xx - cx) ** 2 + (yy - cy) ** 2) <= r * r
        res[nom] = float(lum[disque].std())
    r_, l_ = res["right"], res["left"]
    ratio = max(r_, l_) / max(min(r_, l_), 1e-6)
    if ratio >= 1.5:
        reco = "right" if r_ < l_ else "left"
    else:
        reco = "PLANCHE"
    print(f"ecart-type luminance sous le medaillon : right={r_:.1f} left={l_:.1f} ratio={ratio:.2f}")
    print(f"COTE : {reco}")
    return 0


# --------------------------------------------------------------------------- main
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Sonde canon-du-passe : mesure, compare, côté.")
    sub = ap.add_subparsers(dest="verbe", required=True)
    a = sub.add_parser("mesure"); a.add_argument("pdf"); a.add_argument("--json")
    b = sub.add_parser("compare"); b.add_argument("canon"); b.add_argument("pdf"); b.add_argument("--tol", type=float, default=0.5)
    b.add_argument("--ecarts", help="JSON du chantier : liste des ÉCARTS POUR VETO journalisés (clé : raison)")
    c = sub.add_parser("cote"); c.add_argument("image"); c.add_argument("--canon")
    ns = ap.parse_args(argv)
    if ns.verbe == "mesure":
        m = mesurer(ns.pdf)
        imprimer(m)
        if ns.json:
            Path(ns.json).write_text(json.dumps(m, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"écrit {ns.json}")
        return 0
    if ns.verbe == "compare":
        canon = json.loads(Path(ns.canon).read_text(encoding="utf-8"))
        ecarts = json.loads(Path(ns.ecarts).read_text(encoding="utf-8")) if ns.ecarts else []
        if isinstance(ecarts, dict):
            ecarts = ecarts.get("ecarts", [])
        m = mesurer(ns.pdf)
        imprimer(m)
        return comparer(canon, m, ns.tol, ecarts=ecarts)
    if ns.verbe == "cote":
        canon = json.loads(Path(ns.canon).read_text(encoding="utf-8")) if ns.canon else None
        return cote(ns.image, canon)
    return 2


if __name__ == "__main__":
    sys.exit(main())
