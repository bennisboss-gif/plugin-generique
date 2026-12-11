# resolveur-de-captcha : historique

Lignes retirées ou réécrites du corps `skills/resolveur-de-captcha/SKILL.md`, gardées mot pour mot pour le retour arrière. La règle en vigueur reste dans le corps ; ouvrir ce fichier seulement pour retrouver une forme antérieure.

## Lignes marquées ou réécrites en place (07/12/2026, corrections des lots 6 et 7)

Constat E de l'audit du lot 7 (annexe `handoffs/audit-ecosysteme-competences/annexes/constats-lecture-lot7-2026-12-07.md`, section 3.6) : description sans accents ; accentuée par diacritiques seuls (déclencheurs compris, la garde `--garde b9559224f` rend PERDUES 0 et CHANGEES 0 pour ce corps). Ligne d'origine :

```text
description: "Resolveur de captcha : decode un captcha que la personne a sous les yeux et lui rend un GUIDE pour le passer ELLE-MEME (acces legitime ; l'humain clique, pas un bypass de masse). Type maitrise = cliquer les caracteres DANS L'ORDRE (ex. 请依次点击). Methode : voir l'image en pleine res, lire la consigne (la traduction du navigateur la CORROMPT, la couper), detecter les cibles par leurs pixels, CONFIRMER chaque caractere par crop+vue (jamais a l'oeil sur capture compressee), RENDRE une image a pastilles numerotees 1-2-3 dans l'ordre de clic, jamais des positions vagues qui embrouillent. APPRENTISSAGE : un registre de TYPES qui grandit, chaque nouveau type absorbe en recette et suivant les MAJ fournisseurs, promu via skill-forge. S'AUTO-DECLENCHE quand un captcha est presente et que la personne est bloquee. DECLENCHEURS : 'resous le captcha', 'le captcha', 'decode le captcha', 'aide-moi sur ce captcha'. Jamais noye dans un copier-coller. Compose : skill-forge."
```

Recommandé de la section 3.6 : `view` est un outil de Claude Chat Claude.ai ; repli Claude Code ajouté (outil Read), ligne accentuée par diacritiques seuls. Ligne d'origine :

```text
1. **Voir l'image en pleine resolution** (view sur le fichier), pas se fier a la vignette.
```

Recommandé de la section 3.6 : `present_files` est un outil de Claude Chat Claude.ai ; repli Claude Code ajouté (chemin du fichier et lien open-helper), ligne accentuée par diacritiques seuls. Ligne d'origine :

```text
6. **Rendre une image annotee** : sur une copie de l'image, poser des **pastilles numerotees translucides (1, 2, 3...)** sur chaque cible, dans l'ordre de clic, le caractere restant visible dessous, fines fleches d'ordre entre elles. Sortir via present_files. C'est CA le livrable, pas une description.
```

Constat F de la section 3.6 : la nouvelle capture était seulement « demandée » ; cas d'un nœud de la flotte ajouté (capture prise soi-même, Brave de [noeud]), le cas d'une personne hors flotte est gardé ; ligne accentuée par diacritiques seuls. Ligne d'origine :

```text
7. **Dire l'action** : "clique dans l'ordre des pastilles 1 -> 2 -> 3, puis le bouton de confirmation 确定." Si le captcha se regenere, demander la nouvelle capture et re-annoter (les positions changent a chaque tirage).
```

Constat F de la section 3.6 : Brave cité comme navigateur tiers ; renvoi ajouté vers [competence-privee], section « Chrome = Brave » ; ligne accentuée par diacritiques seuls. Ligne d'origine :

```text
- **Echec systematique = environnement, pas l'ordre.** Si ca echoue a CHAQUE tentative quel que soit le clic, suspecter le navigateur : certains (ex. Brave avec ses protections / blocage du fingerprinting canvas) cassent la validation en silence. Conseiller de baisser les protections pour ce site ou d'ouvrir dans un autre navigateur, plutot que de re-deviner l'ordre.
```

Constat F de la section 3.6 (surface vocale) : la capture était seulement demandée ; cas d'un nœud de la flotte ajouté. Ligne d'origine :

```text
- **Ne pas demander** « je l'annote ? ». Seule demande légitime : la capture, si elle manque ou si le captcha s'est régénéré ; et la traduction du navigateur à couper, dite en une phrase.
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
