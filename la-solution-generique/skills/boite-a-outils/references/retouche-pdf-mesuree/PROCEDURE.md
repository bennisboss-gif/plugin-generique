---
name: retouche-pdf-mesuree
description: "Retouche MESURÉE d'un PDF texte (contrat, devis, proforma, annexe) sans le regénérer : chaque ligne visée est rédigée puis réinsérée avec la même police (Calibri ou Carlito, mêmes métriques), la même taille et la même justification ; le reste du document est PROUVÉ intact au pixel près (0 pixel changé hors des zones retouchées), signatures, cachets et paraphes conservés. Moteur déterministe engine/retouche_pdf.py piloté par un spec JSON (page, texte trouvé, texte de remplacement) : coût local, zéro token pour la mécanique, un petit modèle remplit le spec. S'AUTO-DÉCLENCHE dès qu'il faut changer quelques mots, jours, dates ou montants dans un PDF existant dont on n'a pas la source Word. DÉCLENCHEURS : 'retouche le pdf', 'modifie le contrat', 'change le tarif dans le pdf', 'corrige la date du contrat'. Jamais noyé dans un copier-coller. COMPOSE : [competence-privee] garde les factures et proformas [societe], fabrique-de-document regénère quand la source existe."
---

# Retouche PDF mesurée

## Pourquoi cette compétence existe

Cas fondateurs : contrat de voiturier client (16/09/2026) et contrat client (17/09/2026). La demande tenait en trois lignes (jours ajoutés, forfait, date de début), la réponse a coûté plus de 15 minutes parce que la mécanique a été refaite à la main à chaque fois. La mécanique est maintenant un script ; le seul travail qui reste est de remplir un spec JSON en lisant le PDF.

Elle vaut pour tout PDF dont le texte est sélectionnable et dont on n'a pas la source Word. Un scan (texte non sélectionnable) est hors périmètre : `page.get_text()` vide = refus, on route vers fabrique-de-document (regénérer) ou vers un avenant. [SUPERSÉDÉ le 07/12/2026 pour « on route vers fabrique-de-document (regénérer) » et « dont on n'a pas la source Word » posés d'emblée : ne plus regénérer ni déclarer la source absente avant de l'avoir cherchée ; le périmètre reste, la fouille vient avant ; règle en vigueur : ARCHIVE-FIRST (G16 de `~/.claude/CLAUDE.md`, volet L2, ordre du 24/07/2026) : fouiller soi-même à rebours l'archive La Solution (`chercher_archive`, compétence `rappel-archive`, `work/archive-conversationnelle/search.py`) puis le coffre à pièces (compétence `coffre-a-pieces`), pour la source Word ou l'artefact validé ; source retrouvée = fabrique-de-document regénère depuis elle (description, « COMPOSE ») ; confiance BASSE après fouille = marqueur `[ARCHIVE-FIRST: cherché <sources> à rebours, confiance BASSE]` et meilleur candidat daté, et seulement alors regénérer ou passer par un avenant]

Les factures et proformas [societe] et [societe] vont à `[competence-privee]` (sa description, `skills/[competence-privee]/SKILL.md` l. 3) ; la retouche vaut pour les autres PDF, proformas comprises (ajout du 07/12/2026, constat B du lot 5).

## Les gestes, dans l'ordre

1. Vérifier que le PDF est du texte : `python -c "import pymupdf;print(len(pymupdf.open('in.pdf')[0].get_text()))"` rend un nombre > 0. Zéro = scan = hors périmètre.
2. Écrire `spec.json` : `source`, `sortie`, et une entrée par changement avec `page` (1 = première page), `trouve` (texte exact tel qu'il se lit dans le PDF) et `par` (texte de remplacement). Trois formes :
   - ligne simple : `{"page": 2, "trouve": "les jeudi, vendredi et samedi", "par": "du lundi au samedi"}` ; le script détecte seul si la ligne est justifiée et la re-justifie, sinon il la laisse alignée à gauche ;
   - cellule de tableau centrée : ajouter `"centre": true` ;
   - paragraphe qui doit être reflué (le changement déplace les coupures de ligne) : `{"page": 6, "trouve": "<début de la première ligne>", "lignes": 6, "remplace": [["ancien", "nouveau"], ["1er septembre", "11 septembre"]]}` ; `lignes` = nombre de lignes du paragraphe à partir de la ligne trouvée.
3. Lancer le script par son chemin dans le dossier de cette compétence (`skills/retouche-pdf-mesuree/` au dépôt), depuis le dossier où vivent le PDF et le spec : `python "<dossier de base de cette compétence>/engine/retouche_pdf.py" spec.json`. `source` et `sortie` du spec se lisent depuis le dossier courant (`engine/retouche_pdf.py` l. 109 et 184 ouvrent `spec["source"]` et écrivent `spec["sortie"]` tels quels). [CORRIGÉ le 07/12/2026 : la forme d'avant, `python engine/retouche_pdf.py spec.json`, ne disait pas d'où partir ; source : `git ls-files skills/retouche-pdf-mesuree`]
4. Lire la première ligne de sortie, elle commence par un des trois mots et rien d'autre ne compte :
   - `OK` : la preuve pixel est à zéro hors zones, livrer ;
   - `ERREUR page N : k ligne(s) contiennent …` : `trouve` n'est pas unique sur la page, l'allonger avec les mots voisins, relancer ;
   - `ERREUR page N : la ligne déborde de X pt` : le texte de remplacement ne tient pas sur la ligne, prendre une formulation plus courte (« du lundi au samedi » à la place de l'énumération des six jours), relancer ;
   - `ERREUR page N : le paragraphe passerait de A à B lignes` : raccourcir le texte, relancer ;
   - `ERREUR … pixels changés HORS zones` : ne pas livrer, un élément étranger a bougé, lire les coordonnées données et ouvrir un incident ;
   - `GARDE …` : dépendance absente (pymupdf, numpy, police Calibri ou Carlito), l'installer, relancer.
5. Contrôle visuel des zones seulement : rendre un crop de chaque zone retouchée (`page.get_pixmap(dpi=170, clip=Rect(...))`) et le regarder. Le reste de la page est déjà prouvé par le script. Le regard ne juge pas seul la zone (`verrou-de-finition` l. 27-28 : aucune position ne se juge à l'œil, on l'extrait par outil) : sur la sortie, `page.get_text("dict")` redonne la boîte de la ligne retouchée, son bord droit visible se remesure contre celui de la colonne pour une ligne justifiée, son centre contre celui de la cellule d'origine pour une cellule centrée (ajout du 07/12/2026, recommandé du lot 5).
6. Livrer le PDF de sortie et dire, en une ligne par zone, ce qui a changé, puis la preuve : « 0 pixel changé hors des N zones ».

## Règles gravées par les cas fondateurs

- `trouve` doit être unique sur sa page. Deux occurrences = le script refuse. On allonge le texte cherché, on ne devine pas.
- Une énumération qui ne tient pas sur la ligne se remplace par sa forme courte (« du lundi au samedi »). L'énumération explicite va dans l'article où elle tient (article 6 des contrats [societe]) ou dans un avenant, jamais en décalant la page.
- Quand les jours de service changent, le forfait mensuel change dans la même proportion (3 jours à 700 € donnent 6 jours à 1 400 €). C'est une décision d'argent : on l'applique en pilote et on la dit en une ligne, elle se remplace en un geste si le chiffre est autre.
- Une date de prise d'effet en cours de mois s'accompagne d'une règle de prorata. Les contrats [societe] récents l'ont déjà à l'article 7 (« Mois incomplet ») ; les anciens ne l'ont pas, on l'ajoute alors en fin d'annexe, où il y a de la place.
- Qui émet le document retouché (contrat [societe], devis ou annexe [societe]) : `[competence-privee]` le tranche, avec sa table du geste 2 ; une retouche qui touche un nom de maison, un bloc émetteur ou une mention d'entité passe par elle, et « [societe] / [societe] » n'est jamais une marque (ajout du 07/12/2026, constat F du lot 5).
- Signatures, cachets et paraphes sont des images ou du texte hors zones : le script ne les touche pas (`PDF_REDACT_IMAGE_NONE`, `PDF_REDACT_LINE_ART_NONE`). Un sceau cryptographique DocuSign (`/ByteRange` présent dans le fichier) est invalidé par toute modification : le dire en une ligne. Un envelope PDF DocuSign téléchargé n'en porte généralement pas (0 ByteRange sur le cas du 16/09).
- Les espaces insécables (U+00A0, U+202F) sont normalisés au repérage : on écrit `trouve` avec des espaces ordinaires.
- Le bord droit d'une ligne justifiée est le bord VISIBLE (bbox moins les espaces finaux), pas le bord de la boîte ; c'est lui que le script reprend pour aligner.

## Dépendances

`pip install pymupdf numpy` ; police Calibri (Windows) ou Carlito (`fonts-crosextra-carlito` sur Debian/Ubuntu), métriques identiques. Rien d'autre, rien en ligne : tout tourne en local.

Limite mesurée dans le code (ajout du 07/12/2026, constat F du lot 5) : le moteur écrit TOUJOURS en Calibri ou Carlito dans la zone retouchée. `engine/retouche_pdf.py` l. 34-37 ne déclare que ces deux familles, et `trouver_police` (l. 41-53) ne lit dans le nom de police d'origine que le gras et l'italique, sans contrôler la famille ; la ligne `OK` rapporte la police UTILISÉE (`"police"`, l. 187), pas celle d'origine. Sur un PDF dans une autre famille, par exemple un export [societe] en Helvetica (`skills/[competence-privee]/SKILL.md` l. 304 et 326), la zone retouchée change de police, et la preuve pixel, qui ne porte que hors zones, ne le voit pas. La promesse « même police » ne vaut donc que pour un PDF d'origine en Calibri ou Carlito : lire le nom de police des spans visés (`page.get_text("dict")`, clé `font`) avant d'écrire le spec, et si la famille est autre, le dire en une ligne avant de livrer.

## Exemple complet

`skills/retouche-pdf-mesuree/exemples/client-2026-09-17.json` (chemin au dépôt, corrigé le 07/12/2026 : il était écrit relatif au dossier de la compétence) : huit remplacements sur trois pages (titre 3.1, article 6, article 14, cellule de jours, trois montants centrés, paragraphe « Précisions » reflué sur six lignes). Verdict mesuré : `OK`, 0 pixel hors zones sur les six pages.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « retouche le PDF » arrive souvent en « retouche le pédéef », « retouche le P D F » ; « modifie le contrat », « change le tarif », « corrige la date du contrat » passent tels quels. Les montants et dates dictés (« mille quatre cents euros », « le onze septembre ») se normalisent dans le champ `par` du spec à la graphie du PDF (« 1 400 € », « 11 septembre »).
- **Sortie.** Ni le spec JSON, ni la ligne `OK` ou `ERREUR`, ni les coordonnées ne se lisent. La voix dit une phrase par zone retouchée et la preuve en mots (« rien d'autre n'a bougé dans le document ») ; le PDF retouché part côté machine (dossier de livraison, notification) et la voix dit où le trouver.
- **Sans demander.** Allonger un `trouve` non unique, raccourcir une formulation qui déborde (« du lundi au samedi »), ajuster le forfait au prorata des jours : gestes du corps, faits sans « je peux ? ». Un montant ambigu à l'oral (« quatorze cents » ou « quatre cents ») se répète en clair dans la phrase de restitution, jamais en question préalable.
- **Travail de fond.** Lecture du PDF, spec, script et contrôle visuel des zones tournent côté machine ; si le PDF n'est pas dans le conteneur de la conversation, la retouche part à un ouvrier (`spawn-cli-autonome`) qui va jusqu'à `OK` et dépose le fichier avec sa preuve.
- **Attente.** Jamais « j'attends le verdict du script puis j'écris la suite » : après expiration de l'outil d'attente, seule la lecture marche. L'ouvrier écrit et livre lui-même ; la voix ne fait que lire le verdict.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
