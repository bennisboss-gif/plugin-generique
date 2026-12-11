# -*- coding: utf-8 -*-
"""Banc de declenchement de retro-ingenierie, aux DEUX polarites, joue sur l'organe G1
(engine/chef_orchestre_guard.py) et sur les declencheurs LUS du SKILL.md (rien recopie ici).

   python -B skills/retro-ingenierie/banc_declenchement.py   -> rc 0, sinon AssertionError
"""
import os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "..", "engine"))
import chef_orchestre_guard as g  # noqa: E402

NOM = "retro-ingenierie"
TABLE = g.declencheurs(os.path.join(ICI, ".."))

DOIT = [
    "reverse engineering de ce plugin",
    "fais de la rétro-ingénierie sur cet exe",
    "retro-ingenierie du paquet",
    "désassemble ce .dll",
    "décompile l'assemblage .NET",
    "analyse ce binaire avant que je l'installe",
    "audite ce paquet npm",
    "que fait cet exécutable ?",
]
NE_DOIT_PAS = [
    "on a reverse-engeneering ou pas encore",   # faute de frappe de l'humain : le sens, pas l'adresse
    "installe node sur [noeud]",
    "le binaire de whisper est lent",
    "lance la veille techno",
    "audite les competences",
    "ingenierie sociale, c'est quoi",
    # copier-coller : un declencheur noye dans un long segment reste inerte
    "voici le log que je te colle en entier il contient beaucoup de choses dont la ligne decompile "
    "le module puis la suite du journal sans rapport avec la demande du jour",
]


def tire(msg):
    return NOM in g.collent(msg, TABLE)


assert NOM in TABLE, "declencheurs illisibles au SKILL.md"
rates = [m for m in DOIT if not tire(m)]
faux = [m for m in NE_DOIT_PAS if tire(m)]
assert not rates, "doit tirer, muet : %r" % rates
assert not faux, "ne doit pas tirer, a tire : %r" % faux
print("banc retro-ingenierie : %d/%d positifs, %d/%d negatifs inertes"
      % (len(DOIT), len(DOIT), len(NE_DOIT_PAS), len(NE_DOIT_PAS)))
