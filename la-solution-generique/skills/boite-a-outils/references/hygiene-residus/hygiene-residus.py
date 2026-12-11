#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hygiene-residus.py -- le balayeur VERSIONNE promis par skills/hygiene-residus (07/10/2026).

POURQUOI : le SKILL promettait un balayage periodique des residus que Claude laisse derriere lui ;
il n'existait qu'un squelette « genere a l'execution », aucune tache, sur aucun noeud (sonde du
07/10 : [noeud] %TEMP%\\claude 878 Mo dont 842 fichiers de plus de 30 j, [racine-locale] 39/40 vieux,
15 spawn-*.cmd jamais nettoyes dans [racine-locale]).

CE QU'IL BALAIE (provenance Claude PAR EMPLACEMENT : ce sont des dossiers de travail des organes) :
  scratchpad-claude   %TEMP%\\claude\\<projet>\\<session>  dont RIEN n'a bouge depuis 14 j
  temp-claude         tout autre element de %TEMP%\\claude immobile depuis 30 j
  spawn               [racine-locale]                 immobile depuis 30 j
  logs-cmd-orphelin   [racine-locale] (+ ses .out/.err/.journal) de plus de 30 j, cite par AUCUNE
                      tache planifiee (ce sont les lanceurs spawn-*.cmd des taches [ecosysteme]-*)
  logs-rotation       tout autre fichier sous [racine-locale] de plus de 60 j, HORS reserves
RESERVES DE LOGS (07/10) : un dossier de logs\\ dont le NOM dit reserve (taches-retirees, qui garde
l'export XML des taches desinscrites ; sauvegarde-*, backup, archive, quarantaine, retire, reserve)
n'est pas un log : la rotation n'y descend JAMAIS, a aucune profondeur (exclusion explicite). Idem
pour logs\\hygiene (les rapports de cet outil) et pour tout DEPOT GIT (dossier contenant .git, clones
sous integration-short) : saute en bloc, jamais tourne fichier par fichier (clone casse sinon).
L'age d'un DOSSIER est celui de son fichier le plus RECENT : une session vivante n'est jamais prise.
PROTEGE-TACHE (07/10, mesure [noeud] : 13 taches Ready pointaient sur des fichiers de logs\\ et spawn\\) :
tout chemin cite par l'action d'une tache planifiee (Command, Arguments, WorkingDirectory, lus par
`schtasks /query /xml ONE`), ou par le TEXTE d'un fichier ainsi cite (un niveau : spawn-crv.cmd lit
logs\\mandat-crv-organes.md), ne bouge pas, ni son groupe .cmd. Taches illisibles = les familles de
spawn\\ et logs\\ sont REFUSEES (critere non mesurable = refus) ; %TEMP%\\claude seul est balaye.

CE QU'IL NE FAIT JAMAIS : supprimer dans la passe. Tout part en RESERVE DATEE
[racine-locale]<AAAA-MM-JJ>\\<famille>\\<chemin relatif>, avec manifeste.jsonl ;
--annuler <manifeste> remet chaque element a sa source exacte. La PURGE est un geste SEPARE et
EXPLICITE (--purger) : elle ne vise que les reserves datees de plus de 90 j (hygiene ET bureau,
cette derniere alimentee par skills/[competence-privee]), RELIT leurs manifestes (manifeste.jsonl,
*-manifest.csv colonne Destination) et ne supprime que les destinations LISTEES sous la reserve ;
un element non liste est rapporte, jamais supprime, et la reserve est alors gardee.
La tache hebdomadaire ne passe JAMAIS --purger : la purge reste soumise aux deux conditions des
pleins pouvoirs (reserve relue + notification nominative), que le pilote remplit a la main.

MODES : --a-blanc (DEFAUT, ne touche rien), --appliquer (deplace), --purger (avec --appliquer).
Rapport JSON sur stdout ; avec --appliquer, aussi dans [racine-locale]<date>.json
(juger la tache sur CET artefact date, jamais sur LastTaskResult qui rend 0 sous conhost).

SILENCE : un seul sous-processus (schtasks, CREATE_NO_WINDOW) ; priorite BELOW_NORMAL au demarrage.
Usage : python hygiene-residus.py [--a-blanc|--appliquer [--purger]] | --annuler M | --selftest
"""
import argparse
import csv
import datetime as dt
import html
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

for _f in (sys.stdout, sys.stderr):
    try:
        _f.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError, OSError):
        pass

RACINES = {
    "temp_claude": pathlib.Path(os.environ.get("TEMP") or tempfile.gettempdir()) / "claude",
    "spawn": pathlib.Path(r"[racine-locale]"),
    "logs": pathlib.Path(r"[racine-locale]"),
}
RESERVE = pathlib.Path(r"[racine-locale]")
RAPPORTS = pathlib.Path(r"[racine-locale]")
J_SCRATCH, J_TEMP, J_SPAWN, J_CMD, J_LOGS, J_PURGE = 14, 30, 30, 30, 60, 90
UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$", re.I)
JOUR = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# Dossiers de RESERVE sous logs\ : jamais rotes. Nom explicite, puis motif (fail-closed : un nom qui
# ressemble a une reserve est garde ; un faux positif ne coute qu'un vieux log qui reste).
# "hygiene" : les rapports de CET outil (RAPPORTS), seule trace en place de ce qui est parti en reserve ;
# le motif ne l'attrape pas, le nom si.
RESERVES_LOGS = {"taches-retirees", "hygiene"}
RESERVE_LOG = re.compile(r"retir|r[eé]serv|sauvegard|backup|archiv|quarantain", re.I)
META = re.compile(r"^(manifeste\.jsonl|.*-manifest\.csv|.*-ANNULER\.ps1)$", re.I)
CITE = re.compile(r"[a-z]:\\[ecosysteme]\\(?:logs|spawn)\\[^\"'<>|\r\n]*?\.(?:cmd|bat|ps1|py|txt|md)\b")


def chemins_des_taches():
    """Texte (minuscules) des actions de TOUTES les taches visibles + texte des fichiers qu'elles citent.
    None si la lecture echoue : l'appelant refuse alors spawn et logs (critere non mesurable = refus)."""
    try:
        r = subprocess.run(["schtasks", "/query", "/xml", "ONE"], capture_output=True, timeout=120,
                           creationflags=0x08000000 | 0x4000)      # CREATE_NO_WINDOW | BELOW_NORMAL
    except (OSError, subprocess.SubprocessError):
        return None
    xml = r.stdout.decode("utf-8", "replace") if r.returncode == 0 else ""
    if "<Task" not in xml:
        return None
    morceaux = [os.path.expandvars(html.unescape(m.group(2))) for m in
                re.finditer(r"<(Command|Arguments|WorkingDirectory)>(.*?)</\1>", xml, re.S)]
    return etendre_cites(" ".join(morceaux).lower())


def etendre_cites(texte):
    """Ajoute le texte des fichiers de logs et spawn cites (UN niveau, < 1 Mo) : spawn-crv.cmd lit
    logs/mandat-crv-organes.md, spawn-marketplace.ps1 lit spawn/prompt-marketplace.txt."""
    plus = []
    for m in CITE.finditer(texte):
        try:
            p = pathlib.Path(m.group(0))
            if p.is_file() and p.stat().st_size < 1 << 20:
                plus.append(p.read_text(encoding="utf-8", errors="replace").lower())
        except OSError:
            pass
    return texte + " " + " ".join(plus)


def basse_priorite():
    if sys.platform == "win32":
        try:
            import ctypes
            k = ctypes.windll.kernel32
            k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)   # BELOW_NORMAL_PRIORITY_CLASS
        except Exception:
            pass


def plus_recent(p):
    """mtime du fichier, ou du fichier le plus RECENT d'un dossier (dossier vide : le sien)."""
    try:
        m = p.stat().st_mtime
    except OSError:
        return time.time()                       # illisible = traite comme vivant
    if p.is_dir():
        # Les FICHIERS seuls datent l'activite : le mtime d'un dossier bouge des qu'on y liste/cree.
        fichiers = None
        for d, _sd, fs in os.walk(p):
            for f in fs:
                try:
                    t = os.stat(os.path.join(d, f)).st_mtime
                except OSError:
                    return time.time()
                fichiers = t if fichiers is None else max(fichiers, t)
        if fichiers is not None:
            return fichiers
    return m


def unites(r):
    """(famille, chemin, racine, age_min_jours) de chaque unite candidate."""
    out = []
    tc = r["temp_claude"]
    if tc.is_dir():
        for e in tc.iterdir():
            if e.is_dir() and e.name.startswith("C--"):          # dossier projet : un sous-dossier par session
                for s in e.iterdir():
                    if UUID.match(s.name):
                        out.append(("scratchpad-claude", s, tc, J_SCRATCH))
                    else:
                        out.append(("temp-claude", s, tc, J_TEMP))
            else:
                out.append(("temp-claude", e, tc, J_TEMP))
    if r["spawn"].is_dir():
        out += [("spawn", e, r["spawn"], J_SPAWN) for e in r["spawn"].iterdir()]
    lg = r["logs"]
    if lg.is_dir():
        pris = set()
        for c in lg.glob("*.cmd"):
            for f in [c] + [x for x in lg.glob(c.stem + ".*") if x != c and x.is_file()]:
                pris.add(f)
                out.append(("logs-cmd-orphelin", f, lg, J_CMD, c))      # le groupe suit son .cmd
        for d, sd, fs in os.walk(lg):
            if os.path.exists(os.path.join(d, ".git")):         # depot git (clone sous logs) : saute EN BLOC,
                sd[:] = []                                       # jamais fichier par fichier (objets vieux,
                continue                                         # index/HEAD recents = clone casse)
            sd[:] = [x for x in sd if x.lower() not in RESERVES_LOGS and not RESERVE_LOG.search(x)]
            for f in fs:
                p = pathlib.Path(d) / f
                if p not in pris:
                    out.append(("logs-rotation", p, lg, J_LOGS))
    return out


def planifier(r, maintenant, cites):
    """(plan, proteges). cites = chemins_des_taches() ; None = taches illisibles -> spawn et logs refuses."""
    plan, proteges = [], []
    for u in unites(r):
        fam, p, rac, j = u[:4]
        if maintenant - plus_recent(p) <= j * 86400:
            continue
        if rac != r["temp_claude"]:
            if cites is None:
                proteges.append(("refus-taches-illisibles", p, rac))
                continue
            if str(u[4] if len(u) > 4 else p).lower() in cites:
                proteges.append(("protege-tache", p, rac))
                continue
        plan.append((fam, p, rac))
    return plan, proteges


def taille(p):
    if p.is_file():
        return p.stat().st_size
    return sum(os.path.getsize(os.path.join(d, f)) for d, _s, fs in os.walk(p) for f in fs
               if os.path.exists(os.path.join(d, f)))


def libre(dest):
    if not dest.exists():
        return dest
    i = 2
    while True:
        c = dest.with_name("%s (%d)%s" % (dest.stem, i, dest.suffix))
        if not c.exists():
            return c
        i += 1


def appliquer(plan, reserve_jour):
    """Deplace chaque unite en reserve, UNE PAR UNE, manifeste ecrit au fil de l'eau."""
    manifeste = reserve_jour / "manifeste.jsonl"
    faits, erreurs = [], []
    for fam, p, rac in plan:
        dest = libre(reserve_jour / fam / p.relative_to(rac))
        try:
            octets = taille(p)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(p), str(dest))
        except OSError as e:
            erreurs.append({"source": str(p), "erreur": "%s: %s" % (type(e).__name__, e)})
            continue
        ligne = {"source": str(p), "destination": str(dest), "famille": fam, "octets": octets,
                 "ts": dt.datetime.now().isoformat(timespec="seconds")}
        with open(manifeste, "a", encoding="utf-8") as f:
            f.write(json.dumps(ligne, ensure_ascii=False) + "\n")
        faits.append(ligne)
    return faits, erreurs, manifeste


def annuler(manifeste):
    n = 0
    for l in pathlib.Path(manifeste).read_text(encoding="utf-8").splitlines():
        if not l.strip():
            continue
        x = json.loads(l)
        src, dst = pathlib.Path(x["source"]), pathlib.Path(x["destination"])
        if dst.exists() and not src.exists():
            src.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(dst), str(src))
            n += 1
    return n


def candidats_purge(reserve, aujourdhui):
    """Reserves datees (hygiene, bureau) de plus de J_PURGE jours, jugees sur le NOM du dossier."""
    out = []
    for sorte in ("hygiene", "bureau"):
        base = reserve / sorte
        if not base.is_dir():
            continue
        for d in base.iterdir():
            if d.is_dir() and JOUR.match(d.name):
                age = (aujourdhui - dt.date.fromisoformat(d.name)).days
                if age > J_PURGE:
                    out.append((d, age))
    return out


def destinations(d):
    """Destinations listees par les manifestes de la reserve d (jsonl hygiene, CSV bureau)."""
    out = []
    for m in d.glob("manifeste.jsonl"):
        for l in m.read_text(encoding="utf-8", errors="replace").splitlines():
            if l.strip():
                out.append(json.loads(l)["destination"])
    for m in d.glob("*-manifest.csv"):
        with open(m, encoding="utf-8-sig", newline="") as fh:
            out += [x["Destination"] for x in csv.DictReader(fh) if x.get("Destination")]
    return out


def purger(cands):
    faits = []
    for d, age in cands:
        # La reserve est RELUE avant l'acte : on ne supprime QUE ce que ses manifestes listent SOUS d.
        try:
            listees = destinations(d)
        except (OSError, ValueError, KeyError) as e:
            faits.append({"reserve": str(d), "purge": False, "motif": "manifeste illisible: %s" % e})
            continue
        if not listees:
            faits.append({"reserve": str(d), "purge": False, "motif": "manifeste absent ou vide"})
            continue
        racine = os.path.normcase(os.path.abspath(d)) + os.sep
        supprimes = 0
        for x in listees:
            q = pathlib.Path(x)
            if not os.path.normcase(os.path.abspath(q)).startswith(racine) or not q.exists():
                continue                         # hors reserve (rangement de l'humain) ou deja remis
            if q.is_dir():
                shutil.rmtree(q)
            else:
                q.unlink()
            supprimes += 1
        for sd, _s, _f in sorted(os.walk(d), key=lambda w: -len(w[0])):
            if os.path.abspath(sd) != os.path.abspath(d):
                try:
                    os.rmdir(sd)                 # dossiers VIDES seulement
                except OSError:
                    pass
        restes = [str(q) for q in d.rglob("*") if q.is_file() and not (q.parent == d and META.match(q.name))]
        if restes:
            faits.append({"reserve": str(d), "purge": False, "supprimes": supprimes,
                          "motif": "elements NON listes, gardes", "restes": restes[:20]})
            continue
        shutil.rmtree(d)                         # il ne reste que manifestes et ANNULER
        faits.append({"reserve": str(d), "purge": True, "supprimes": supprimes, "age_j": age})
    return faits


def resumer(plan):
    fams = {}
    for fam, p, _r in plan:
        f = fams.setdefault(fam, {"unites": 0, "octets": 0, "exemples": []})
        f["unites"] += 1
        try:
            f["octets"] += taille(p)
        except OSError:
            pass
        if len(f["exemples"]) < 5:
            f["exemples"].append(str(p))
    return fams


def selftest():
    ok = []
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        r = {"temp_claude": t / "tc", "spawn": t / "spawn", "logs": t / "logs"}
        vieux = time.time() - 40 * 86400
        moyen = time.time() - 20 * 86400
        ancien = time.time() - 70 * 86400

        def f(rel, age):
            p = t / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("x", encoding="utf-8")
            os.utime(p, (age, age))
            return p
        sid_mort = "[uuid]"
        sid_vif = "[uuid]"
        f("tc/C--repo/%s/scratchpad/a.txt" % sid_mort, moyen)        # 20 j > 14 : session morte
        f("tc/C--repo/%s/scratchpad/a.txt" % sid_vif, vieux)
        f("tc/C--repo/%s/scratchpad/b.txt" % sid_vif, time.time())   # un fichier frais : VIVANTE
        f("tc/bac-bureau/x.txt", moyen)                               # 20 j < 30 : reste
        f("tc/vieux.log", vieux)
        f("spawn/s.py", vieux)
        f("logs/spawn-a.cmd", vieux)
        f("logs/spawn-a.out.txt", vieux)
        tache = f("logs/spawn-tache.cmd", vieux)                       # vieux MAIS lanceur d'une tache
        f("logs/spawn-tache.out.txt", vieux)
        f("logs/recent.cmd", time.time())
        f("logs/sous/r.log", ancien)
        f("logs/sous/r2.log", vieux)                                  # 40 j < 60 : reste
        f("logs/taches-retirees/[ecosysteme]-GuetProche.xml", ancien)       # RESERVE : jamais rotee
        f("logs/sous/sauvegarde-cache-index-2026/i.json", ancien)     # reserve, a toute profondeur
        f("logs/Hygiene/2026-01-01.json", ancien)                     # reserve par NOM seul (hors motif)
        f("logs/integration/clone/.git/objects/ab/cd", ancien)        # depot git : saute en bloc
        f("logs/integration/clone/LISEZMOI.md", ancien)
        cites = ('conhost.exe --headless "cmd.exe" /c "%s"' % tache).lower()
        plan, prot = planifier(r, time.time(), cites)
        noms = {(fam, p.relative_to(t).as_posix()) for fam, p, _ in plan}
        attendu = {
            ("scratchpad-claude", "tc/C--repo/%s" % sid_mort),
            ("temp-claude", "tc/vieux.log"),
            ("spawn", "spawn/s.py"),
            ("logs-cmd-orphelin", "logs/spawn-a.cmd"),
            ("logs-cmd-orphelin", "logs/spawn-a.out.txt"),
            ("logs-rotation", "logs/sous/r.log"),
        }
        ok.append(("plan exact (14 j / 30 j / 60 j, session vivante epargnee)", noms == attendu))
        ok.append(("reserves de logs (taches-retirees, sauvegarde-*) jamais rotees",
                   not any("taches-retirees" in p.as_posix() or "sauvegarde-" in p.as_posix()
                           for _f, p, _r in plan)))
        ok.append(("reserve par nom seul (RESERVES_LOGS, hors motif) jamais rotee",
                   not RESERVE_LOG.search("hygiene")
                   and not any("/Hygiene/" in p.as_posix() for _f, p, _r in plan)))
        ok.append(("depot git sous logs (.git) saute en bloc, jamais descendu",
                   not any("/clone/" in p.as_posix() for _f, p, _r in plan)))
        if noms != attendu:
            print("  en trop :", sorted(noms - attendu), "\n  manquant :", sorted(attendu - noms))
        ok.append((".cmd cite par une tache (et son groupe) protege",
                   sorted(p.name for fam, p, _ in prot if fam == "protege-tache")
                   == ["spawn-tache.cmd", "spawn-tache.out.txt"]))
        sans, _p = planifier(r, time.time(), None)
        ok.append(("taches illisibles : spawn et logs refuses",
                   {fam for fam, _q, _r in sans} == {"scratchpad-claude", "temp-claude"}))
        rj = t / "reserve" / "hygiene" / "2026-01-01"
        faits, err, man = appliquer(plan, rj)
        ok.append(("tout deplace en reserve, rien supprime",
                   len(faits) == 6 and not err and all(pathlib.Path(x["destination"]).exists() for x in faits)))
        ok.append(("source videe", not (t / "spawn/s.py").exists()))
        ok.append(("ANNULER remet les 6", annuler(man) == 6 and (t / "spawn/s.py").exists()
                   and (t / "tc/C--repo" / sid_mort / "scratchpad/a.txt").exists()))
        # Purge : seules les destinations LISTEES sous la reserve partent ; un ajout a la main reste.
        rb = t / "reserve" / "bureau"
        dehors = f("Documents/Rangement du Bureau/2025-01-01/Notes-Projet/a-l'humain.md", ancien)
        listee = f("reserve/bureau/2025-01-01/Archives-CI-Alertes/ALERTE-CI-1.txt", ancien)
        (rb / "2025-01-01" / "x-manifest.csv").write_text(
            'Source,Destination\n"C:\\D\\a-l'humain.md","%s"\n"C:\\D\\ALERTE-CI-1.txt","%s"\n' % (dehors, listee),
            encoding="utf-8")
        f("reserve/bureau/2025-03-01/Notes-Projet/listee.md", ancien)
        f("reserve/bureau/2025-03-01/ajout-a-la-main.txt", ancien)
        (rb / "2025-03-01" / "y-manifest.csv").write_text(
            'Source,Destination\n"C:\\D\\listee.md","%s"\n' % (rb / "2025-03-01/Notes-Projet/listee.md"),
            encoding="utf-8")
        (rb / "2025-12-31").mkdir(parents=True)
        (rb / "2025-02-01").mkdir(parents=True)                       # vieux mais SANS manifeste
        c = candidats_purge(t / "reserve", dt.date(2026, 1, 15))
        ok.append(("purge : seules les reserves > 90 j",
                   sorted(d.name for d, _ in c) == ["2025-01-01", "2025-02-01", "2025-03-01"]))
        p = {pathlib.Path(x["reserve"]).name: x for x in purger(c)}
        ok.append(("purge : seules les destinations listees sous la reserve",
                   not (rb / "2025-01-01").exists() and dehors.exists() and p["2025-01-01"]["purge"]))
        ok.append(("purge : sans manifeste, refus",
                   (rb / "2025-02-01").exists() and not p["2025-02-01"]["purge"] and (rb / "2025-12-31").exists()))
        ok.append(("purge : un element NON liste est garde, la reserve aussi",
                   (rb / "2025-03-01/ajout-a-la-main.txt").exists() and not (rb / "2025-03-01/Notes-Projet").exists()
                   and not p["2025-03-01"]["purge"]))
    ko = [n for n, v in ok if not v]
    for n, v in ok:
        print(("OK    " if v else "ECHEC ") + n)
    print("SELFTEST=%s %d/%d" % ("FAIL" if ko else "PASS", len(ok) - len(ko), len(ok)))
    return 1 if ko else 0


def main():
    ap = argparse.ArgumentParser(description="Balayeur des residus de Claude (reserve datee, purge differee).")
    ap.add_argument("--a-blanc", action="store_true", help="defaut : mesure, ne touche rien")
    ap.add_argument("--appliquer", action="store_true", help="deplace en reserve datee")
    ap.add_argument("--purger", action="store_true", help="avec --appliquer : purge les reserves > 90 j")
    ap.add_argument("--annuler", metavar="MANIFESTE")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    basse_priorite()
    if a.annuler:
        print(json.dumps({"remis": annuler(a.annuler)}))
        return 0
    appl = a.appliquer and not a.a_blanc
    jour = dt.date.today()
    rapport = {"noeud": os.environ.get("COMPUTERNAME", "?"), "date": jour.isoformat(),
               "mode": "appliquer" if appl else "a-blanc"}
    plan, proteges = planifier(RACINES, time.time(), chemins_des_taches())
    rapport["familles"] = resumer(plan)
    rapport["proteges"] = resumer(proteges)
    if appl:
        faits, erreurs, man = appliquer(plan, RESERVE / "hygiene" / jour.isoformat())
        rapport.update({"deplaces": len(faits), "erreurs": erreurs, "manifeste": str(man) if faits else None})
    cands = candidats_purge(RESERVE, jour)
    rapport["purge_candidats"] = [{"reserve": str(d), "age_j": g} for d, g in cands]
    if appl and a.purger:
        rapport["purge"] = purger(cands)
    texte = json.dumps(rapport, ensure_ascii=False, indent=1)
    if appl:
        try:
            RAPPORTS.mkdir(parents=True, exist_ok=True)
            (RAPPORTS / (jour.isoformat() + ".json")).write_text(texte, encoding="utf-8")
        except OSError as e:
            rapport["erreur_rapport"] = str(e)
    print(texte)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
