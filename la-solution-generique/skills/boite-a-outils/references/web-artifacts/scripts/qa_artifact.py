# -*- coding: utf-8 -*-
"""qa_artifact.py - QA OBLIGATOIRE d'un artefact web (greffe B6).

Equivalent web de la QA rastérisation de fabrique-de-document (section 6) : aucun
artefact ne sort sans cette passe. Un artefact PDF se prouve par rastérisation ;
un artefact web se prouve par OUVRABILITE + AUTONOMIE. Cette QA mesure, ne juge pas
a l'oeil (esprit verrou-de-coherence : on MESURE).

Controles (echec BRUYANT, nomme le defaut) :
  1. AUTONOMIE      : un seul fichier .html, aucun import/lien LOCAL (src/href relatif
                      ou file:// ou ./), donc portable d'un double-clic. Les CDN https sont OK.
  2. STRUCTURE      : doctype + <html> + <head> + <body> + #root presents.
  3. THEME APPLIQUE : un bloc :root {...} avec au moins --bg / --accent / --text (mecanique theme-factory).
  4. INTERACTIF     : du JS present (script type text/babel ou module), un point de montage React.
  5. ENCODAGE       : meta charset utf-8, aucun caractere de remplacement U+FFFD.
  6. RENDU (best-effort) : si Playwright est installe, ouvrir l'artefact dans un
                      navigateur headless, attendre le rendu React, capturer une
                      capture + verifier que #root a du contenu et zero erreur console.
                      Absent -> on le DIT, on ne bloque pas (la preuve structurelle tient).
  7. GRAPHIQUE      : si l'artefact dessine un graphique, aucun trait en pointilles : chaque serie
                      (seuil compris) a sa couleur pleine (ordre 13/12/2026).

Usage :
    py -3 qa_artifact.py chemin.html [--shot capture.png]
    py -3 qa_artifact.py fichier.(html|js|svg|py) --graphique-seul   (controle 7 seul, tout fichier qui dessine)

Code de sortie : 0 si tout passe (rendu optionnel inclus si dispo), 1 si un controle
structurel echoue. Le rendu absent n'echoue PAS (fail-soft), il est signale.
"""
import argparse
import os
import re
import sys

OK = "[OK]"
KO = "[ECHEC]"
NOTE = "[NOTE]"


def lire(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


def controle_autonomie(html, path):
    """Aucun import LOCAL : pas de src/href relatif ou file://. CDN https tolere."""
    fails = []
    # src= ou href= pointant vers du local (pas http(s):, pas data:, pas #ancre)
    for m in re.finditer(r'(?:src|href)\s*=\s*["\']([^"\']+)["\']', html, re.I):
        url = m.group(1).strip()
        if url.startswith(("http://", "https://", "data:", "#", "mailto:")):
            continue
        if url.startswith("./") or url.startswith("../") or url.startswith("file:") \
           or (not url.startswith("/") and "//" not in url):
            fails.append(url)
    return fails


def controle(path, html):
    res = []  # (ok_bool, ligne)

    # Detection du moteur : vanilla (zero CDN) vs react (CDN).
    cdn = re.findall(r'(?:src|href)\s*=\s*["\'](https?://[^"\']+)["\']', html, re.I)
    engine = "react" if cdn else "vanilla"

    # 1. Autonomie
    locaux = controle_autonomie(html, path)
    if locaux:
        res.append((False, "%s Autonomie : %d reference(s) LOCALE(s) -> non portable : %s"
                    % (KO, len(locaux), ", ".join(locaux[:5]))))
    elif engine == "vanilla":
        res.append((True, "%s Autonomie : moteur VANILLA, zero CDN, zero import local -> ouvrable HORS LIGNE" % OK))
    else:
        res.append((True, "%s Autonomie : moteur REACT, %d CDN https (reseau requis a l'ouverture), zero import local" % (OK, len(cdn))))

    # 2. Structure
    manquants = [tag for tag, pat in [
        ("<!doctype>", r"<!doctype html>"),
        ("<html>", r"<html"),
        ("<head>", r"<head"),
        ("<body>", r"<body"),
        ("#root", r'id\s*=\s*["\']root["\']'),
    ] if not re.search(pat, html, re.I)]
    if manquants:
        res.append((False, "%s Structure : elements manquants : %s" % (KO, ", ".join(manquants))))
    else:
        res.append((True, "%s Structure : doctype + html/head/body + #root presents" % OK))

    # 3. Theme applique
    root_block = re.search(r":root\s*\{([^}]*)\}", html, re.S)
    if root_block and all(v in root_block.group(1) for v in ("--bg", "--accent", "--text")):
        nb = len(re.findall(r"--[\w-]+\s*:", root_block.group(1)))
        res.append((True, "%s Theme : bloc :root avec %d variables (--bg/--accent/--text presents)" % (OK, nb)))
    else:
        res.append((False, "%s Theme : bloc :root incomplet ou absent (theme-factory non applique)" % KO))

    # 4. Interactif : un point de montage qui ecrit dans #root (vanilla ou React).
    has_mount = bool(re.search(r"getElementById\(\s*['\"]root['\"]\s*\)", html)) \
        or bool(re.search(r"ReactDOM|createRoot", html))
    has_script = bool(re.search(r"<script", html, re.I))
    if has_mount and has_script:
        moteur = "React (CDN)" if engine == "react" else "JS pur (vanilla)"
        res.append((True, "%s Interactif : montage dans #root present (moteur %s)" % (OK, moteur)))
    else:
        res.append((False, "%s Interactif : aucun script qui peuple #root detecte" % KO))

    # 5. Encodage
    has_charset = bool(re.search(r'charset\s*=\s*["\']?utf-8', html, re.I))
    has_repl = "�" in html
    if has_charset and not has_repl:
        res.append((True, "%s Encodage : meta utf-8, aucun caractere de remplacement" % OK))
    else:
        prob = []
        if not has_charset:
            prob.append("meta charset utf-8 absent")
        if has_repl:
            prob.append("caractere U+FFFD present")
        res.append((False, "%s Encodage : %s" % (KO, " ; ".join(prob))))

    # 7. Graphiques : une couleur pleine par serie, jamais de pointilles (ordre 13/12/2026)
    pointilles = series_pointillees(html) if dessine_un_graphique(html) else []
    if not dessine_un_graphique(html):
        res.append((True, "%s Graphique : pas de graphique detecte" % OK))
    elif pointilles:
        res.append((False, "%s Graphique : trait en pointilles (%s) -> chaque serie, seuil compris, prend sa couleur "
                    "distincte en trait plein, la legende reprend les memes couleurs" % (KO, ", ".join(pointilles))))
    else:
        res.append((True, "%s Graphique : aucun trait en pointilles" % OK))

    return res


GRAPHIQUE_RE = re.compile(r"\bd3\.|new Chart\(|echarts|Plotly|vega|recharts|highcharts|<polyline|radar|"
                          r"\baxis(?:Bottom|Left|Right|Top)\b|data-draw=|matplotlib|\bplt\.", re.I)


def dessine_un_graphique(texte):
    return bool(GRAPHIQUE_RE.search(texte))


# Marqueurs de trait en pointilles, par bibliotheque (SVG/CSS/d3, Chart.js, canvas, Highcharts/ECharts,
# Plotly, matplotlib). ponytail: detection textuelle ; un pointille calcule a l'execution lui echappe,
# le regard sur la capture reste le dernier juge.
_NUL = r"""(?!\s*["']?\s*(?:none|0\b|null|\[\s*\]|solid))"""
POINTILLES_RE = re.compile(
    r"""(?:stroke-dasharray|strokeDasharray|strokeDash\b|borderDash|setLineDash|dashStyle|\bdashes)\s*["']?\s*[:=,(]""" + _NUL + "|"
    r"""["']?(?:dash|type)["']?\s*[:=]\s*["'](?:dot|dash|longdash|dashdot|dashed|dotted)|"""
    r"""\blinestyles?\s*=\s*(?:["'](?:--|:|-\.|dashed|dotted)["']|\()|\bls\s*=\s*["'](?:--|:|-\.)["']|"""
    r"""\bplt\.plot\([^)]*["'][a-z]?(?:--|:|-\.)["']""", re.I)


def series_pointillees(texte):
    """Marqueurs de pointilles trouves (distincts, dans l'ordre), vide si aucun."""
    return list(dict.fromkeys(m.group(0) for m in POINTILLES_RE.finditer(texte)))


def rendu_best_effort(path, shot):
    """Rendu headless si Playwright dispo. Fail-soft : absent = NOTE, pas un echec."""
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        return None, "%s Rendu : Playwright absent -> rendu non verifie (preuve structurelle tient). " \
                      "Pour l'activer : py -3 -m pip install playwright && py -3 -m playwright install chromium" % NOTE
    url = "file:///" + os.path.abspath(path).replace("\\", "/")
    erreurs = []
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page()
            pg.on("console", lambda m: erreurs.append(m.text) if m.type == "error" else None)
            pg.goto(url, wait_until="networkidle", timeout=20000)
            pg.wait_for_timeout(800)  # laisser Babel + React monter
            inner = pg.eval_on_selector("#root", "el => el.innerHTML.trim().length")
            if shot:
                pg.screenshot(path=shot, full_page=True)
            b.close()
        if inner and inner > 0 and not erreurs:
            extra = (" -> capture %s" % shot) if shot else ""
            return True, "%s Rendu : #root peuple (%d caracteres), zero erreur console%s" % (OK, inner, extra)
        if erreurs:
            return False, "%s Rendu : %d erreur(s) console : %s" % (KO, len(erreurs), " | ".join(erreurs[:3]))
        return False, "%s Rendu : #root vide apres montage (React n'a rien rendu)" % KO
    except Exception as e:
        return None, "%s Rendu : echec du harnais headless (%s) -> non bloquant" % (NOTE, e)


def main():
    ap = argparse.ArgumentParser(description="QA obligatoire d'un artefact web (greffe B6).")
    ap.add_argument("artefact")
    ap.add_argument("--shot", default=None, help="chemin de capture si Playwright dispo")
    ap.add_argument("--graphique-seul", action="store_true",
                    help="seul le controle 7 (pointilles), sur tout fichier qui dessine un graphique (html, js, svg, py)")
    args = ap.parse_args()

    if not os.path.isfile(args.artefact):
        print("%s Fichier introuvable : %s" % (KO, args.artefact), file=sys.stderr)
        return 1
    if args.graphique_seul:
        p = series_pointillees(lire(args.artefact))
        print(("%s Graphique : pointilles %s" % (KO, ", ".join(p))) if p else "%s Graphique : aucun trait en pointilles" % OK)
        return 1 if p else 0

    html = lire(args.artefact)
    print("== QA artefact web : %s (%d octets) ==" % (args.artefact, len(html)))
    res = controle(args.artefact, html)
    for ok, ligne in res:
        print("  " + ligne)

    rendu_ok, rendu_ligne = rendu_best_effort(args.artefact, args.shot)
    print("  " + rendu_ligne)

    struct_ok = all(ok for ok, _ in res)
    # Le rendu n'echoue QUE s'il est explicitement False (erreur reelle), pas None (absent).
    rendu_fail = rendu_ok is False
    if struct_ok and not rendu_fail:
        print("== VERDICT : OUVRABLE ET CONFORME ==")
        return 0
    print("== VERDICT : DEFAUT(S) -> ne pas livrer en l'etat ==")
    return 1


if __name__ == "__main__":
    sys.exit(main())
