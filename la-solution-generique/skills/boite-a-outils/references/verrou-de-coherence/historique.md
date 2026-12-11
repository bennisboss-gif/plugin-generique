# verrou-de-coherence : historique

Lignes retirées ou réécrites du corps `skills/verrou-de-coherence/SKILL.md`, gardées mot pour mot pour le retour arrière. La règle en vigueur reste dans le corps ; ouvrir ce fichier seulement pour retrouver une forme antérieure.

## Lignes marquées ou réécrites en place (07/12/2026, corrections du lot 5)

Constats A et B de l'audit du lot 5 (`d8dc60a`, annexe `handoffs/audit-ecosysteme-competences/annexes/constats-lecture-lot5-2026-12-07.md`, section 3.6) : le temps 1 faisait demander la référence à l'humain sans fouille, contre ARCHIVE-FIRST (G16, `~/.claude/CLAUDE.md`, ordre du 24/07/2026) et contre la section « Surface vocale » du même corps (« La référence se DIT plutôt qu'elle ne se demande »). La ligne garde son texte et reçoit un jeton SUPERSÉDÉ. Ligne d'origine :

```text
1. **Désigner la référence.** Une seule partie validée fait foi (ex. Volume I). Tout s'aligne dessus, jamais l'inverse. Si la référence n'est pas claire, la demander avant de produire.
```

Constat B (vestige bilingue « texte anglais, texte et italiques FR », contre le temps 4 « Langue(s) déclarée(s) », une seule langue depuis le 25/08/2026) et montage en dur de l'interpréteur de [noeud] sans repli (section 1 de la même annexe) : la ligne garde son texte et reçoit un jeton SUPERSÉDÉ et un jeton CORRIGÉ. Ligne d'origine :

```text
2. **Relever la fiche de tokens (par mesure).** De la référence, extraire les valeurs EXACTES : chaque hex par rôle (titres, gras, or des filets, texte anglais, texte et italiques FR, fond et son dégradé), les polices et tailles, la grille et les marges, le motif des séparateurs, les positions des blocs et le folio, la FENÊTRE d'image (clip déclaré par `get_cdrawings(extended=True)`, champ `scissor`, confirmé au pixel, jamais la bbox de l'image qui déborde) et l'APLAT de chaque genre de page en entier pixel MODAL 0 à 255 (jamais le `fill` flottant déclaré : le v12 sommaire déclare 0,9137 et rend 232), voir Outils ci-dessus ; relevés en une commande, `"C:/Program Files/Python314/python.exe" skills/verrou-de-coherence/sonder_canon_page.py <reference.pdf> <page> --json` ; pour un gabarit [societe] figé, lire d'abord `doctrine/formats-brochures-societe.md` section 3 et le CONFIRMER, jamais le re-découvrir (gravé le 02/09/2026, mesure du 01/09/2026, handoff 2026-09-01#4). Cette fiche devient la source unique (variables CSS) de TOUTES les parties.
```

Constat D (renvoi vers une « leçon » `remonter-a-rebours-avant-de-rebatir-du-passe` absente du dépôt, mémoire sœur côté Claude Chat Claude.ai citée l. 21 de `lessons/2026-07-24-archive-first.md`) : renvoi réécrit vers la leçon réelle, avec un jeton CORRIGÉ qui dit ce qu'est le nom cité. Ligne d'origine :

```text
Leçon : un token de canon a DEUX provenances (déclarée dans le flux, confirmée sur le rastère) et, pour un gabarit figé, une troisième (le gel de doctrine) à lire AVANT de mesurer. Une lecture qui ne vient que d'une bbox d'objet ou que d'une statistique de pixels n'est pas un canon, c'est une hypothèse ; et re-mesurer un gel au lieu de le lire puis le confirmer, c'est refaire du passé (leçon `remonter-a-rebours-avant-de-rebatir-du-passe`).
```

Constat E (déclencheurs sans accents dans la description, `'verrouille la coherence'` et `'aligne sur la reference'`) : LAISSÉ le 07/12/2026. La ligne de description porte aussi le déclencheur anglais `'coherence lock this'`, que la garde des accents (`engine/accents_gate.py`, mot `coherence` de sa liste blanche) lit comme une faute dès que la ligne est retouchée ; la description reste donc celle de `87eab278b`, aucun déclencheur ne change.

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
