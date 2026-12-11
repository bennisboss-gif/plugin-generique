# ui-ux-pro-max : historique

Lignes retirées ou réécrites du corps `skills/ui-ux-pro-max/SKILL.md`, gardées mot pour mot pour le retour arrière. La règle en vigueur reste dans le corps ; ouvrir ce fichier seulement pour retrouver une forme antérieure.

## Noms d'application réécrits (07/12/2026, corrections du lot 5)

Constat A de l'audit du lot 5 (section 3.5) : « Chat claude.ai » devient « Claude Chat Claude.ai » (CLAUDE.md, section « Nommage officiel des applications », 10/08/2026). Ligne d'origine, table « Chemin du moteur, par surface » :

```text
| Chat claude.ai | le PREMIER montage présent : `/mnt/skills/plugins/la-solution-chat:ui-ux-pro-max`, puis `~/.claude/plugins/synced/<id>/la-solution-chat/skills/ui-ux-pro-max` (application à harnais agent). Un montage absent ne prouve PAS une compétence absente : sonder l'autre avant de conclure |
```

## Lignes réécrites en place (07/12/2026, corrections du lot 5)

Constat B (section 3.5) : `python3` seul, contre la chaîne `python`, puis `python3`, puis `py -3` de la section « Running the search tool » du même corps. Lignes d'origine :

```text
python3 "$UUPM/scripts/search.py" "luxury concierge travel booking" --design-system -p "Essai"
3. **Générer le système de design** : `python3 "$UUPM/scripts/search.py" "<type de produit> <secteur> <mots>" --design-system -p "<Projet>"`.
```

Constats B entre corps et F (section 3.5) : canon-du-passe présenté comme source de palette, polices et filets (contre `skills/canon-du-passe/SKILL.md` l. 25-27 et 143), et marque tranchée sans renvoi à [competence-privee] (sections « Les quatre gestes », « Geste 1 - Nommer l'émetteur, en une ligne » et « Surface vocale », puce « Ce qui reste une vraie question » ; numéros de ligne retirés le 07/12/2026, ce corps ayant changé dans le même lot). Lignes d'origine (geste 1, puis puce « Sans demander » de la surface vocale) :

```text
1. **La marque est-elle [societe] ou [societe] ?** OUI : palette, polices et filets viennent de [competence-privee] et de canon-du-passe ; la base ne sert qu'aux règles UX (`--domain ux`), jamais aux couleurs ni aux polices. NON : geste 2.
- **Sans demander.** Choisir les mots-clés, lancer la recherche, compléter par domaine : sans « je lance ? ». La garde de marque tient à l'oral aussi : [societe] ou [societe], la palette vient de `[competence-privee]` et `canon-du-passe`, sans le demander.
```

Constat D (section 3.5) : README du mainteneur cité, non versionné ici ; texte gardé, jeton ajouté. Ligne d'origine :

```text
If `python` is not found, try `python3`, then `py -3`. Requires Python 3.x, no external dependencies (see README for install instructions if Python is missing).
```

## Relecture adverse du lot 5 (07/12/2026, corrections du lot 5)

Constats de la relecture adverse : (1) deux lignes réécrites dans ce lot sans jeton (« Chat claude.ai » devenu « Claude Chat Claude.ai », `python3` devenu `python`) reçoivent un jeton CORRIGÉ ; leurs formes de `87eab278b` sont plus haut ; (2) numéros de ligne d'`[competence-privee]` (l. 34, 47 et 145, périmés : ce corps a changé dans le même lot) et de `web-artifacts` (l. 55, 91 et 129, périmés) remplacés par des noms de section. Formes d'avant (HEAD du worktree) :

```text
| Claude Chat Claude.ai | le PREMIER montage présent : `/mnt/skills/plugins/la-solution-chat:ui-ux-pro-max`, puis `~/.claude/plugins/synced/<id>/la-solution-chat/skills/ui-ux-pro-max` (application à harnais agent). Un montage absent ne prouve PAS une compétence absente : sonder l'autre avant de conclure |
python "$UUPM/scripts/search.py" "luxury concierge travel booking" --design-system -p "Essai"   # interpréteur absent : python3, puis py -3 (section « Running the search tool »)
1. **La marque est-elle [societe] ou [societe] ?** L'émetteur se tranche par `[competence-privee]` (ses quatre gestes, dans l'ordre ; on ne demande que si l'émetteur est indéterminable, `skills/[competence-privee]/SKILL.md` l. 34, 47 et 145). OUI : palette, polices et filets viennent de [competence-privee] (sections 1 et 1 bis, palette pipettée sur le gabarit validé de la collection) ; canon-du-passe tient la couverture et la clôture (quels éléments, à quelle position, de quel côté) et ne choisit ni police ni palette ; la base ne sert qu'aux règles UX (`--domain ux`), jamais aux couleurs ni aux polices. NON : geste 2. [CORRIGÉ le 07/12/2026 : canon-du-passe ne fournit ni palette, ni polices, ni filets d'intérieur (`skills/canon-du-passe/SKILL.md` l. 25-27 et 143 ; web-artifacts l. 55, 91 et 129 ne nomment que [competence-privee]) ; renvoi à [competence-privee] ajouté ; forme d'avant dans `historique.md`]
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
