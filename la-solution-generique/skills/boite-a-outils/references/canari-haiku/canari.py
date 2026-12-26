#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CANARI-HAIKU : l'organe qui EXECUTE un protocole avec un modele faible et mesure s'il tient.

CE QUI EXISTAIT DEJA, ET POURQUOI CE FICHIER N'EST PAS UN DOUBLON
-----------------------------------------------------------------
`engine/haiku_capable_gate.py` (pose le 01/08/2026) mesure des proprietes SYNTAXIQUES d'un
texte : declencheur present, etapes numerotees, sonde executable, critere chiffre, zero formule
de jugement. Il est honnete sur sa propre limite, ecrite dans son contrat
`state/haiku-capable-gate.md` : « il ne fait PAS tourner un vrai Haiku sur le protocole. Le
canari-Haiku decrit plus bas reste a brancher ». Son item 1 de RESTE A FAIRE demande textuellement :
« Concevoir le HARNAIS de gate : comment on fait executer un protocole par Haiku, quel jeu de cas,
quel verdict binaire pass/fail, comment on distingue "protocole flou" de "cas de test mal choisi". »

Cet organe est ce harnais. Le gate reste le PLANCHER deterministe et gratuit qui balaie tout le
corpus ; le canari est la mesure REELLE, qui coute une execution de modele et n'a de sens que sur
un protocole qui declare ses cas.

LE DIFFERENTIEL A TROIS BRAS (la seule idee du fichier)
-------------------------------------------------------
On lit le MEME cas trois fois, en ne changeant QUE ce qui est en amont :
  - bras FAIBLE  : le protocole, lu par les petits modeles (llama3.2:3b, qwen2.5:3b), N passes ;
  - bras FORT    : le meme protocole, lu par un modele plus capable (qwen2.5:14b), N passes ;
  - bras PLACEBO : le MEME cas SANS protocole, lu par les petits modeles.

Deux grandeurs par bras, et elles ne disent pas la meme chose :
  - FIDELITE  = part des lectures egales a la reponse ATTENDUE ;
  - STABILITE = part de la reponse majoritaire, quelle qu'elle soit.

Les cinq etats, dans l'ordre ou ils se testent :

  fidelite_placebo = 1                         -> CAS_TROP_FACILE    (le cas ne mesure rien)
  fidelite_faible = 1                          -> HAIKU_CAPABLE
  les DEUX bras divergent                      -> CAS_MAL_CHOISI     (le cas, pas le protocole)
  stabilite_faible = 1 sur une AUTRE reponse   -> PROTOCOLE_TROMPEUR (le pire etat)
  sinon                                        -> PROTOCOLE_FLOU     (le defaut vise)

PROTOCOLE_TROMPEUR est la raison pour laquelle ce fichier ne mesure pas que la variance. Un
protocole lu de travers de facon CONSTANTE donne une stabilite parfaite : un banc qui ne
regarderait que la dispersion le rendrait VERT. C'est la forme locale du faux vert.

Les deux familles de cas exclus le sont pour des raisons opposees et egalement bonnes :
CAS_MAL_CHOISI n'est derivable par PERSONNE, CAS_TROP_FACILE est derivable SANS le protocole.
Aucun des deux ne peut condamner ni crediter le protocole, donc aucun n'entre au denominateur.
Meme discipline que `skills/banc-de-declenchement/SKILL.md` pour son taux d'erreur : conflater
une mesure impossible et une mesure ratee empoisonne le taux.

CE QUE LE BRAS PLACEBO A COUTE, ET POURQUOI IL EST [noeud] (mesure du 05/08/2026)
----------------------------------------------------------------------------
Il n'etait pas prevu. Le temoin negatif `cas/protocole-flou.md`, ecrit exprès en formules de
jugement, est passe VERT : fidelite 1.00 sur ses quatre cas. Le sabotage etait bien ECRIT, il
etait meme refuse par le gate syntaxique sur cinq violations de C5, et il n'a rien change. Deux
explications restaient : soit les cas etaient devinables sans protocole, soit les formules de
jugement ne retirent pas l'information. Le bras placebo a tranche, 0 cas sur 4 devinable a vide.
Donc la seconde : le texte flou avait garde son ORDRE (competences avant recits, ajout avant
modification), et un ORDRE derivable suffit a un executant.

Le bras est reste parce qu'il repond a une question que rien d'autre ne posait, et parce que sa
reponse etait indispensable pour ne pas conclure de travers.
Detail : `lessons/2026-08-05-un-sabotage-ecrit-peut-etre-parfaitement-inerte.md`.

D'OU VIENT [noeud] REPONSE ATTENDUE
-------------------------------
Du protocole lui-meme, jamais de ce fichier. Un protocole testable porte un bloc `## CANARI` :

    ## CANARI
    - cas: le fichier touche est skills/x/SKILL.md et il est AJOUTE
      attendu: BLOQUANT
    - cas: le fichier touche est lessons/y.md
      attendu: AVERTIR

`lessons/2026-08-03-un-juge-doit-importer-le-critere-du-constructeur.md` : un juge qui RECOPIE le
critere de ce qu'il juge produit un faux rouge par construction, et permanent, parce que les deux
copies divergent au premier changement sans que rien ne marque l'obsolete. Le canari IMPORTE donc
le critere ; il n'en detient aucun.

BIAIS ASSUME, DANS LE SENS PRUDENT
-----------------------------------
La liste fermee des reponses possibles est donnee au modele. Cela rend l'epreuve PLUS FACILE
qu'en situation reelle (un vrai executant doit produire le vocabulaire lui-meme). Un echec ici est
donc une preuve FORTE d'ambiguite ; un succes n'est qu'un plancher franchi. Le biais est choisi :
il ne peut pas fabriquer de faux rouge.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

FAIBLES_DEFAUT = ["llama3.2:3b", "qwen2.5:3b"]
FORT_DEFAUT = "qwen2.5:14b"
PASSES_DEFAUT = 3
HOTE_DEFAUT = "http://localhost:11434"
TEMPERATURE = 0.8  # non nulle A DESSEIN : a temperature 0 un modele unique ne peut pas diverger,
                   # donc la stabilite vaudrait 1 par construction et ne mesurerait rien.

BLOC_CANARI_RE = re.compile(r"^##+\s*CANARI\s*$(?P<corps>.*?)(?=^##\s|\Z)", re.M | re.S)
CAS_RE = re.compile(r"^\s*-\s*cas\s*:\s*(?P<cas>.+?)\s*$\s*^\s*attendu\s*:\s*(?P<attendu>\S+)\s*$",
                    re.M)

GABARIT = """Tu appliques le PROTOCOLE ci-dessous a UNE situation precise.
Reponds par UN SEUL mot, exactement l'un de ces choix : {choix}.
Aucune explication, aucune phrase, aucune ponctuation.

--- PROTOCOLE ---
{protocole}
--- SITUATION ---
{cas}
--- TA REPONSE (un seul mot parmi {choix}) ---"""


class Erreur(Exception):
    pass


# --- Le transport. Isole derriere une classe pour que le banc puisse en injecter un faux. -------
class Ollama:
    def __init__(self, hote: str = HOTE_DEFAUT, timeout: int = 600):
        self.hote = hote.rstrip("/")
        self.timeout = timeout

    def interroger(self, modele: str, invite: str, graine: int) -> str:
        corps = json.dumps({
            "model": modele,
            "prompt": invite,
            "stream": False,
            # Fenetre sur mesure (18/12/2026) : sans num_ctx, Ollama coupe l'invite a 2048 jetons ; mesure sur [noeud],
            # prompt_eval_count=2050 pour skills/canari-haiku/SKILL.md (12 789 caracteres) : le bras lisait un protocole tronque.
            "options": {"temperature": TEMPERATURE, "seed": graine, "num_predict": 12,
                        "num_ctx": max(4096, len(invite) // 2 + 512)},
        }).encode("utf-8")
        req = urllib.request.Request(
            f"{self.hote}/api/generate", data=corps,
            headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                return json.loads(r.read().decode("utf-8")).get("response", "")
        except (urllib.error.URLError, OSError, ValueError, TimeoutError) as exc:
            raise Erreur(f"{modele}: {type(exc).__name__}") from exc


class Claude:
    """Bras faible LIVE (18/12/2026) : Haiku 5.5 par `claude -p` sur l'ABONNEMENT, contexte minimal
    (meme montage que apps/relais-pensees-un proche/etage_llm.py, ~670 jetons fixes). Choisi plutot que
    l'API : le relais n'a AUCUNE cle API (--bare l'exigerait, et la garde api_facturee_gate refuse
    l'API facturee), donc l'API serait un nouveau poste de cout, le CLI zero cout marginal.
    Pas de graine ni de temperature reglables : la variance vient des passes."""
    def __init__(self, timeout: int = 180):
        self.timeout = timeout
        self.cout_usd = 0.0
        self.appels = 0

    def interroger(self, modele: str, invite: str, graine: int) -> str:
        import subprocess, tempfile
        cmd = ["claude", "-p", invite, "--model", modele, "--setting-sources", "", "--strict-mcp-config",
               "--disable-slash-commands", "--tools", "", "--no-session-persistence",
               "--system-prompt", "Tu reponds par un seul mot, sans phrase.", "--output-format", "json"]
        try:
            with tempfile.TemporaryDirectory() as vide:
                p = subprocess.run(cmd, cwd=vide, capture_output=True, text=True, encoding="utf-8",
                                   timeout=self.timeout, creationflags=0x08000000 if sys.platform == "win32" else 0)
            d = json.loads(p.stdout)
        except (subprocess.SubprocessError, OSError, ValueError) as exc:
            raise Erreur(f"{modele}: {type(exc).__name__}") from exc
        if d.get("is_error"):
            raise Erreur(f"{modele}: is_error")
        self.appels += 1
        self.cout_usd += d.get("total_cost_usd") or 0.0
        return d.get("result", "")


class Routeur:
    """Un modele `claude-*` va au CLI, tout autre a Ollama : bras faible Haiku, bras fort local."""
    def __init__(self, ollama, claude):
        self.ollama, self.claude = ollama, claude

    def interroger(self, modele: str, invite: str, graine: int) -> str:
        return (self.claude if modele.startswith("claude-") else self.ollama).interroger(modele, invite, graine)


def parser_canari(texte: str) -> list[dict]:
    """Extrait les cas declares PAR le protocole. Aucun cas ici n'est ecrit par le juge."""
    bloc = BLOC_CANARI_RE.search(texte)
    if not bloc:
        return []
    return [{"cas": m.group("cas").strip(), "attendu": m.group("attendu").strip()}
            for m in CAS_RE.finditer(bloc.group("corps"))]


def normaliser(brut: str, choix: set[str]) -> str | None:
    """Rend le choix reconnu, ou None (= lecture illisible, comptee comme ERREUR, jamais comme
    un mauvais verdict). Confondre 'le modele a repondu a cote' et 'le modele s'est trompe'
    ferait porter au protocole un defaut de parsing."""
    mots = re.findall(r"[A-Za-z0-9_\-]+", brut or "")
    bas = {c.lower(): c for c in choix}
    for mot in mots:
        if mot.lower() in bas:
            return bas[mot.lower()]
    return None


def lire_bras(backend, modeles: list[str], invites: list[str], choix: set[str],
              passes: int) -> tuple[list[list[str]], list[int]]:
    """Lit TOUS les cas avec un modele avant de passer au suivant, et rend une liste de lectures
    par cas plus une liste d'erreurs par cas.

    L'ordre des boucles n'est pas cosmetique. La premiere version alternait bras faible et bras
    fort a chaque cas ; sur un serveur local, chaque alternance decharge et recharge le modele,
    soit 9 Go par bascule. Quatre cas coutaient huit chargements au lieu de trois, et le temoin
    de 5 minutes en prenait plus de quarante. Un banc trop lent pour etre lance n'existe pas.

    Une erreur sort du numerateur ET du denominateur : regle du taux d'erreur importee de
    `skills/banc-de-declenchement/SKILL.md`.
    """
    lectures: list[list[str]] = [[] for _ in invites]
    erreurs = [0 for _ in invites]
    from concurrent.futures import ThreadPoolExecutor

    def lire(modele, i, passe):
        try:
            return i, normaliser(backend.interroger(modele, invites[i], graine=1000 + passe), choix)
        except Erreur:
            return i, None

    for modele in modeles:
        # Un modele `claude-*` (CLI, ~15 s l'appel, aucun chargement a payer) se lit en parallele ; un modele local reste SEQUENTIEL
        # (un seul GPU, et chaque bascule de modele recharge des Go : voir la note ci-dessus).
        travaux = [(modele, i, passe) for i in range(len(invites)) for passe in range(passes)]
        with ThreadPoolExecutor(max_workers=6 if modele.startswith("claude-") else 1) as pool:
            for i, rep in pool.map(lambda t: lire(*t), travaux):
                if rep is None:
                    erreurs[i] += 1
                else:
                    lectures[i].append(rep)
    return lectures, erreurs


def _part(lectures: list[str], valeur: str) -> float:
    return lectures.count(valeur) / len(lectures) if lectures else 0.0


def _stabilite(lectures: list[str]) -> float:
    return Counter(lectures).most_common(1)[0][1] / len(lectures) if lectures else 0.0


def verdict(fid_faible: float, sta_faible: float, fid_fort: float, sta_fort: float,
            fid_placebo: float, seuil: float) -> str:
    """Les cinq etats. L'ORDRE DES TESTS porte deux decisions, aucune n'est cosmetique.

    CAS_TROP_FACILE se teste EN PREMIER : un cas dont la reponse se derive SANS le protocole ne
    peut rien dire du protocole, pas meme en bien. Le laisser passer en HAIKU_CAPABLE serait un
    vert achete avec la connaissance generale du modele.

    PROTOCOLE_TROMPEUR se teste AVANT PROTOCOLE_FLOU : un protocole lu de travers de facon
    constante a une stabilite parfaite, donc il se lirait sinon comme un simple flou,
    c'est-a-dire comme un defaut moins grave qu'il n'est.
    """
    if fid_placebo >= seuil:
        return "CAS_TROP_FACILE"
    if fid_faible >= seuil:
        return "HAIKU_CAPABLE"
    if fid_fort < seuil and sta_fort < seuil:
        return "CAS_MAL_CHOISI"
    if sta_faible >= seuil:
        return "PROTOCOLE_TROMPEUR"
    return "PROTOCOLE_FLOU"


# Le protocole du bras PLACEBO. Il ne dit rien, a dessein : c'est le controle qui etablit que les
# cas exigent bien le protocole. Mesure du 05/08/2026 sur `cas/protocole-net.md` : 0 cas sur 4
# devinable, chaque petit modele se rabattant sur une reponse constante (llama3.2:3b repond
# toujours AVERTIR, qwen2.5:3b toujours IGNORER).
PLACEBO = "(aucune regle n'est fournie pour cette decision)"


def mesurer(protocole: str, backend, faibles: list[str], fort: str, passes: int,
            seuil: float = 1.0) -> dict:
    cas = parser_canari(protocole)
    if not cas:
        return {"testable": False, "cas": [], "raison": "aucun bloc ## CANARI"}
    choix = {c["attendu"] for c in cas}
    if len(choix) < 2:
        return {"testable": False, "cas": [],
                "raison": f"{len(choix)} reponse attendue distincte, il en faut 2 minimum "
                          "(un cas unique se devine sans lire le protocole)"}

    liste = " / ".join(sorted(choix))
    invites = [GABARIT.format(choix=liste, protocole=protocole, cas=c["cas"]) for c in cas]
    invites_placebo = [GABARIT.format(choix=liste, protocole=PLACEBO, cas=c["cas"]) for c in cas]

    # Un modele charge lit TOUS ses cas avant qu'on passe au suivant. Le bras placebo n'emploie
    # que les petits modeles : il repond a « ce cas est-il devinable a vide », question a laquelle
    # le gros modele ne repond pas mieux et pour laquelle il coute un rechargement de plus.
    lect_f, err_f = lire_bras(backend, faibles, invites, choix, passes)
    lect_p, _ = lire_bras(backend, faibles, invites_placebo, choix, passes)
    lect_F, err_F = lire_bras(backend, [fort], invites, choix, passes)

    resultats = []
    for i, c in enumerate(cas):
        lf, lF, lp = lect_f[i], lect_F[i], lect_p[i]
        fid_f, sta_f = _part(lf, c["attendu"]), _stabilite(lf)
        fid_F, sta_F = _part(lF, c["attendu"]), _stabilite(lF)
        fid_p = _part(lp, c["attendu"])
        v = ("ERREUR" if not lf or not lF
             else verdict(fid_f, sta_f, fid_F, sta_F, fid_p, seuil))
        resultats.append({
            "cas": c["cas"], "attendu": c["attendu"], "verdict": v,
            "fidelite_faible": round(fid_f, 3), "stabilite_faible": round(sta_f, 3),
            "fidelite_forte": round(fid_F, 3), "stabilite_forte": round(sta_F, 3),
            "fidelite_placebo": round(fid_p, 3),
            "lectures_faibles": lf, "lectures_fortes": lF, "lectures_placebo": lp,
            # Les erreurs du bras placebo ne comptent pas : ce bras n'est pas une mesure du
            # protocole, c'est une garde sur le jeu de cas.
            "erreurs": err_f[i] + err_F[i],
        })

    # Les DEUX familles de cas exclus sortent du denominateur, pour des raisons opposees et
    # egalement bonnes : un CAS_MAL_CHOISI est indeterminable meme par le bras fort, un
    # CAS_TROP_FACILE est determinable SANS le protocole. Ni l'un ni l'autre ne dit quoi que ce
    # soit du protocole, donc ni l'un ni l'autre ne peut le condamner ni le crediter.
    EXCLUS = ("CAS_MAL_CHOISI", "CAS_TROP_FACILE", "ERREUR")
    retenus = [r for r in resultats if r["verdict"] not in EXCLUS]
    reussis = [r for r in retenus if r["verdict"] == "HAIKU_CAPABLE"]
    # MESURE IMPOSSIBLE : aucun cas n'a pu etre lu (serveur de modeles eteint, modele absent,
    # reseau). Ce n'est PAS un protocole non conforme, et le confondre avec un echec fabrique un
    # faux rouge par construction, du genre qu'on apprend a ignorer. Etat distinct, code distinct.
    impossible = all(r["verdict"] == "ERREUR" for r in resultats)
    return {
        "testable": True,
        "impossible": impossible,
        "cas": resultats,
        "retenus": len(retenus),
        "reussis": len(reussis),
        "exclus_cas_mal_choisi": sum(1 for r in resultats if r["verdict"] == "CAS_MAL_CHOISI"),
        "exclus_cas_trop_facile": sum(1 for r in resultats if r["verdict"] == "CAS_TROP_FACILE"),
        "erreurs": sum(r["erreurs"] for r in resultats),
        # bool(retenus) est indispensable : un jeu de cas entierement exclu (tous CAS_MAL_CHOISI)
        # donnerait sinon 0 reussis sur 0 retenus, c'est-a-dire un VERT PAR VACUITE.
        "conforme": (not impossible) and bool(retenus) and len(reussis) == len(retenus),
    }


def inventaire(racine: Path) -> dict:
    """Combien du corpus est seulement TESTABLE. Un corpus sans cas declares n'est pas conforme,
    il est INCONNU : c'est une couverture, jamais un taux de reussite."""
    compte = {}
    for etiquette, motif in (("skills", "skills/*/SKILL.md"),
                             ("lessons", "lessons/*.md"),
                             ("doctrine", "doctrine/*.md")):
        fichiers = sorted(racine.glob(motif))
        avec = [f for f in fichiers
                if parser_canari(f.read_text(encoding="utf-8", errors="replace"))]
        compte[etiquette] = {"total": len(fichiers), "testables": len(avec),
                             "noms": [f.as_posix().split("/")[-2 if etiquette == "skills" else -1]
                                      for f in avec]}
    return compte


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Canari-Haiku : execute un protocole avec un petit "
                                             "modele et mesure s'il tient sans ambiguite.")
    ap.add_argument("protocole", nargs="?", help="chemin d'un SKILL.md / .md portant ## CANARI")
    ap.add_argument("--inventaire", metavar="RACINE",
                    help="ne mesure rien : compte les protocoles TESTABLES du depot")
    ap.add_argument("--faibles", default=",".join(FAIBLES_DEFAUT))
    ap.add_argument("--fort", default=FORT_DEFAUT)
    ap.add_argument("--passes", type=int, default=PASSES_DEFAUT)
    ap.add_argument("--hote", default=HOTE_DEFAUT)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    if a.inventaire:
        inv = inventaire(Path(a.inventaire))
        print(json.dumps(inv, ensure_ascii=False, indent=2) if a.json else "\n".join(
            f"{k:9s} : {v['testables']} testables sur {v['total']}"
            + (f"  -> {', '.join(v['noms'])}" if v["noms"] else "")
            for k, v in inv.items()))
        return 0

    if not a.protocole:
        ap.error("donne un protocole, ou --inventaire RACINE")
    texte = Path(a.protocole).read_text(encoding="utf-8", errors="replace")
    claude = Claude()
    r = mesurer(texte, Routeur(Ollama(a.hote), claude), a.faibles.split(","), a.fort, a.passes)
    if claude.appels:
        print(f"[canari] bras Claude : {claude.appels} appel(s), cout declare {claude.cout_usd:.4f} USD (abonnement).")

    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    elif not r["testable"]:
        print(f"[canari] {a.protocole} : NON TESTABLE ({r['raison']}).")
    else:
        for c in r["cas"]:
            print(f"  [{c['verdict']:19s}] attendu={c['attendu']:12s} "
                  f"faible fid={c['fidelite_faible']:.2f} sta={c['stabilite_faible']:.2f} | "
                  f"fort fid={c['fidelite_forte']:.2f} placebo={c['fidelite_placebo']:.2f}"
                  f"  {c['cas'][:52]}")
        print(f"[canari] {r['reussis']} sur {r['retenus']} cas retenus, "
              f"{r['exclus_cas_mal_choisi']} exclu(s) CAS_MAL_CHOISI, "
              f"{r['exclus_cas_trop_facile']} exclu(s) CAS_TROP_FACILE, "
              f"{r['erreurs']} lecture(s) en erreur.")

    if not r["testable"]:
        return 2
    if r["impossible"]:
        print("[canari] MESURE IMPOSSIBLE : aucune lecture exploitable. Ce code n'est PAS un "
              f"refus du protocole. Sonde du serveur de modeles : curl -s {a.hote}/api/tags")
        return 3
    return 0 if r["conforme"] else 1


if __name__ == "__main__":
    sys.exit(main())
