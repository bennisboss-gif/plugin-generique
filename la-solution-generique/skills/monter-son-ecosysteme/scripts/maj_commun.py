#!/usr/bin/env python3
"""Fait venir la derniere version du tronc commun dans SA marketplace privee, sans toucher au reste.

    python scripts/maj_commun.py <adresse>  la premiere fois : adresse GitHub du plugin generique
    python scripts/maj_commun.py            ensuite, a lancer depuis la racine du depot prive
    python scripts/maj_commun.py --banc     controle du script, sans reseau

Remplace le seul dossier la-solution-generique/. Refuse s'il a ete modifie a la main. Ne committe rien.
"""
import pathlib
import subprocess
import sys
import tempfile

DOSSIER = "la-solution-generique"
REPERE = ".tronc-commun"  # commit deja recopie, puis adresse du plugin generique


def git(*a, cwd):
    r = subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise SystemExit("git %s : %s" % (a[0], r.stderr.strip()[-300:]))
    return r.stdout.strip()


def maj(racine, adresse=None):
    racine = pathlib.Path(racine)
    repere = racine / REPERE
    ancien, retenue = (repere.read_text(encoding="utf-8").split("\n") + ["", ""])[:2] if repere.exists() else ("", "")
    adresse = adresse or retenue
    if not adresse or adresse.startswith("-"):
        raise SystemExit("REFUS : donner l'adresse du plugin generique la premiere fois.")
    if pathlib.Path(git("rev-parse", "--show-toplevel", cwd=racine)).resolve() != racine.resolve():
        raise SystemExit("REFUS : a lancer depuis la racine du depot prive.")
    if git("status", "--porcelain", "--", DOSSIER, cwd=racine):
        raise SystemExit("REFUS : %s/ a des changements non commites. Les committer ou les annuler d'abord." % DOSSIER)
    git("fetch", "-q", "--no-tags", adresse, "main", cwd=racine)
    neuf = git("rev-parse", "FETCH_HEAD", cwd=racine)
    if (racine / DOSSIER).exists():
        if not ancien:
            raise SystemExit("REFUS : %s/ existe sans %s, impossible de savoir s'il a ete modifie." % (DOSSIER, REPERE))
        if git("rev-parse", "HEAD:" + DOSSIER, cwd=racine) != git("rev-parse", "%s:%s" % (ancien, DOSSIER), cwd=racine):
            raise SystemExit("REFUS : %s/ a ete modifie a la main. Deplacer ces changements dans son propre plugin." % DOSSIER)
        if ancien == neuf:
            print("Deja a jour.")
            return
        git("rm", "-r", "-q", "--", DOSSIER, cwd=racine)
    git("checkout", neuf, "--", DOSSIER, cwd=racine)
    repere.write_text(neuf + "\n" + adresse + "\n", encoding="utf-8")
    git("add", REPERE, cwd=racine)
    print(git("diff", "--cached", "--stat", "--", DOSSIER, cwd=racine))
    print("Pret, rien n'est committe. Lire : git diff --cached -- %s, puis committer." % DOSSIER)


def banc():
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        ident = ["-c", "user.name=banc", "-c", "user.email=utilisateur@exemple.org"]

        def ecrire(d, nom, texte):
            (d / nom).parent.mkdir(parents=True, exist_ok=True)
            (d / nom).write_text(texte, encoding="utf-8")

        def commit(d):
            git("add", "-A", cwd=d)
            git(*ident, "commit", "-q", "-m", "x", cwd=d)

        def refuse(d):
            try:
                maj(d)
            except SystemExit:
                return True
            return False

        for n in ("commun", "prive"):
            (t / n).mkdir()
            git("init", "-q", "-b", "main", cwd=t / n)
            git("config", "core.autocrlf", "false", cwd=t / n)
        c, p = t / "commun", t / "prive"
        ecrire(c, DOSSIER + "/a.md", "un")
        ecrire(c, DOSSIER + "/vieux.md", "x")
        commit(c)
        ecrire(p, "mon-ecosysteme/a.md", "a moi")
        commit(p)
        assert refuse(p), "sans adresse la premiere fois : refus"
        maj(p, str(c))
        commit(p)
        assert (p / DOSSIER / "a.md").read_text(encoding="utf-8") == "un"
        ecrire(c, DOSSIER + "/a.md", "deux")
        (c / DOSSIER / "vieux.md").unlink()
        commit(c)
        maj(p)  # adresse retenue
        commit(p)
        assert (p / DOSSIER / "a.md").read_text(encoding="utf-8") == "deux"
        assert not (p / DOSSIER / "vieux.md").exists(), "un fichier retire du tronc commun doit partir"
        assert (p / "mon-ecosysteme/a.md").read_text(encoding="utf-8") == "a moi", "le plugin prive ne bouge pas"
        ecrire(p, DOSSIER + "/a.md", "a la main")
        assert refuse(p), "changement non committe : refus"
        commit(p)
        assert refuse(p), "changement committe : refus"
    print("banc maj_commun : VERT")


if __name__ == "__main__":
    if sys.argv[1:] == ["--banc"]:
        banc()
    elif len(sys.argv) > 2:
        sys.exit(__doc__)
    else:
        maj(".", *sys.argv[1:])
