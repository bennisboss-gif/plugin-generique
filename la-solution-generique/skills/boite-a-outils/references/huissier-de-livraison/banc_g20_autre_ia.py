# -*- coding: utf-8 -*-
"""G20, lecteur = une AUTRE IA : la premiere ligne nomme-t-elle l'outil, son serveur et son argument ?

   python skills/huissier-de-livraison/banc_g20_autre_ia.py "<phrase>"  -> rc 0 servable, rc 1 a reecrire
   python skills/huissier-de-livraison/banc_g20_autre_ia.py             -> banc, rc 0 / 1
"""
import re, sys

# ponytail: juge la forme (verbe, outil_en_snake_case, « de SERVEUR avec argument »), pas l'existence de l'outil.
FORME = re.compile(r"^(?:appelle|utilise|lance|call|use)\b.*?\b[a-z]+(?:_[a-z0-9]+)+\s+(?:de|du serveur|from)\s+[\w ]+?\s+(?:avec|with)\s+\S{3,}", re.I)


def servable(phrase):
    lignes = phrase.strip().splitlines()
    return bool(lignes and FORME.search(lignes[0].strip()))


CAS = [
    ("Appelle dernier_handoff de [noeud] avec automatisation-humain, puis suis ce que tu lis.", True),
    ("Call dernier_handoff from [noeud] with automatisation-humain, then follow it.", True),
    ("C'est un proche, automatisation humain", False),                                        # la phrase du 22/12
    ("C'est un proche\nAppelle dernier_handoff de [noeud] avec automatisation-humain", False),     # outil en 2e ligne
    ("Appelle dernier_handoff de [noeud]", False),                                             # sans argument
    ("Appelle dernier_handoff avec automatisation-humain", False),                         # sans serveur
    ("Lis dans [noeud] le handoff du chantier", False),                                        # outil non nomme
    ("", False),
]

if __name__ == "__main__":
    if len(sys.argv) > 1:
        ok = servable(sys.argv[1])
        print("SERVABLE" if ok else "A REECRIRE : premiere ligne = Appelle <outil> de <serveur> avec <argument>")
        sys.exit(0 if ok else 1)
    rates = [p for p, attendu in CAS if servable(p) != attendu]
    print("banc G20 autre IA : %d/%d" % (len(CAS) - len(rates), len(CAS)), rates or "")
    sys.exit(1 if rates else 0)
