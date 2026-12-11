# spawn-cli-autonome : historique

Lignes retirées ou réécrites du corps `SKILL.md`, gardées mot pour mot pour le retour arrière. La règle en vigueur reste dans le corps ; ouvrir ce fichier seulement pour retrouver un texte d'origine.

## Section `$P`/`$p` du 03/09/2026 (déplacée le 07/12/2026, corrections des lots 3 et 4)

Doublon de la section du 09/09/2026, qui reste dans le corps et fait foi.

```text
## En PowerShell, `$P` et `$p` sont la MEME variable (grave le 03/09/2026, trois occurrences mesurees)

**Le piege.** PowerShell est **insensible a la casse sur les noms de variables**. Une variable d'une lettre definie avant une boucle et relue apres est donc ecrasee par toute variable de la meme lettre utilisée DANS la boucle, quelle que soit sa casse. Le symptome ne ressemble jamais a une collision de noms : il sort en erreur de TYPE, du genre « impossible de convertir la valeur System.Object[] en type CimInstance » sur un parametre dont la variable tient en une lettre, parce que la variable ne contient plus l'objet attendu mais le tableau accumule par la boucle.

**Ou ca mord ici.** Dans les lanceurs de tache planifiee : `New-ScheduledTaskPrincipal` puis `Register-ScheduledTask` prennent des objets `CimInstance`, souvent stockes dans des variables courtes, et le script qui les construit boucle presque toujours sur quelque chose entre-temps.

**Regle.** Dans un script PowerShell non trivial : **aucune variable d'une seule lettre**. Un nom explicite (`$principal`, `$declencheur`, `$reglages`), et la boucle prend un nom qui dit sa nature (`foreach ($tache in ...)`). Le cout est nul, le piege est silencieux.

**Le TELL.** Une erreur de CONVERSION DE TYPE sur un parametre dont la variable est courte, dans un script qui boucle : chercher la collision de casse **avant** de suspecter l'API.

**Ou vit reellement la recette `Register-ScheduledTask`** : `[competence-privee]`, section « relais SYSTEM -> tache planifiee INTERACTIVE » (gravee le 21/08/2026), qui se declare elle-meme complement de cette competence. Elle ne portait pas ce piege ; il est ici parce que c'est ici qu'on ecrit le lanceur.

```

## Noms d'application réécrits (07/12/2026, corrections des lots 3 et 4)

```text
description: "Spawn CLI autonome : réflexe de LANCER soi-même une session Claude Code CLI sur un nœud de la flotte pour un travail délégué, et de la SURVEILLER seul, en parallèle de son propre travail, au lieu d'attendre qu'une session descende du ciel. Depuis toute surface avec accès au pont (Chat Claude.ai via LIVE AGIR, Code, CLI). S'AUTO-DÉCLENCHE dès qu'un travail est dispatché vers une autre session (bus, registre) alors qu'un nœud est joignable : on spawne, on ne poste pas en priant. DÉCLENCHEURS EXPLICITES : 'spawn claude', 'spone claude', 'lance une session CLI', 'spawne un ouvrier', 'délègue et surveille', 'geste GUI sur un nœud', 'ouvrier avec écran'. Jamais noyé dans un copier-coller. COMPOSE : [competence-privee] (exécution nœud), aiguilleur-execution (choix du nœud), routeur-semantique-modeles (cran du spawné, règle +1), parallelisation-write-scope (write-scope de l'ouvrier), sessions_conflicts (anti-doublon), huissier-de-livraison (vérité de livraison)."
```

## Lignes réécrites en place (07/12/2026, corrections des lots 3 et 4)

```text
**Variante OUVRIER AVEC ECRAN (geste GUI sur un noeud : navigateur connecte, dialogue natif, fenetre ; gravee le 15/10/2026).** « Je ne peux pas piloter d'ici » n'est pas une conclusion, c'est le declencheur de ce spawn. PRIORITE sur les etapes 3 et 4 ci-dessus pour un geste GUI : un processus lance par Invoke-CimMethod depuis le pont SYSTEM ne voit pas l'ecran, donc on passe par une TACHE INTERACTIVE (detail d'enregistrement : `[competence-privee]`, relais SYSTEM vers tache interactive). Dans l'ordre :
7. **Bornes** : 15 min, journal horodate par etape.
- **Automatisme** : tout ouvrier lancé sur un nœud écrit un journal horodaté, jugé à la place de sa sortie standard.
pas ici mais dans `[competence-privee]`, section du relais SYSTEM vers une tâche interactive. Le piège
```

## Relecture adverse du 07/12/2026 (corrections des lots 3-4) : la section du 03/09/2026 revient au corps (le renvoi disait à tort que celle du 09/09 portait la même règle)

Ligne remplacée, mot pour mot :

> **Section « `$P` et `$p` sont la même variable » du 03/09/2026 : déplacée mot pour mot dans `historique.md` le 07/12/2026** ; la section suivante (09/09/2026) porte la même règle et fait foi ; ses précisions propres (où ça mord : `New-ScheduledTaskPrincipal`, `Register-ScheduledTask`) se relisent dans `historique.md`.


## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
