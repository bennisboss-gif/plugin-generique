# canari-haiku : historique

Lignes retirées ou réécrites du corps `skills/canari-haiku/SKILL.md`, gardées mot pour mot pour le retour arrière. À ouvrir pour retrouver une formulation d'origine ; la règle en vigueur reste dans le corps.

## Lignes réécrites en place (07/12/2026, corrections du lot 2 et relecture adverse)

Texte d'origine mot pour mot de chaque ligne que les corrections ont réécrite sans la garder dans le corps (accents remis, nom ou chiffre corrigé, renvoi réparé, jeton posé sur une ligne reformulée). Le commit nommé avant chaque bloc est celui qui a réécrit la ligne ; « relecture » = commit de la relecture adverse du 07/12/2026.

Commit `9eb5a4fb4` :

```text
description: "Mesure si un protocole est réellement EXÉCUTABLE par un petit modèle, en le lui faisant exécuter, au lieu de le juger à l'œil. Différentiel à deux bras sur les mêmes cas, bras faible contre bras fort, en local à coût zéro. Sépare mécaniquement quatre états : HAIKU_CAPABLE, PROTOCOLE_FLOU (le faible diverge, le fort trouve), PROTOCOLE_TROMPEUR (le faible est unanime sur une réponse FAUSSE, l'état le plus dangereux car un banc à variance seule le rend vert), CAS_MAL_CHOISI (les deux bras divergent : c'est le cas qui est mauvais, pas le protocole). Deuxième couche au-dessus du gate syntaxique `engine/haiku_capable_gate.py`, qui ne voit pas les règles qui se recouvrent sans priorité déclarée. S'AUTO-DÉCLENCHE avant toute V1 de compétence et sur tout protocole rattrapé deux fois par un garde-fou. DÉCLENCHEURS : 'canari haiku', 'passe le canari', 'est-ce haiku-capable', 'canari aïkou'. COMPOSE : banc-de-declenchement mesure le DÉCLENCHEMENT, celui-ci mesure l'EXÉCUTION."
| Portée | les 268 fichiers du corpus | les seuls protocoles qui déclarent des cas |
formules de jugement, est refusé par le gate sur cinq violations de C5 et exécuté par les petits
Banc à deux polarités. Hermétique, sans aucun modèle, moins d'une seconde, 11 tests :
quand 1 seul protocole sur 77 déclare des cas serait un vert par vacuité. Rapporter les deux
(`lessons/2026-08-03-un-juge-doit-importer-le-critere-du-constructeur.md`).
Bras faible : `llama3.2:3b`, `qwen2.5:3b`. Bras fort : `qwen2.5:14b`. Les deux tournent en local, donc à coût zéro (G11).
Les quatre états séparés mécaniquement sont ceux que le contrat du 17/07 demandait de distinguer sans en donner le moyen. `CAS_MAL_CHOISI` sort du dénominateur : un cas que les deux bras ratent juge le cas, pas le protocole.
```

Commit `relecture` :

```text
description: "Mesure si un protocole est réellement EXÉCUTABLE par un petit modèle, en le lui faisant exécuter, au lieu de le juger à l'œil. Différentiel à deux bras sur les mêmes cas, bras faible contre bras fort, en local à coût zéro. Sépare mécaniquement cinq états : HAIKU_CAPABLE, PROTOCOLE_FLOU (le faible diverge, le fort trouve), PROTOCOLE_TROMPEUR (le faible est unanime sur une réponse FAUSSE, l'état le plus dangereux car un banc à variance seule le rend vert), CAS_MAL_CHOISI (les deux bras divergent : c'est le cas qui est mauvais, pas le protocole). Deuxième couche au-dessus du gate syntaxique `engine/haiku_capable_gate.py`, qui ne voit pas les règles qui se recouvrent sans priorité déclarée. S'AUTO-DÉCLENCHE avant toute V1 de compétence et sur tout protocole rattrapé deux fois par un garde-fou. DÉCLENCHEURS : 'canari haiku', 'passe le canari', 'est-ce haiku-capable', 'canari aïkou'. COMPOSE : banc-de-declenchement mesure le DÉCLENCHEMENT, celui-ci mesure l'EXÉCUTION."
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
