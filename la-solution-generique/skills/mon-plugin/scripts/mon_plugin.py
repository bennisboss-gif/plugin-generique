#!/usr/bin/env python3
"""Son propre plugin, ne du plugin generique, qui recoit les nouveautes sans perdre ses changements.

    python mon_plugin.py creer <nom> <adresse>   une seule fois, a la racine de son depot prive
    python mon_plugin.py maj                     melange les nouveautes du generique a sa version
    python mon_plugin.py --banc                  controle du script, sans reseau

Ne committe jamais rien.
"""
import json
import pathlib
import re
import subprocess
import sys
import tempfile

SOURCE = "la-solution-generique/"
IGNORES = (".claude-plugin/", "lspg-manifeste.json")  # l'identite du plugin reste celle de la personne
REPERE = ".mon-plugin.json"


def git(*a, cwd, brut=False):
    r = subprocess.run(["git", "-c", "core.quotepath=false", *a], cwd=cwd, capture_output=True)
    if r.returncode:
        raise SystemExit("git %s : %s" % (a[0], r.stderr.decode("utf-8", "replace").strip()[-300:]))
    return r.stdout if brut else r.stdout.decode("utf-8").strip()


def ecrire(p, octets):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(octets)


def ecrire_json(p, d):
    ecrire(p, (json.dumps(d, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


def lignes(octets):
    return octets.replace(b"\r\n", b"\n")  # Windows : meme texte, fins de ligne differentes


def chemins(racine, commit):
    out = git("ls-tree", "-r", "--name-only", commit, "--", SOURCE, cwd=racine).splitlines()
    return {c[len(SOURCE):] for c in out if not c[len(SOURCE):].startswith(IGNORES)}


def lire(racine, commit, rel):
    return lignes(git("show", "%s:%s%s" % (commit, SOURCE, rel), cwd=racine, brut=True))


def venir(racine, adresse):
    if pathlib.Path(git("rev-parse", "--show-toplevel", cwd=racine)).resolve() != racine.resolve():
        raise SystemExit("REFUS : a lancer depuis la racine de son depot.")
    git("fetch", "-q", "--no-tags", adresse, "main", cwd=racine)
    return git("rev-parse", "FETCH_HEAD", cwd=racine)


def creer(racine, nom, adresse):
    racine = pathlib.Path(racine)
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nom):
        raise SystemExit("REFUS : nom en minuscules, chiffres et tirets seulement.")
    if (racine / REPERE).exists() or (racine / nom).exists():
        raise SystemExit("REFUS : un plugin existe deja ici. Pour les nouveautes : python mon_plugin.py maj")
    neuf = venir(racine, adresse)
    for rel in sorted(chemins(racine, neuf)):
        ecrire(racine / nom / rel, lire(racine, neuf, rel))
    ecrire_json(racine / nom / ".claude-plugin" / "plugin.json",
                {"name": nom, "version": "1.0.0", "description": "Mon plugin", "author": {"name": nom}})
    ecrire_json(racine / ".claude-plugin" / "marketplace.json",
                {"name": nom + "-prive", "owner": {"name": nom}, "plugins": [{"name": nom, "source": "./" + nom}]})
    ecrire(racine / "MES-CHOIX.md", "# Mes choix\n\nUne ligne par changement : quoi, et pourquoi.\n".encode("utf-8"))
    ecrire_json(racine / REPERE, {"nom": nom, "adresse": adresse, "commit": neuf})
    print("Plugin %s cree. Rien n'est committe." % nom)


def melanger(moi, avant, neuf):
    """Fusion a trois : (texte, vrai si un passage est a trancher)."""
    with tempfile.TemporaryDirectory() as t:
        f = [pathlib.Path(t) / n for n in ("ma-version", "avant", "nouveaute")]
        for p, c in zip(f, (moi, avant, neuf)):
            p.write_bytes(c)
        r = subprocess.run(["git", "merge-file", "-p", *(p.name for p in f)], cwd=t, capture_output=True)
        if r.returncode > 127:
            raise SystemExit("git merge-file : %s" % r.stderr.decode("utf-8", "replace")[-300:])
        return r.stdout, r.returncode > 0


def maj(racine):
    racine = pathlib.Path(racine)
    if not (racine / REPERE).exists():
        raise SystemExit("REFUS : pas de plugin ici. D'abord : python mon_plugin.py creer <nom> <adresse>")
    e = json.loads((racine / REPERE).read_text(encoding="utf-8"))
    if git("status", "--porcelain", cwd=racine):
        raise SystemExit("REFUS : committer ses changements d'abord, pour pouvoir annuler.")
    neuf, avant = venir(racine, e["adresse"]), e["commit"]
    if neuf == avant:
        print("Deja a jour.")
        return []
    cv, cn = chemins(racine, avant), chemins(racine, neuf)
    trancher, gardes, n = [], [], 0
    for rel in sorted(cv | cn):
        a = lire(racine, avant, rel) if rel in cv else None
        b = lire(racine, neuf, rel) if rel in cn else None
        if a == b:
            continue
        p = racine / e["nom"] / rel
        moi = lignes(p.read_bytes()) if p.exists() else None
        if moi == b:
            continue
        if moi == a:  # jamais touche par la personne : la nouveaute passe telle quelle
            if b is None:
                p.unlink()
            else:
                ecrire(p, b)
        elif moi is None or b is None:  # retire d'un cote, change de l'autre : son choix reste
            gardes.append(rel)
            continue
        else:
            texte, conflit = melanger(moi, a or b"", b)
            ecrire(p, texte)
            if conflit:
                trancher.append(rel)
        n += 1
    pj = racine / e["nom"] / ".claude-plugin" / "plugin.json"
    d = json.loads(pj.read_text(encoding="utf-8"))
    v = d["version"].split(".")
    d["version"] = ".".join(v[:-1] + [str(int(v[-1]) + 1)])
    ecrire_json(pj, d)
    ecrire_json(racine / REPERE, dict(e, commit=neuf))
    print("%d fichier(s) recus, version %s. Rien n'est committe." % (n, d["version"]))
    for titre, l in (("A trancher", trancher), ("Laisses comme la personne les a voulus", gardes)):
        if l:
            print("%s :\n  %s" % (titre, "\n  ".join(l)))
    return trancher


def banc():
    with tempfile.TemporaryDirectory() as t:
        g, p = pathlib.Path(t) / "generique", pathlib.Path(t) / "prive"
        for d in (g, p):
            d.mkdir()
            git("init", "-q", "-b", "main", cwd=d)

        def commit(d):
            git("add", "-A", cwd=d)
            git("-c", "user.name=banc", "-c", "user.email=utilisateur@exemple.org", "commit", "-q", "-m", "x", cwd=d)

        def poser(d, **f):
            for n, c in f.items():
                ecrire(d / (n + ".md"), c.encode("utf-8"))

        s, m = g / SOURCE, p / "le-mien"
        base = "".join("ligne %d\n" % i for i in range(9))
        poser(s, intact="un", melange=base, conflit="un\n", retire="x", vire="x")
        ecrire(s / ".claude-plugin/plugin.json", b"{}")
        commit(g)
        creer(p, "le-mien", str(g))
        poser(m, melange=base.replace("ligne 0", "A MOI").replace("\n", "\r\n"), conflit="a moi\n", ajout="a moi")
        (m / "vire.md").unlink()
        commit(p)
        poser(s, intact="deux", melange=base.replace("ligne 8", "NEUF"), conflit="deux\n", vire="y", arrive="z")
        (s / "retire.md").unlink()
        commit(g)
        assert maj(p) == ["conflit.md"]
        lu = {f.stem: f.read_text(encoding="utf-8") for f in m.glob("*.md")}
        assert lu["intact"] == "deux" and lu["arrive"] == "z" and lu["ajout"] == "a moi"
        assert "A MOI" in lu["melange"] and "NEUF" in lu["melange"], "les deux evolutions se melangent"
        assert "a moi" in lu["conflit"] and "deux" in lu["conflit"], "rien n'est perdu en silence"
        assert "retire" not in lu and "vire" not in lu, "ce que la personne a retire ne revient pas"
        pj = json.loads((m / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        assert pj["name"] == "le-mien" and pj["version"] == "1.0.1"
        try:
            maj(p)
            raise AssertionError("depot non committe : refus attendu")
        except SystemExit:
            pass
    print("banc mon_plugin : VERT")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--banc"]:
        banc()
    elif a == ["maj"]:
        maj(".")
    elif len(a) == 3 and a[0] == "creer":
        creer(".", a[1], a[2])
    else:
        sys.exit(__doc__)
