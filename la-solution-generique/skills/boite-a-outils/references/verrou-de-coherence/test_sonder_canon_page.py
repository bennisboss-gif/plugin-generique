# -*- coding: utf-8 -*-
"""Banc de sonder_canon_page.py : quatre polarités synthétiques (pymupdf seul), plus un rejeu sur le
v12 publié quand sa copie locale existe.

Lancer : "C:/Program Files/Python314/python.exe" skills/verrou-de-coherence/test_sonder_canon_page.py
Exit 0 si toutes les polarités passent, 1 sinon. Chaque polarité joue la sonde dans un process
FRAIS (subprocess), comme en chantier.

Polarités :
  P1 (verte)  fiche « à la Chromium » : aplat 211/255, photo posée PLUS GRANDE que la fenêtre puis
              clippée par un ordre `re W n` sur (99, 146.25, 960.75, 933.75), capsule et titre à
              1069.99 par-dessus. Attendu : clip lu dans `scissor`, CONFIRMÉ aux 4 bords, bbox
              DÉBORDE, aplat modal 211 sur les 5 zones, exit 0 avec le canon g3-fiche-photo-gauche.
  P2 (rouge)  même page avec aplat 212/255 (rend 212, mesuré ; 0.83 rendrait 211 par troncature et
              ne mordrait pas) contre le canon à 211 : exit 1, écart d'un niveau nommé.
  P3 (verte)  page « à la rendre.py » : ZÉRO clip, insert_image exactement dans la fenêtre :
              fenêtre lue par bbox (provenance « bbox »), confirmée, exit 0 avec le canon.
  P4 (rouge)  sommaire déclarant fill (0.9137, 0.9059, 0.8863) (#E9E7E2) contre un canon qui aurait
              recopié la déclaration arrondie (233, 231, 226) : exit 1, l'écart d'un niveau nommé
              (PyMuPDF tronque : 0.9137 rend 232).
  P5 (verte, facultative) rejeu sur le v12 publié (scratchpad de [noeud], sha b8ac8022) pages 2 et 3 avec
              le canon : exit 0. Sautée si le fichier est absent.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile

import pymupdf

# Zéro fenêtre : sous un parent sans console, un enfant console alloue une fenêtre neuve.
_CREATE_NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0

ICI = os.path.dirname(os.path.abspath(__file__))
SONDE = os.path.join(ICI, "sonder_canon_page.py")
CANON = os.path.join(ICI, "canon", "g3-fiche-photo-gauche.json")
V12 = os.path.join(
    "[profil-utilisateur]",
    "[uuid]/scratchpad/v12.pdf")

W, H = 1920.96, 1080.96
FEN = pymupdf.Rect(99, 146.25, 960.75, 933.75)


def pixmap_degrade(w=400, h=300):
    """Dégradé RGB net (jamais la couleur de l'aplat), sans PIL ni numpy."""
    buf = bytearray()
    for y in range(h):
        for x in range(w):
            r = 40 + (160 * x) // max(w - 1, 1)
            g = 60 + (60 * y) // max(h - 1, 1)
            b = 90 + (120 * (x + y)) // max(w + h - 2, 1)
            buf += bytes((r & 255, g & 255, b & 255))
    return pymupdf.Pixmap(pymupdf.csRGB, w, h, bytes(buf), False)


def page_fiche(chemin, fill, clippee=True):
    doc = pymupdf.open()
    page = doc.new_page(width=W, height=H)
    if clippee:
        # Image posée plus grande que la fenêtre (80 pt en x, 60 pt en y), puis clippée par un
        # ordre PDF `re W n` autour de son flux : c'est ce que fait un moteur HTML (cover centré).
        page.insert_image(FEN + (-80, -60, 80, 60), pixmap=pixmap_degrade(), keep_proportion=False)
        xref = page.get_contents()[-1]
        flux = doc.xref_stream(xref)
        y_pdf = H - FEN.y1
        clip = f"q {FEN.x0} {y_pdf:.2f} {FEN.width} {FEN.height} re W n\n".encode()
        doc.update_stream(xref, clip + flux + b"\nQ\n")
    else:
        # Moteur PyMuPDF (rendre.py) : l'image est posée à l'échelle de son rect, bbox = fenêtre.
        page.insert_image(FEN, pixmap=pixmap_degrade(), keep_proportion=False)
    # Aplat SOUS tout le reste (overlay=False : le flux est placé avant ceux qui existent).
    sh = page.new_shape()
    sh.draw_rect(page.rect)
    sh.finish(fill=fill, color=None)
    sh.commit(overlay=False)
    # Capsule au trait et titre à 1069.99 par-dessus (bandeau qui piège la variance par blocs).
    sh = page.new_shape()
    sh.draw_rect(pymupdf.Rect(100.125, 76.125, 250.125, 100.875))
    sh.finish(color=(0x2b / 255, 0x3a / 255, 0x4a / 255), width=0.75, fill=None)
    sh.commit()
    page.insert_text((1069.99, 203.25), "Le Royal Monceau", fontsize=84, fontname="helv",
                     color=(0x1f / 255, 0x2a / 255, 0x36 / 255))
    for i in range(6):
        page.insert_text((1069.99, 283.5 + 26.4 * i), "Corps de fiche, ligne " + str(i + 1),
                         fontsize=20, fontname="helv", color=(0x1f / 255, 0x2a / 255, 0x36 / 255))
    page.insert_text((1786, 994.5), "12", fontsize=20, fontname="helv")
    doc.save(chemin)
    doc.close()


def page_sommaire(chemin, fill):
    doc = pymupdf.open()
    page = doc.new_page(width=W, height=H)
    sh = page.new_shape()
    sh.draw_rect(page.rect)
    sh.finish(fill=fill, color=None)
    sh.commit()
    page.insert_text((100, 176.4), "Sommaire", fontsize=64, fontname="helv")
    for i in range(8):
        page.insert_text((100, 300 + 29.5 * i), "Entrée " + str(i + 1), fontsize=19, fontname="helv")
    doc.save(chemin)
    doc.close()


def jouer(args):
    cmd = [sys.executable, SONDE] + args + ["--json"]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                       creationflags=_CREATE_NO_WINDOW)
    try:
        res = json.loads(p.stdout)
    except json.JSONDecodeError:
        res = {"_stdout": p.stdout, "_stderr": p.stderr}
    return p.returncode, res


def attendre(cond, msg, echecs):
    if not cond:
        echecs.append(msg)
    return cond


def main():
    echecs = []
    with open(CANON, encoding="utf-8") as fh:
        canon = json.load(fh)
    with tempfile.TemporaryDirectory() as tmp:
        # P1
        p1 = os.path.join(tmp, "p1_fiche_clippee_211.pdf")
        page_fiche(p1, fill=(211 / 255,) * 3, clippee=True)
        code, res = jouer([p1, "1", "--canon", CANON])
        fen = res.get("fenetres", [])
        attendre(code == 0, f"P1 : exit {code} attendu 0 ; {res.get('canon') or res.get('_stderr')}", echecs)
        attendre(len(fen) == 1 and fen[0]["provenance"] == "clip", f"P1 : fenêtre clip attendue, obtenu {fen}", echecs)
        attendre(bool(fen) and fen[0]["scissor"] == [99.0, 146.25, 960.75, 933.75], f"P1 : scissor {fen and fen[0]['scissor']}", echecs)
        attendre(bool(fen) and fen[0]["verdict"] == "CONFIRMÉ", f"P1 : fenêtre non confirmée {fen and fen[0].get('confirme')}", echecs)
        deb = [im for im in res.get("images", []) if im.get("deborde_de")]
        attendre(len(deb) == 1, f"P1 : une image DÉBORDE attendue, obtenu {res.get('images')}", echecs)
        ap = res.get("aplat", {})
        attendre(ap.get("modal") == [211, 211, 211] and ap.get("concordant"), f"P1 : aplat {ap}", echecs)
        attendre(all(z["modal"] == [211, 211, 211] for z in ap.get("zones", {}).values()) and len(ap.get("zones", {})) == 5,
                 f"P1 : 5 zones à 211 attendues, obtenu {ap.get('zones')}", echecs)
        print("P1 fiche clippée 211 :", "OK" if code == 0 else "ÉCHEC", "| clip", fen and fen[0]["scissor"],
              fen and fen[0]["verdict"], "| déborde", bool(deb), "| aplat", ap.get("modal"))

        # P2
        p2 = os.path.join(tmp, "p2_fiche_clippee_212.pdf")
        page_fiche(p2, fill=(212 / 255,) * 3, clippee=True)
        code, res = jouer([p2, "1", "--canon", CANON])
        ec = (res.get("canon") or {}).get("ecarts", [])
        attendre(code == 1, f"P2 : exit {code} attendu 1", echecs)
        attendre(res.get("aplat", {}).get("modal") == [212, 212, 212], f"P2 : modal {res.get('aplat', {}).get('modal')} attendu 212", echecs)
        attendre(any("aplat fiche" in e and "212" in e and "211" in e for e in ec), f"P2 : écart d'aplat nommé attendu, obtenu {ec}", echecs)
        print("P2 fiche 212 vs canon 211 :", "OK" if code == 1 else "ÉCHEC", "|", ec)

        # P3
        p3 = os.path.join(tmp, "p3_fiche_sans_clip_211.pdf")
        page_fiche(p3, fill=(211 / 255,) * 3, clippee=False)
        code, res = jouer([p3, "1", "--canon", CANON])
        fen = res.get("fenetres", [])
        attendre(code == 0, f"P3 : exit {code} attendu 0 ; {res.get('canon')}", echecs)
        attendre(res.get("clips") == [], f"P3 : zéro clip attendu, obtenu {res.get('clips')}", echecs)
        attendre(len(fen) == 1 and fen[0]["provenance"] == "bbox" and fen[0]["verdict"] == "CONFIRMÉ",
                 f"P3 : fenêtre bbox confirmée attendue, obtenu {fen}", echecs)
        print("P3 fiche sans clip (bbox) :", "OK" if code == 0 else "ÉCHEC", "| provenance", fen and fen[0]["provenance"],
              fen and fen[0]["verdict"])

        # P4
        p4 = os.path.join(tmp, "p4_sommaire_e9e7e2.pdf")
        page_sommaire(p4, fill=(0.9137, 0.9059, 0.8863))
        canon_faux = dict(canon)
        canon_faux["aplats"] = {"sommaire": {"pixel": [233, 231, 226]}}
        cf = os.path.join(tmp, "canon_declaration_arrondie.json")
        with open(cf, "w", encoding="utf-8") as fh:
            json.dump(canon_faux, fh, ensure_ascii=False)
        code, res = jouer([p4, "1", "--canon", cf, "--genre", "sommaire"])
        ec = (res.get("canon") or {}).get("ecarts", [])
        d = (res.get("aplat") or {}).get("declaration") or {}
        attendre(code == 1, f"P4 : exit {code} attendu 1", echecs)
        attendre(res.get("aplat", {}).get("modal") == [232, 231, 226], f"P4 : modal {res.get('aplat', {}).get('modal')} attendu (232, 231, 226)", echecs)
        attendre(d.get("fill_x255_tronque") == [232, 231, 226] and d.get("fill_x255_arrondi") == [233, 231, 226],
                 f"P4 : troncature/arrondi {d}", echecs)
        attendre(any("aplat sommaire" in e and "233" in e for e in ec), f"P4 : écart d'un niveau nommé attendu, obtenu {ec}", echecs)
        print("P4 sommaire 0.9137 vs canon 233 :", "OK" if code == 1 else "ÉCHEC", "| modal", res.get("aplat", {}).get("modal"), "|", ec)

        # P5 (facultative)
        if os.path.exists(V12):
            for pg, genre in ((2, "sommaire"), (3, "fiche")):
                code, res = jouer([V12, str(pg), "--canon", CANON])
                attendre(code == 0, f"P5 : v12 page {pg} exit {code} attendu 0 ; {res.get('canon')}", echecs)
                print(f"P5 v12 page {pg} ({genre}) :", "OK" if code == 0 else "ÉCHEC", "| aplat", res.get("aplat", {}).get("modal"),
                      "| fenêtre", [f["scissor"] for f in res.get("fenetres", [])])
        else:
            print("P5 v12 : sautée (copie locale absente :", V12, ")")

    if echecs:
        print("\nÉCHECS :")
        for e in echecs:
            print(" -", e)
        return 1
    print("\nBanc sonder_canon_page : toutes les polarités passent.")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    sys.exit(main())
