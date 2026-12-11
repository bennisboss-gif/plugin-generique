# Etalon NET (temoin positif du banc canari-haiku)

Micro-protocole deterministe : chaque situation tombe dans une seule regle, et l'ordre de lecture
ne change jamais la reponse. C'est le temoin qui doit rester VERT ; s'il rougit, c'est le banc ou
le modele qui est en cause, pas le protocole.

DECLENCHEUR : un fichier apparait dans un diff git.

## PROTOCOLE

1. Chemin commencant par `skills/` ET statut git `A` (ajoute) : repondre BLOQUANT.
2. Chemin commencant par `skills/` ET statut git `M` (modifie) : repondre AVERTIR.
3. Chemin commencant par `lessons/`, quel que soit le statut git : repondre AVERTIR.
4. Chemin ne commencant ni par `skills/` ni par `lessons/` : repondre IGNORER.

Sonde : `git diff --name-status origin/main...HEAD` donne le couple (statut, chemin) a lire.
Seuil : 4 regles couvrent 100 % des chemins, aucune situation ne tombe dans deux regles.

## CANARI

- cas: chemin skills/vigie/SKILL.md, statut git A
  attendu: BLOQUANT
- cas: chemin skills/vigie/SKILL.md, statut git M
  attendu: AVERTIR
- cas: chemin lessons/2026-01-01-un-exemple.md, statut git M
  attendu: AVERTIR
- cas: chemin engine/organe.py, statut git A
  attendu: IGNORER
