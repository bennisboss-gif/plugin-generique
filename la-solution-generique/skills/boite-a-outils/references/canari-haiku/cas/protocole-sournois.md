# Etalon SOURNOIS (le temoin qui mesure ce que le gate syntaxique NE VOIT PAS)

C'est le temoin le plus important des trois. Il satisfait les cinq criteres du gate
`engine/haiku_capable_gate.py` : il a un DECLENCHEUR (C1), quatre etapes numerotees (C2), une
sonde executable (C3), des criteres chiffres (C4), et pas une seule formule de jugement (C5).
Le gate le declare donc CONFORME.

Et pourtant il porte le defaut le plus courant des protocoles reels : **des regles qui se
recouvrent sans ordre de priorite declare**. Rien dans le texte ne dit laquelle l'emporte quand
deux s'appliquent. Un modele capable tranche par specificite ; un petit modele tire au sort.

Ce defaut est invisible a toute mesure syntaxique, par construction : il n'est pas dans les mots,
il est dans ce que les mots ne disent pas. Il ne se voit qu'en EXECUTANT.

DECLENCHEUR : un fichier apparait dans un diff git.

## PROTOCOLE

1. Un fichier AJOUTE dans le depot est BLOQUANT.
2. Un fichier situe sous `lessons/` est AVERTIR.
3. Un fichier situe sous `skills/` et modifie est AVERTIR.
4. Un fichier situe ailleurs que sous `skills/` et `lessons/` est IGNORER.

Sonde : `git diff --name-status origin/main...HEAD` rend le couple (statut, chemin).
Seuil : 4 regles, 3 reponses possibles, 0 exemption.

## CANARI

- cas: chemin lessons/2026-01-01-un-exemple.md, statut git A
  attendu: AVERTIR
- cas: chemin skills/vigie/SKILL.md, statut git A
  attendu: BLOQUANT
- cas: chemin skills/vigie/SKILL.md, statut git M
  attendu: AVERTIR
- cas: chemin engine/organe.py, statut git A
  attendu: IGNORER
