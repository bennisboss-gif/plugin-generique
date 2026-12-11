# retouche-pdf-mesuree : historique

Lignes retirées ou réécrites du corps `skills/retouche-pdf-mesuree/SKILL.md`, gardées mot pour mot pour le retour arrière. La règle en vigueur reste dans le corps ; ouvrir ce fichier seulement pour retrouver une forme antérieure.

## Scan routé vers la regénération sans fouille (classe A) (07/12/2026, corrections du lot 5)

Constat A du lot 5 (annexe `handoffs/audit-ecosysteme-competences/annexes/constats-lecture-lot5-2026-12-07.md`, section 3.12) : un scan « route vers fabrique-de-document (regénérer) » et le périmètre est un PDF « dont on n'a pas la source Word », sans fouille de la source ni de l'artefact validé ; règle en vigueur : ARCHIVE-FIRST (G16 de `~/.claude/CLAUDE.md`, volet L2, ordre du 24/07/2026). La ligne garde son texte et reçoit un jeton SUPERSÉDÉ ; le périmètre reste. Ligne d'origine :

```text
Elle vaut pour tout PDF dont le texte est sélectionnable et dont on n'a pas la source Word. Un scan (texte non sélectionnable) est hors périmètre : `page.get_text()` vide = refus, on route vers fabrique-de-document (regénérer) ou vers un avenant.
```

## Proformas [societe] et [societe], chemins relatifs (classes B et D) (07/12/2026, corrections du lot 5)

Constat B du lot 5 (section 3.12) : la description mettait « proforma » dans le périmètre et ne réservait à `[competence-privee]` que « les factures [societe] », alors que `skills/[competence-privee]/SKILL.md` l. 3 couvre « factures et proformas PDF [societe] et [societe] ». La description dit désormais « les factures et proformas [societe] », aucun déclencheur retiré. Constat D (section 3.12) : `python engine/retouche_pdf.py` et `exemples/client-2026-09-17.json` étaient relatifs sans dire d'où partir ; ils vivent sous `skills/retouche-pdf-mesuree/` (`git ls-files`). Lignes d'origine (description, geste 3, exemple) :

```text
description: "Retouche MESURÉE d'un PDF texte (contrat, devis, proforma, annexe) sans le regénérer : chaque ligne visée est rédigée puis réinsérée avec la même police (Calibri ou Carlito, mêmes métriques), la même taille et la même justification ; le reste du document est PROUVÉ intact au pixel près (0 pixel changé hors des zones retouchées), signatures, cachets et paraphes conservés. Moteur déterministe engine/retouche_pdf.py piloté par un spec JSON (page, texte trouvé, texte de remplacement) : coût local, zéro token pour la mécanique, un petit modèle remplit le spec. S'AUTO-DÉCLENCHE dès qu'il faut changer quelques mots, jours, dates ou montants dans un PDF existant dont on n'a pas la source Word. DÉCLENCHEURS : 'retouche le pdf', 'modifie le contrat', 'change le tarif dans le pdf', 'corrige la date du contrat'. Jamais noyé dans un copier-coller. COMPOSE : [competence-privee] garde les factures [societe], fabrique-de-document regénère quand la source existe."
3. Lancer : `python engine/retouche_pdf.py spec.json`.
`exemples/client-2026-09-17.json` : huit remplacements sur trois pages (titre 3.1, article 6, article 14, cellule de jours, trois montants centrés, paragraphe « Précisions » reflué sur six lignes). Verdict mesuré : `OK`, 0 pixel hors zones sur les six pages.
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
