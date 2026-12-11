# canon-du-passe : historique

Lignes retirées ou réécrites du corps `skills/canon-du-passe/SKILL.md`, gardées mot pour mot pour le retour arrière. La règle en vigueur reste dans le corps ; ouvrir ce fichier seulement pour retrouver une forme antérieure.

## ARCHIVE-FIRST avant la question de G1 (07/12/2026, corrections du lot 5)

Constat A de l'audit du lot 5 (section 3.4, l. 52 de `d8dc60a`) : sans référence validée du genre dans `brochures/`, le corps faisait demander à l'humain sans fouille de l'archive, contre ARCHIVE-FIRST (G16 de `~/.claude/CLAUDE.md`, ordre du 24/07/2026). La ligne garde son texte et reçoit un jeton SUPERSÉDÉ. Ligne d'avant :

```text
- Seuil : 1 fichier trouvé = ce canon fait foi, aller à G3. 0 fichier = choisir la référence : le livrable VALIDÉ le plus récent du même genre dans `brochures/` au dépôt (validé = présent dans `brochures/SHA256SUMS.txt` ET sans veto ouvert dans le dernier handoff de sa collection), plus 1 référence de CONTRÔLE ; 0 référence validée du genre = STOP, on ne pose rien à l'œil, on demande à l'humain quelle référence valide (le seul cas où l'on demande). Puis G2.
```

## Premier canon : référence et contrôle absents du dépôt (07/12/2026, corrections du lot 5)

Constat B (et D) de l'audit du lot 5 (section 3.4, l. 52 contre l. 109) : `brochures/Client_societe_v4_1.pdf` et `brochures/Client_Tables_societe_v3.pdf` ne sont ni au dépôt ni dans `brochures/SHA256SUMS.txt` (rejoué le 07/12/2026). Jeton CORRIGÉ en place. Ligne d'avant :

```text
Référence canon : `brochures/Client_societe_v4_1.pdf`. Contrôle : `brochures/Client_Tables_societe_v3.pdf`.
```

## Ligne basse de clôture contre la pile centrée (07/12/2026, corrections du lot 5)

Constat B de l'audit du lot 5 (section 3.4, l. 119 contre l. 120 et 181 ; section 3.2, deux B « entre corps » de `verrou-de-finition` l. 37) : la ligne basse « obligatoire » à 85,9 % H (mesure du 25/08/2026) contre la pile de toute l'encre au-dessus de 0,90 H centrée à H/2 ±3 pt (ordre du 29/09/2026, commit `a7539fa22`), la règle datée la plus récente gagne ; et la tolérance du bloc (max(3 pt ; 1,2 % H)) contre `TOL_PILE_Y = 3.0`, deux gardes sur deux ensembles, écart écrit au corps. Lignes d'avant :

```text
| Ligne basse, clôture | centre (50 % W ; 85,9 % H) | hauteur 0,6 % H ; capitales interlettrées (PARIS · RIVIERA · MMXXVI) | obligatoire |
3. Seuil : |dx| <= max(2 pt ; 1 % de la largeur du porteur) ET |dy| <= max(3 pt ; 1,2 % de sa hauteur) ; rc 1 sinon.
```

## Planche après la mesure, pointeur daté, numpy, renvoi WCAG (07/12/2026, corrections du lot 5)

Constats B (l. 11-12 contre l. 89 et 166-167), E (l. 28 : greffe datée #15, posée par la session #16, commit `70a5c1b4a`), F (l. 36 : numpy absent du Python 3.14 de [noeud], `verrou-de-coherence`) et F (l. 165-167 : barème WCAG de `verrou-de-finition` non cité). Jetons ajoutés en place, texte d'origine gardé. Lignes d'avant :

```text
luxe ».
  sourçage photo (§12), langue unique (§2). Son §12 (greffe du 25/08#15) pointe ici.
Sonde unique : `skills/canon-du-passe/mesurer_canon.py` (PyMuPDF, numpy, scipy). Deux modes, choisis
le seul filet : la question fermée y ajoute « le médaillon se détache-t-il du fond ? ». Leçon :
```

## Relecture adverse du lot 5 (07/12/2026, corrections du lot 5)

Constats de la relecture adverse : (1) même fausseté que dans `verrou-de-finition` (« aucune sonde de contraste WCAG n'existe au dépôt », alors que `skills/[competence-privee]/engine/qa_abg.py` calcule le ratio sur deux couleurs déclarées) ; (2) heures des commits `67947a164` et `a7539fa22` données en date de commit (19 h 31, 20 h 23) là où `verrou-de-finition` donne la date d'auteur (19 h 20, 20 h 22) ; alignées sur la date d'auteur (`git log -1 --format=%ai`). Formes d'avant (HEAD du worktree, déjà jetonnées dans ce lot) :

```text
le seul filet : la question fermée y ajoute « le médaillon se détache-t-il du fond ? ». [Renvoi du 07/12/2026 : le seuil de référence de cette dette est le barème WCAG AA de `verrou-de-finition`, section « Barème d'accessibilité » (texte sur image : PIRE point de la zone, 3:1 pour un élément graphique porteur de sens), qui renvoie ici en retour ; aucune sonde de contraste WCAG n'existe au dépôt (même section, 07/12/2026)] Leçon :
3. Seuil : |dx| <= max(2 pt ; 1 % de la largeur du porteur) ET |dy| <= max(3 pt ; 1,2 % de sa hauteur) ; rc 1 sinon. [CORRIGÉ le 07/12/2026 : ce seuil juge le BLOC (logo, titre, sous-ligne) sur son porteur (commit `67947a164`, 29/09/2026 19 h 31) ; sur une page de clôture, une seconde garde, plus récente, juge la PILE de toute l'encre au-dessus de 0,90 H à H/2 ±3 pt FIXES (`TOL_PILE_Y = 3.0` de `brochures/outils/bloc_logo_titre.py`, commit `a7539fa22`, 29/09/2026 20 h 23), soit 3 pt là où ce seuil admet 7,56 pt sur une page de 630 pt ; deux ensembles, deux tolérances, toutes deux bloquantes en V1 de `brochures/outils/verifier_brochure_pdf.py` : une clôture livrée passe les DEUX ; source : `verrou-de-finition`, « Composition d'une page de clôture »]
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
