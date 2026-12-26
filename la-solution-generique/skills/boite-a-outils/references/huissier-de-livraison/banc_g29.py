# -*- coding: utf-8 -*-
"""Banc de la garde du PROPRIETAIRE (G29) : rougit si la regle ou un de ses deux crochets tombe.

   python skills/huissier-de-livraison/banc_g29.py             -> texte et sabotages, rc 0 / 1
   python skills/huissier-de-livraison/banc_g29.py --executer  -> en plus, de petits modeles locaux
       appliquent G29 a ses propres cas (moteur : skills/canari-haiku/canari.py), rc 0 / 1
"""
import os, re, sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SKILLS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(SKILLS, "canari-haiku"))
import canari  # noqa: E402

# ponytail: un seul modele pour les deux bras, les 8 milliards de parametres et plus ne se chargent pas sur [noeud] ;
# mettre un modele plus fort en second quand un noeud le porte.
MODELE = "gemma3:4b"
VERDICTS = {"SERVIR", "ROUTER", "ATTRIBUER"}
REGLE = ["il ne prouve aucun auteur", "**Chercher le propriétaire, dans cet ordre", "**Dire la preuve**",
         "ce nom est X : **SERVIR**", "ce nom n'est pas X : **ROUTER**", "aucun nom trouvé (`who` seul"]
CROCHETS = {"rappel-archive": ["G29 de `huissier-de-livraison`", "valent « humain » par défaut"],
            "[competence-privee]": ["G29 de `huissier-de-livraison`", "signals_ouverts(vers="]}


class SansReponses(canari.Ollama):
    """canari.py donne au modele le protocole ENTIER, bloc CANARI compris, donc les reponses attendues.
    Elles sont retirees de l'invite : sans cela le modele recopie au lieu d'appliquer."""
    def interroger(self, modele, invite, graine):
        return super().interroger(modele, re.sub(r"### CANARI.*?(?=--- SITUATION ---)", "", invite, flags=re.S), graine)


def lire(nom):
    with open(os.path.join(SKILLS, nom, "SKILL.md"), encoding="utf-8") as f:
        return f.read()


def section(corps):
    m = re.search(r"^## G29 : Garde du PROPRI.*?(?=^## )", corps, re.M | re.S)
    return m.group(0) if m else ""


def fautes(corps):
    """corps = {competence: texte}. Rend la liste des manques, [] = la garde est entiere."""
    g29 = section(corps["huissier-de-livraison"])
    if not g29:
        return ["section G29 absente"]
    regle = g29.split("### CANARI")[0]
    out = ["verdict %s absent de la regle" % v for v in sorted(VERDICTS) if "**%s**" % v not in regle]
    out += ["ligne de la regle absente : %s" % m for m in REGLE if m not in regle]
    attendus = {c["attendu"] for c in canari.parser_canari(g29)}
    if attendus != VERDICTS:
        out.append("cas du canari incomplets : %s" % sorted(attendus))
    for nom, marques in CROCHETS.items():
        out += ["crochet absent de %s : %s" % (nom, m) for m in marques if m not in corps[nom]]
    return out


def main():
    corps = {n: lire(n) for n in ["huissier-de-livraison", *CROCHETS]}
    f = fautes(corps)
    for x in f:
        print("ROUGE :", x)
    if f:
        return 1
    h = corps["huissier-de-livraison"]
    sabotages = {"section retiree": dict(corps, **{"huissier-de-livraison": h.replace(section(h), "")}),
                 "verdicts inverses": dict(corps, **{"huissier-de-livraison": h.replace("ce nom n'est pas X : **ROUTER**", "ce nom n'est pas X : **SERVIR**")}),
                 **{"ligne retiree : " + m: dict(corps, **{"huissier-de-livraison": h.replace(m, "")}) for m in REGLE},
                 **{"crochet %s retire" % n: dict(corps, **{n: corps[n].replace(m[0], "")})
                    for n, m in CROCHETS.items()}}
    for nom, c in sabotages.items():
        if not fautes(c):
            print("ROUGE : sabotage non vu :", nom)
            return 1
    print("VERT : G29 et ses 2 crochets en place, %d sabotages vus." % len(sabotages))
    if "--executer" not in sys.argv:
        return 0
    r = canari.mesurer(section(h), SansReponses(), [MODELE], MODELE, canari.PASSES_DEFAUT)
    for c in r.get("cas", []):
        print("  %-18s attendu=%-9s fidelite=%.2f  %s" % (c["verdict"], c["attendu"], c["fidelite_faible"], c["cas"][:70]))
    # Critere plus dur que canari : CHAQUE cas lu juste a chaque passe. Son verdict sort du compte les cas
    # instables ou devinables, et un seul modele pour les deux bras en ferait un faux vert.
    ok = bool(r.get("cas")) and all(c["fidelite_faible"] == 1 for c in r["cas"])
    print("EXECUTION :", "VERT" if ok else "ROUGE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
