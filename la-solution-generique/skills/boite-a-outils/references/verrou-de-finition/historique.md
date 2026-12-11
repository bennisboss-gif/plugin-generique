# verrou-de-finition : historique

Lignes retirées ou réécrites du corps `skills/verrou-de-finition/SKILL.md`, gardées mot pour mot pour le retour arrière. La règle en vigueur reste dans le corps ; ouvrir ce fichier seulement pour retrouver une forme antérieure.

## Contrôle d'un texte en seconde langue (classe A) (07/12/2026, corrections du lot 5)

Constat A du lot 5 (annexe `handoffs/audit-ecosysteme-competences/annexes/constats-lecture-lot5-2026-12-07.md`, section 3.2) : la ligne contrôlait le « texte français le long du filet », c'est-à-dire la seconde langue des brochures [societe] ; règle en vigueur : UNE SEULE LANGUE par livrable, celle du destinataire (`skills/[competence-privee]/SKILL.md`, section 2, ordre du 25/08/2026 ; charte de voix, `90ff658`). La ligne garde son texte et reçoit un jeton SUPERSÉDÉ. Ligne d'origine :

```text
- **Texte français le long du filet** (cas [societe]) : déjà cadré à ≈ 12 pt par `[competence-privee]` ; vérifier qu'une régénération ne l'a pas rabaissé.
```

## PDF figé régénéré sans fouille (non classé, traité comme A contre ARCHIVE-FIRST) (07/12/2026, corrections du lot 5)

Constat non classé du lot 5 (section 3.2) : un PDF figé sans source se régénérait « depuis une source reconstruite » sans chercher la source d'origine ; règle en vigueur : ARCHIVE-FIRST (G16 de `~/.claude/CLAUDE.md`, 24/07/2026). Jeton SUPERSÉDÉ inséré après « reconstruite, ». Ligne d'origine :

```text
- **PDF figé** sans source → pas de resserrement fin : régénérer depuis une source reconstruite, ou surimprimer / recomposer (esprit chirurgie PDF de `verrou-de-coherence`). Dire la limite, jamais un faux « c'est bon ».
```

## « Le détecteur », annoncé comme exécutable (classes D et F) (07/12/2026, corrections du lot 5)

Constats D et F du lot 5 (section 3.2) : aucun exécutable sous `skills/verrou-de-finition/` (`git ls-files` = SKILL.md seul) ; numpy absent du Python 3.14 de [noeud] (`skills/verrou-de-coherence/SKILL.md`, section Outils, mesuré le 03/09/2026). Les lignes gardent leur texte et reçoivent un jeton CORRIGÉ qui nomme les sondes réelles. Lignes d'origine :

```text
Hérité de `verrou-de-coherence` : aucune position, taille ou coupure ne se juge de mémoire ni à l'œil, on l'EXTRAIT par outil. Le détecteur rastérise et mesure (pymupdf + numpy), sort une **liste de défauts classés par sévérité** (bloquant → cosmétique), puis on corrige. Ce qu'il mesure au palier pagination + placement :
Détecteur, nouvel item **Aplat de page** : modal pixel hors texte et hors image, par zone, contre le token du canon ; l'écart est un défaut BLOQUANT (dérive de gabarit, pas friction) ; sur un livrable multi-parties il remonte à `verrou-de-coherence`, temps 4, qui aligne AVANT que la finition ne polisse. Test haiku-capable (une question fermée) : « La page rendue redonne-t-elle, au même endroit et en process frais, le même entier 0 à 255 que le token du canon ? » Non = on ne livre pas, on remonte. Sonde : `skills/verrou-de-coherence/sonder_canon_page.py <page.pdf> <n> --canon <canon.json>` (exit 1 sur écart ; banc `skills/verrou-de-coherence/test_sonder_canon_page.py`, cinq polarités vertes le 03/09/2026).
Premier module du **pack lisibilité v0.2** annoncé dans la note de fondation (la base pagination + placement étant éprouvée). Même ADN que le reste de la compétence : **mesurer, jamais juger à l'œil**, friction de lecture souveraine. Ici la friction visée est celle d'un lecteur **mal voyant, daltonien, âgé, ou sur un écran médiocre** : ce que le contenu n'a pas demandé mais que l'habillage impose. Référentiel = **WCAG 2.x niveau AA** (le palier visé par défaut ; AAA en option si demandé). Le détecteur (pymupdf + numpy, process frais) gagne ces mesures :
```

## Clôture : deux gardes, deux ensembles (classe B entre corps) (07/12/2026, corrections du lot 5)

Constats B du lot 5 (section 3.2) : pile à H/2 ±3 pt (ici, 29/09/2026 20 h 22) contre « Ligne basse, clôture » à 85,9 % H et tolérance max(3 pt ; 1,2 % H) du bloc dans `skills/canon-du-passe/SKILL.md`. Phrase ajoutée en fin de ligne (deux ensembles, la règle la plus récente gagne, écart routé en signal vers canon-du-passe). Ligne d'origine :

```text
- **Composition d'une page de clôture (gravé le 29/09/2026, l'humain 19h50 : « tout me semble pas bien centré, verrou de finition tu dors vraiment »)** : une garde de centrage juge TOUTE l'encre de la page, jamais le sous-ensemble que l'ordre a nommé. Une pile (logo, titre, sous-ligne, contact : tout ce qui est au-dessus de 0,90 H) se centre à H/2 ±3 pt, bloc → contact = logo → titre, chaque ligne à ±1 pt de l'axe W/2 (espace de fin des lignes interlettrées compensé), crédits en pied sur l'axe, fond sur la page réelle (pas de liseré). Sonde : `brochures/outils/bloc_logo_titre.py` composition_de_page / verifier_composition (G2 à G6), bloquante en V1 de `verifier_brochure_pdf.py` ; banc `brochures/outils/banc_composition_cloture.py`. Question fermée avant d'écrire « centré » : ma mesure a-t-elle porté sur toutes les lignes d'encre de la page ? Non = rien n'est vérifié. Leçon : `lessons/2026-09-29-une-page-se-juge-sur-toute-son-encre-une-pile-un-axe-un-centre.md`.
```

Ajout sans ligne d'origine (classe F, 07/12/2026) : la puce « Renvoi réciproque » après « Cas du texte sur image », vers la dette « G4 bis de CONTRASTE » de `skills/canon-du-passe/SKILL.md`.

## Relecture adverse du lot 5 (07/12/2026, corrections du lot 5)

Constat de la relecture adverse : le jeton CORRIGÉ du barème d'accessibilité affirmait qu'aucune sonde de contraste WCAG n'existait au dépôt et que le seul contrôle de luminance outillé était le plancher V8. Faux en partie : `skills/[competence-privee]/engine/qa_abg.py` définit `lum` et `contraste` (formule WCAG) et les applique à deux couleurs déclarées (critère `contraste`, seuil 4.5:1), pas au rastère ; `brochures/outils/gardes_fiches.py` contrôle aussi une luminance (G2, `LUM_MIN = 30`). Jeton réécrit : aucune sonde WCAG sur le RASTÈRE. Forme d'avant (HEAD du worktree, déjà jetonnée dans ce lot) :

```text
Premier module du **pack lisibilité v0.2** annoncé dans la note de fondation (la base pagination + placement étant éprouvée). Même ADN que le reste de la compétence : **mesurer, jamais juger à l'œil**, friction de lecture souveraine. Ici la friction visée est celle d'un lecteur **mal voyant, daltonien, âgé, ou sur un écran médiocre** : ce que le contenu n'a pas demandé mais que l'habillage impose. Référentiel = **WCAG 2.x niveau AA** (le palier visé par défaut ; AAA en option si demandé). Le détecteur (pymupdf + numpy, process frais) gagne ces mesures [CORRIGÉ le 07/12/2026 : aucune sonde de contraste WCAG n'existe au dépôt ; le seul contrôle de luminance outillé est le plancher photo V8 (≥ 30/255) de `brochures/outils/verifier_brochure_pdf.py`, qui n'est pas un ratio WCAG ; les ratios ci-dessous se calculent sur le rastère pymupdf (`get_pixmap`), sans numpy sur [noeud] (voir plus haut) ; source : `git ls-files`, 07/12/2026] :
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
