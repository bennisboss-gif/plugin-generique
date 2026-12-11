# -*- coding: utf-8 -*-
"""sonder_canon_page.py : lit le canon d'une page (fenêtre d'image + aplat) en DEUX provenances.

Organe de la gravure du 02/09/2026 (leçons 2 et 3 du handoff 2026-09-01#4, chantier
brochure-paris-client, rejouées sur [noeud] le 03/09/2026 sur le v12 publié, sha b8ac8022) :
- la FENÊTRE d'image d'un canon se lit dans l'ordre de clip du flux (`get_cdrawings(extended=True)`,
  champ `scissor`), puis se CONFIRME au pixel ; la bbox de l'image (`get_image_info`) rend le
  PLACEMENT, qui déborde dès que l'image est posée en cover puis clippée ;
- l'APLAT d'une page se mesure au pixel MODAL du rastère (entier 0 à 255, process frais), jamais
  dans le `fill` flottant déclaré (PyMuPDF tronque : 0.9137 rend 232, pas 233).

Dépendances : pymupdf + stdlib SEULEMENT (numpy est absent du Python 3.14 de [noeud], mesuré le
03/09/2026 ; un organe qui ne tourne pas sur le nœud qui le grave n'existe pas là). Zéro réseau.
Un process par appel : process frais par construction (cache de glyphes PyMuPDF).

Usage :
  "C:/Program Files/Python314/python.exe" skills/verrou-de-coherence/sonder_canon_page.py <pdf> <page 1-based> [--json] [--canon canon.json] [--genre fiche|sommaire|cover_cloture]

Sortie : JSON {page, clips, fenetres, images, aplat, canon} ; exit 0 si toutes les fenêtres sont
confirmées au pixel et si les zones d'aplat concordent (et, avec --canon, si fenêtre et aplat
égalent le canon : tolérance 1 pt sur la fenêtre, 0 niveau sur l'aplat) ; exit 1 sinon.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter

try:
    import pymupdf
except ImportError:  # pragma: no cover
    import fitz as pymupdf  # type: ignore

# Seuil de différence de couleur (somme des écarts absolus RGB) qui marque une transition.
SEUIL_TRANSITION = 12
# Recherche de la transition à +/- RAYON pt du bord déclaré ; confirmé si l'écart est <= TOL_PT.
RAYON = 3
TOL_PT = 1.0
# Une fenêtre d'image occupe entre 5 % et 98 % de la page (au-delà : clip de page ; en deçà :
# clip de texte, logo, pictogramme).
AIRE_MIN = 0.05
AIRE_MAX = 0.98
# Pas d'échantillonnage du modal (un pixel sur PAS, dans les deux axes).
PAS = 3


def _r(v, n=2):
    return round(float(v), n)


def _tuple(rect):
    return [_r(rect.x0), _r(rect.y0), _r(rect.x1), _r(rect.y1)]


def clips_de_page(page):
    """Ordres de clip du flux, champ `scissor` (`rect` vaut None sur ces entrées en PyMuPDF 1.27)."""
    out = []
    for d in page.get_cdrawings(extended=True):
        if d.get("type") != "clip":
            continue
        sc = d.get("scissor") or d.get("rect")
        if sc is None:
            continue
        r = pymupdf.Rect(sc)
        out.append({"scissor": _tuple(r), "level": d.get("level"), "rect": r})
    return out


def fenetres_declarees(page, clips):
    aire = page.rect.get_area()
    vues = []
    fen = []
    for c in clips:
        frac = c["rect"].get_area() / aire if aire else 0
        if not (AIRE_MIN <= frac <= AIRE_MAX):
            continue
        key = tuple(c["scissor"])
        if key in vues:
            continue
        vues.append(key)
        fen.append({"rect": c["rect"], "scissor": c["scissor"], "provenance": "clip", "level": c["level"]})
    return fen


def images_de_page(page):
    out = []
    for info in page.get_image_info(xrefs=True):
        r = pymupdf.Rect(info["bbox"])
        out.append({"xref": info.get("xref"), "bbox": _tuple(r), "rect": r})
    return out


def marquer_debordements(images, fenetres):
    for im in images:
        im["deborde_de"] = None
        for f in fenetres:
            if f["provenance"] != "clip":
                continue
            inter = im["rect"] & f["rect"]
            if inter.is_empty:
                continue
            if not (f["rect"].contains(im["rect"])):
                im["deborde_de"] = f["scissor"]
                break


def fenetres_par_bbox(page, images):
    """Page SANS ordre de clip (moteur PyMuPDF, insert_image) : la fenêtre observée est la bbox."""
    aire = page.rect.get_area()
    fen = []
    for im in images:
        frac = im["rect"].get_area() / aire if aire else 0
        if AIRE_MIN <= frac <= AIRE_MAX:
            fen.append({"rect": im["rect"], "scissor": im["bbox"], "provenance": "bbox", "level": None,
                        "xref": im["xref"]})
    return fen


def _diff(a, b):
    return sum(abs(int(x) - int(y)) for x, y in zip(a, b))


def _pix(pm, x, y):
    x = min(max(int(x), 0), pm.width - 1)
    y = min(max(int(y), 0), pm.height - 1)
    return pm.pixel(x, y)


def _transition(pm, axe, fixe, bord, sens):
    """Cherche la transition de couleur autour de `bord` (pt) sur l'axe `axe` ('x' ou 'y') à la
    coordonnée `fixe` de l'autre axe. `sens` = +1 pour un bord gauche/haut (l'extérieur est en
    deçà), -1 pour un bord droit/bas (l'extérieur est au-delà). Rend le bord observé (pt) ou None."""
    def px(t):
        return _pix(pm, t, fixe) if axe == "x" else _pix(pm, fixe, t)

    b = int(round(bord))
    ext = px(b - sens * (RAYON + 1))
    rng = range(b - sens * RAYON, b + sens * (RAYON + 1), sens)
    for t in rng:
        if _diff(px(t), ext) > SEUIL_TRANSITION:
            # t est le premier pixel « dedans » ; pour un bord droit/bas, le bord est à t + 1.
            return float(t) if sens > 0 else float(t + 1)
    return None


def confirmer_fenetre(pm, f):
    r = f["rect"]
    fractions = (0.25, 0.5, 0.75)
    ys = [r.y0 + (r.y1 - r.y0) * q for q in fractions]
    xs = [r.x0 + (r.x1 - r.x0) * q for q in fractions]
    bords = {"x0": (r.x0, "x", ys, +1), "x1": (r.x1, "x", ys, -1),
             "y0": (r.y0, "y", xs, +1), "y1": (r.y1, "y", xs, -1)}
    confirme, ecarts, observes = {}, {}, {}
    for nom, (val, axe, fixes, sens) in bords.items():
        obs = [_transition(pm, axe, fx, val, sens) for fx in fixes]
        ok = [o for o in obs if o is not None and abs(o - val) <= TOL_PT]
        confirme[nom] = len(ok) >= 2
        observes[nom] = [None if o is None else _r(o) for o in obs]
        ecarts[nom] = _r(min((abs(o - val) for o in obs if o is not None), default=float("nan")))
    f["confirme"] = confirme
    f["observes_pt"] = observes
    f["ecarts_pt"] = ecarts
    f["verdict"] = "CONFIRMÉ" if all(confirme.values()) else "NON CONFIRMÉ"
    return f


def masques(page, fenetres, images):
    m = []
    for b in page.get_text("dict").get("blocks", []):
        r = pymupdf.Rect(b["bbox"])
        m.append(r + (-2, -2, 2, 2))
    for f in fenetres:
        m.append(f["rect"])
    for im in images:
        m.append(im["rect"])
    aire = page.rect.get_area()
    for d in page.get_drawings():
        r = d.get("rect")
        if r is None:
            continue
        if r.get_area() < 0.9 * aire:
            m.append(pymupdf.Rect(r) + (-1, -1, 1, 1))
    return m


def modal_zone(pm, zone, masks):
    x0, y0, x1, y1 = (int(zone.x0), int(zone.y0), int(zone.x1), int(zone.y1))
    x1 = min(x1, pm.width)
    y1 = min(y1, pm.height)
    locaux = [mk for mk in masks if not (mk & zone).is_empty]
    cnt = Counter()
    for y in range(y0, y1, PAS):
        for x in range(x0, x1, PAS):
            couvert = False
            for mk in locaux:
                if mk.x0 <= x < mk.x1 and mk.y0 <= y < mk.y1:
                    couvert = True
                    break
            if not couvert:
                cnt[pm.pixel(x, y)] += 1
    if not cnt:
        return None, 0
    val, n = cnt.most_common(1)[0]
    return list(val), n


def aplat_de_page(page, pm, fenetres, images):
    W, H = page.rect.width, page.rect.height
    zones = {
        "haut": pymupdf.Rect(0, 0, W, 0.10 * H),
        "milieu": pymupdf.Rect(0, 0.45 * H, W, 0.55 * H),
        "bas": pymupdf.Rect(0, 0.90 * H, W, H),
        "marge_gauche": pymupdf.Rect(0, 0, 0.05 * W, H),
        "marge_droite": pymupdf.Rect(0.95 * W, 0, W, H),
    }
    aire = page.rect.get_area()
    pleine_page = [im for im in images if im["rect"].get_area() >= AIRE_MAX * aire]
    if pleine_page:
        # Cover ou clôture : la photo couvre la page, l'aplat n'est pas visible ; on ne mesure pas
        # ce qu'on ne voit pas, et ce n'est pas une discordance.
        return {"modal": None, "concordant": True, "zones": {},
                "note": f"image pleine page (xref {pleine_page[0]['xref']}) : aplat non visible, non mesuré",
                "declaration": None}
    masks = masques(page, fenetres, images)
    res = {}
    for nom, z in zones.items():
        val, n = modal_zone(pm, z, masks)
        res[nom] = {"modal": val, "echantillons": n}
    valeurs = [tuple(v["modal"]) for v in res.values() if v["modal"] is not None]
    concordant = len(valeurs) > 0 and len(set(valeurs)) == 1
    modal = list(Counter(valeurs).most_common(1)[0][0]) if valeurs else None
    # fill déclaré : dessin dont le rect couvre >= 90 % de la page
    aire = page.rect.get_area()
    fill = None
    for d in page.get_drawings():
        r = d.get("rect")
        if r is not None and d.get("fill") is not None and r.get_area() >= 0.9 * aire:
            fill = [float(v) for v in d["fill"]]
            break
    decl = None
    if fill is not None:
        if len(fill) == 1:
            fill = fill * 3
        decl = {
            "fill_declare": [round(v, 4) for v in fill],
            "fill_x255_tronque": [int(v * 255 + 1e-6) for v in fill],
            "fill_x255_arrondi": [int(round(v * 255)) for v in fill],
        }
        if modal is not None:
            if modal == decl["fill_x255_tronque"] or modal == decl["fill_x255_arrondi"]:
                decl["verdict"] = "CONCORDANT"
            else:
                decl["verdict"] = "SIGNAL (ColorSpace ou autre rasterizer)"
    return {"modal": modal, "concordant": concordant, "zones": res, "declaration": decl}


def comparer_canon(canon, fenetres, aplat, genre):
    """Compare au fichier de canon : fenêtre (tolérance canon.tolerance_points, défaut 1 pt) et aplat
    (tolérance canon.tolerance_niveaux, défaut 0). Rend {genre, ecarts:[...], conforme}."""
    tol_pt = float(canon.get("tolerance_points", TOL_PT))
    tol_niv = int(canon.get("tolerance_niveaux", 0))
    ecarts = []
    aplats = canon.get("aplats", {})
    if genre is None:
        if fenetres:
            genre = "fiche"
        elif aplat["modal"] is not None:
            for g, spec in aplats.items():
                if list(spec.get("pixel", [])) == aplat["modal"]:
                    genre = g
                    break
            if genre is None:
                genre = "sommaire" if "sommaire" in aplats else next(iter(aplats), None)
    if fenetres and canon.get("fenetre"):
        cf = canon["fenetre"]
        f = fenetres[0]
        for i, nom in enumerate(("x0", "y0", "x1", "y1")):
            e = abs(float(f["scissor"][i]) - float(cf[i]))
            if e > tol_pt:
                ecarts.append(f"fenêtre {nom} : mesuré {f['scissor'][i]} contre canon {cf[i]} (écart {e:.2f} pt > {tol_pt} pt)")
        if f.get("verdict") != "CONFIRMÉ":
            ecarts.append("fenêtre déclarée non confirmée au pixel")
    elif canon.get("fenetre") and genre == "fiche":
        ecarts.append("aucune fenêtre d'image trouvée alors que le canon en déclare une")
    if genre in aplats and aplat["modal"] is not None:
        attendu = list(aplats[genre]["pixel"])
        d = max(abs(a - b) for a, b in zip(attendu, aplat["modal"]))
        if d > tol_niv:
            ecarts.append(f"aplat {genre} : mesuré {aplat['modal']} contre canon {attendu} (écart {d} niveau(x) > {tol_niv})")
    elif aplat["modal"] is None and not aplat.get("note"):
        ecarts.append("aplat non mesurable (zones vides)")
    if not aplat["concordant"]:
        ecarts.append("zones d'aplat discordantes sur la page")
    return {"genre": genre, "fichier": canon.get("_fichier"), "ecarts": ecarts, "conforme": not ecarts}


def sonder(pdf, page_no, canon=None, genre=None):
    doc = pymupdf.open(pdf)
    if not (1 <= page_no <= doc.page_count):
        raise SystemExit(f"page {page_no} hors du document ({doc.page_count} pages)")
    page = doc[page_no - 1]
    clips = clips_de_page(page)
    images = images_de_page(page)
    fen = fenetres_declarees(page, clips)
    marquer_debordements(images, fen)
    if not fen:
        fen = fenetres_par_bbox(page, images)
    pm = page.get_pixmap(matrix=pymupdf.Matrix(1, 1), alpha=False)
    for f in fen:
        confirmer_fenetre(pm, f)
    aplat = aplat_de_page(page, pm, fen, images)
    res = {
        "fichier": os.path.abspath(pdf),
        "page": page_no,
        "taille_pt": [_r(page.rect.width), _r(page.rect.height)],
        "rastere_px": [pm.width, pm.height],
        "clips": [{"scissor": c["scissor"], "level": c["level"]} for c in clips],
        "fenetres": [{k: v for k, v in f.items() if k != "rect"} for f in fen],
        "images": [{k: v for k, v in im.items() if k != "rect"} for im in images],
        "aplat": aplat,
    }
    ok = all(f["verdict"] == "CONFIRMÉ" for f in fen) and aplat["concordant"]
    if canon is not None:
        res["canon"] = comparer_canon(canon, fen, aplat, genre)
        ok = ok and res["canon"]["conforme"]
    res["verdict"] = "CONFORME" if ok else "ÉCART"
    return res, ok


def texte(res):
    lignes = [f"Page {res['page']} de {res['fichier']} ({res['taille_pt'][0]} x {res['taille_pt'][1]} pt)"]
    for f in res["fenetres"]:
        lignes.append(f"  fenêtre ({f['provenance']}) {f['scissor']} : {f['verdict']} ; écarts pt {f['ecarts_pt']}")
    for im in res["images"]:
        deb = f" DÉBORDE de {im['deborde_de']}" if im.get("deborde_de") else ""
        lignes.append(f"  image xref {im['xref']} bbox {im['bbox']}{deb}")
    a = res["aplat"]
    if a.get("note"):
        lignes.append(f"  aplat : {a['note']}")
    else:
        lignes.append(f"  aplat modal {a['modal']} ({'CONCORDANT' if a['concordant'] else 'DISCORDANT'} sur les zones : "
                  + ", ".join(f"{k}={v['modal']}" for k, v in a["zones"].items()) + ")")
    if a.get("declaration"):
        d = a["declaration"]
        lignes.append(f"  fill déclaré {d['fill_declare']} ; x255 tronqué {d['fill_x255_tronque']} ; arrondi {d['fill_x255_arrondi']} ; {d.get('verdict', '')}")
    if "canon" in res:
        c = res["canon"]
        lignes.append(f"  canon ({c['genre']}) : {'CONFORME' if c['conforme'] else 'ÉCART'}")
        for e in c["ecarts"]:
            lignes.append(f"    - {e}")
    lignes.append(f"  verdict : {res['verdict']}")
    return "\n".join(lignes)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Sonde le canon d'une page : fenêtre (clip déclaré confirmé au pixel) et aplat (pixel modal).")
    ap.add_argument("pdf")
    ap.add_argument("page", type=int, help="numéro de page, 1-based")
    ap.add_argument("--json", action="store_true", help="sortie JSON")
    ap.add_argument("--canon", help="fichier JSON de canon (fenetre, aplats, tolérances)")
    ap.add_argument("--genre", choices=["fiche", "sommaire", "cover_cloture"], help="genre de page à comparer (défaut : déduit)")
    a = ap.parse_args(argv)
    canon = None
    if a.canon:
        with open(a.canon, encoding="utf-8") as fh:
            canon = json.load(fh)
        canon["_fichier"] = os.path.abspath(a.canon)
    res, ok = sonder(a.pdf, a.page, canon, a.genre)
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        print(texte(res))
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    sys.exit(main())
