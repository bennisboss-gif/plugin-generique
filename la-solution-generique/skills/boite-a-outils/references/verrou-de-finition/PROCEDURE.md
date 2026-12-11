---
name: verrou-de-finition
portee: ouverte
description: >-
  Polish final mesuré d'un document livrable unique. Critère souverain : ne toucher QU'À ce qui augmente la
  friction de lecture, jamais l'identité/couleur/marque (fabrique-de-document), jamais le fond. Palier
  pagination + placement (deux pages, titre largué, ligne isolée, alignements, marges, équilibre). Module
  lisibilité v0.2 : accessibilité WCAG AA (contraste mesuré sur le rendu réel, tailles, alternatives images),
  échec de couleur de marque SIGNALÉ jamais corrigé en silence. MESURER jamais juger à l'œil (pymupdf + numpy),
  bon ajustement (saut de page, resserrement, réorganisation) jamais saut-ou-rien, re-mesurer jusqu'à stabilité,
  jugement gradué PAR PROFIL (agir/signaler/silence). S'AUTO-DÉCLENCHE quand on FINALISE un doc livrable.
  DÉCLENCHEURS EXPLICITES : 'verrou de finition', 'finis le doc', 'polish final' (oral 'pollich final'). Compose sans doubler
  verrou-de-coherence (inter-parties), image-fidele (canon), fabrique-de-document (préventif). Pré-prod : à
  valider au banc.
---

# Verrou de finition

## Note de fondation
Née le 22/06/26 du chantier de l'humain (council CT boosté + CRV complet). Besoin déclencheur : un document éparpillé entre deux pages « split le lecteur dans sa tête avant qu'il ait pu apprécier ». Au-delà des sauts de page, une discipline de polish final MESURÉE, qui JUGE le bon ajustement plutôt que d'appliquer une règle bête. Pour toute l'équipe, durable, sur des documents souvent professionnels. Palier de départ (pagination + placement) ; le pack lisibilité (typo fine, images, contraste) arrive en v0.2 une fois la base éprouvée sur de vrais docs. **Premier module v0.2 livré** : le barème d'accessibilité WCAG (contraste AA, tailles, alternatives images), voir plus bas ; la typo fine reste à venir dans ce même pack.

## Critère souverain : la friction de lecture, mesurée
Ne toucher QU'À ce qui augmente mesurablement la friction de lecture : ce qui force le lecteur à un effort que le contenu n'a pas demandé (un bloc coupé en deux, une veuve, un titre largué, un logo de travers). Jamais l'identité, la couleur, la marque (ça, c'est `fabrique-de-document`), jamais le fond (les mots). La forme au service de la lecture, point.

Corollaire dur : **un doc déjà propre ne se touche pas**. Un blanc qui AÈRE ne gêne pas la lecture (on n'y touche pas) ; un contenu ÉPARPILLÉ la gêne (on le répare). Un débordement voulu (image pleine page, fond perdu) n'est pas un défaut. Au doute sur un élément à enjeu, **signaler plutôt qu'agir** (le faux suspect de `verrou-de-coherence`, version intra-doc).

## Mesurer, jamais juger à l'œil : le détecteur
Hérité de `verrou-de-coherence` : aucune position, taille ou coupure ne se juge de mémoire ni à l'œil, on l'EXTRAIT par outil. Le détecteur rastérise et mesure (pymupdf + numpy), sort une **liste de défauts classés par sévérité** (bloquant → cosmétique), puis on corrige. [CORRIGÉ le 07/12/2026 : « le détecteur » n'est PAS un exécutable de cette compétence, `git ls-files skills/verrou-de-finition` ne rend que SKILL.md ; c'est la démarche ci-dessous, outillée par des sondes PARTIELLES qui existent ailleurs au dépôt : `brochures/outils/bloc_logo_titre.py` (bloc logo + titre sur son porteur, composition de la page de clôture), `brochures/outils/verifier_brochure_pdf.py` (contrôles V1 à V14 d'une brochure), `skills/verrou-de-coherence/sonder_canon_page.py` (fenêtre d'image, aplat de page), `skills/canon-du-passe/mesurer_canon.py` (positions d'un canon) ; les items sans sonde (bloc coupé, veuve, page bancale, marges) se mesurent par `get_text("dict")` et `get_pixmap` de pymupdf, et la liste classée par sévérité se dresse à partir de ces sorties. numpy est ABSENT du Python 3.14 de [noeud] (mesuré le 03/09/2026, `verrou-de-coherence` section Outils, sonde « zéro numpy ») : `mesurer_canon.py` (numpy + scipy) n'y tourne pas, `sonder_canon_page.py`, `bloc_logo_titre.py` et `verifier_brochure_pdf.py` (pymupdf, stdlib, PIL) n'en ont pas besoin.] Ce qu'il mesure au palier pagination + placement :

**Pagination** (ce que le CSS préventif ne rattrape pas au cas par cas) :
- **Bloc coupé** : un span ou un bloc atomique dont la bbox traverse la frontière de page (`get_text("dict")`, comparer y aux marges de page).
- **Titre largué** : un titre (ou eyebrow + intro) en bas de page séparé du corps qui le suit (keep-with-next non tenu).
- **Veuve / orpheline** : une ligne seule en haut ou en bas de page (comptage de lignes par bloc aux frontières).
- **Page bancale** : densité très déséquilibrée entre deux pages voisines (hauteur de contenu vs hauteur de page, `get_pixmap`), ou dernière page à une ou deux lignes.

**Placement** :
- **Composition d'une page de clôture (gravé le 29/09/2026, l'humain 19h50 : « tout me semble pas bien centré, verrou de finition tu dors vraiment »)** : une garde de centrage juge TOUTE l'encre de la page, jamais le sous-ensemble que l'ordre a nommé. Une pile (logo, titre, sous-ligne, contact : tout ce qui est au-dessus de 0,90 H) se centre à H/2 ±3 pt, bloc → contact = logo → titre, chaque ligne à ±1 pt de l'axe W/2 (espace de fin des lignes interlettrées compensé), crédits en pied sur l'axe, fond sur la page réelle (pas de liseré). Sonde : `brochures/outils/bloc_logo_titre.py` composition_de_page / verifier_composition (G2 à G6), bloquante en V1 de `verifier_brochure_pdf.py` ; banc `brochures/outils/banc_composition_cloture.py`. Question fermée avant d'écrire « centré » : ma mesure a-t-elle porté sur toutes les lignes d'encre de la page ? Non = rien n'est vérifié. Leçon : `lessons/2026-09-29-une-page-se-juge-sur-toute-son-encre-une-pile-un-axe-un-centre.md`. Deux gardes, deux ensembles, toutes deux bloquantes en V1 (`verifier_brochure_pdf.py`, appel `verifier_pdf` + `verifier_composition`) : le BLOC logo + titre + sous-ligne sur son porteur, |dy| ≤ max(3 pt ; 1,2 % de la hauteur du porteur) (`canon-du-passe`, greffe du 29/09/2026, commit `67947a164` de 19 h 20), et la PILE de toute l'encre au-dessus de 0,90 H à H/2 ±3 pt (cette garde, commit `a7539fa22` du 29/09/2026 à 20 h 22, la plus récente) ; une clôture livrée passe les deux. Écart au corps : la ligne « Ligne basse, clôture : centre (50 % W ; 85,9 % H), obligatoire » du premier canon de `canon-du-passe` (mesuré le 25/08/2026) contredit la pile, qui porte cette ligne avec le reste ; la règle datée la plus récente (29/09/2026) gagne, la ligne du canon porte son jeton SUPERSÉDÉ depuis le 07/12/2026 (`canon-du-passe`, tableau du premier canon) ; le canon JSON `skills/canon-du-passe/canon/paysage-photo-pleine-page.json` garde encore la ligne basse à 85,9 % H, écart routé à son propriétaire par signal du 07/12/2026.
- **Alignement** : écart des bords gauches / centres d'éléments censés s'aligner, en points. JAMAIS jugé dans l'absolu : contre un référentiel **inféré** (les autres éléments alignés, la grille, les marges). Au doute sur le référentiel, demander.
- **Marges incohérentes** : marges qui varient d'une page à l'autre sans raison.
- **Image** : étirée (ratio largeur/hauteur rendu vs source) ou de résolution effective trop basse (flou). Distinct d'`image-fidele` (le contenu de l'image) : ici c'est sa géométrie dans la page. La FENÊTRE dans laquelle l'image est posée n'est pas mesurée ici : elle est un token du canon, relevé par `verrou-de-coherence` (clip déclaré par `get_cdrawings(extended=True)`, champ `scissor`, confirmé au pixel, jamais la bbox de l'image qui déborde ; gravé le 02/09/2026, handoff 2026-09-01#4). La finition contrôle que l'image REMPLIT cette fenêtre sans étirement ni flou, pas où la fenêtre se trouve.

**Aplat de page (le fond au sens du peintre) : contrôlé au pixel sur chaque page produite (gravé le 02/09/2026 ; mesure du 01/09/2026, session Chat 2026-09-01#4, client Tables v12, chantier brochure-paris-client ; rejoué sur [noeud] le 03/09/2026 sur le v12 publié, sha b8ac8022).** Vocabulaire d'abord, parce que le mot est piégé dans cette compétence : « le fond » du critère souverain, ce sont les MOTS, intouchables ; ici il s'agit de l'APLAT de page, la couleur unie sous tout le reste. Le token d'aplat est DÉFINI par `verrou-de-coherence` (Outils : pixel modal hors texte et hors image, cinq zones, entier 0 à 255, process frais, `fill` déclaré noté en provenance ; le v12 sommaire déclare 0,9137 et rend 232, PyMuPDF tronque, mesuré le 03/09/2026 sur pymupdf 1.27.2.3 : 0.83 rend 211 par troncature là où l'arrondi attendrait 212). La finition ne le redéfinit pas, elle le CONTRÔLE : sur chaque page produite, pixel modal au même endroit, même entier, tolérance 0 ; un écart de 1 se SIGNALE (il vient d'un ColorSpace ou d'un flottant recopié, jamais de l'œil) et se corrige dans le MOTEUR, jamais par retouche de pixels : le moteur écrit son aplat comme `k/255` avec k l'entier du canon (rendre.py : `FOND_F = 211/255`), jamais un décimal, parce qu'un décimal se convertit selon le rasterizer. Verbatim du handoff 2026-09-01#4 : « le fond d'une page se mesure au pixel (v12 declare 0.8275, rend 211) ».
Détecteur, nouvel item **Aplat de page** [CORRIGÉ le 07/12/2026 : « détecteur » = la démarche de cette compétence, pas un exécutable ; pour cet item la sonde réelle est celle nommée en fin de paragraphe ; source : `git ls-files skills/verrou-de-finition`] : modal pixel hors texte et hors image, par zone, contre le token du canon ; l'écart est un défaut BLOQUANT (dérive de gabarit, pas friction) ; sur un livrable multi-parties il remonte à `verrou-de-coherence`, temps 4, qui aligne AVANT que la finition ne polisse. Test haiku-capable (une question fermée) : « La page rendue redonne-t-elle, au même endroit et en process frais, le même entier 0 à 255 que le token du canon ? » Non = on ne livre pas, on remonte. Sonde : `skills/verrou-de-coherence/sonder_canon_page.py <page.pdf> <n> --canon <canon.json>` (exit 1 sur écart ; banc `skills/verrou-de-coherence/test_sonder_canon_page.py`, cinq polarités vertes le 03/09/2026).

## Barème d'accessibilité (module du pack lisibilité v0.2)
Premier module du **pack lisibilité v0.2** annoncé dans la note de fondation (la base pagination + placement étant éprouvée). Même ADN que le reste de la compétence : **mesurer, jamais juger à l'œil**, friction de lecture souveraine. Ici la friction visée est celle d'un lecteur **mal voyant, daltonien, âgé, ou sur un écran médiocre** : ce que le contenu n'a pas demandé mais que l'habillage impose. Référentiel = **WCAG 2.x niveau AA** (le palier visé par défaut ; AAA en option si demandé). Le détecteur (pymupdf + numpy, process frais) gagne ces mesures [CORRIGÉ le 07/12/2026 : aucune sonde de contraste WCAG sur le RASTÈRE n'existe au dépôt ; `skills/[competence-privee]/engine/qa_abg.py` (fonctions `lum` et `contraste`, formule WCAG) calcule le ratio sur deux couleurs DÉCLARÉES (critère `contraste`, ≥ 4.5:1), jamais sur une image ; deux contrôles de luminance outillés, qui ne sont pas des ratios WCAG : le plancher photo V8 (≥ 30/255) de `brochures/outils/verifier_brochure_pdf.py` et la garde G2 (luminance moyenne ≥ 30/255, `LUM_MIN`) de `brochures/outils/gardes_fiches.py` ; les ratios ci-dessous se calculent sur le rastère pymupdf (`get_pixmap`), sans numpy sur [noeud] (voir plus haut) ; source : `git ls-files`, 07/12/2026] :

**Contraste (WCAG AA, mesuré jamais jugé)** :
- **Ratio de contraste** texte / fond, calculé sur la **luminance relative** WCAG (échantillonner la couleur réelle du glyphe et du fond derrière lui sur le rastère, jamais la valeur CSS supposée : un texte sur photo ou sur dégradé se mesure pixel par pixel).
- **Seuils AA** : **4.5:1** pour le texte courant ; **3:1** pour le grand texte (≥ 24 px, ou ≥ 18.66 px gras) et les éléments d'interface / pictogrammes porteurs de sens. (AAA si demandé : 7:1 et 4.5:1.)
- **Cas du texte sur image** (héros, scrim) : mesurer le **pire** point de la zone de texte, pas la moyenne ; un coin clair de la photo peut casser le ratio. (Note : sur les héros [societe] la doctrine `[competence-privee]` PROSCRIT déjà le texte sur photo ; ici on mesure les cas où il subsiste.)
- **Renvoi réciproque (07/12/2026)** : cette mesure du pire point répond à la dette « G4 bis de CONTRASTE » de `canon-du-passe` (section du bloc du logo : luminance de l'anneau or contre le fond sous le disque, sonde `mesurer_canon.py contraste` à écrire) ; tant que cette sonde n'existe pas, le contraste du médaillon reste jugé à la planche de G5 de `canon-du-passe`, et ce barème donne le seuil de référence (3:1 pour un élément graphique porteur de sens).
- **Ne jamais se fier à la couleur seule** pour porter une information (un état « rouge = erreur » sans libellé ni icône échoue WCAG 1.4.1) : signaler.

**Tailles et lisibilité** :
- **Taille de corps** : plancher de lecture confortable (≈ 9, 10 pt en print pro, davantage à l'écran) ; signaler tout texte sous le plancher du genre de doc. Distinct de la veuve/typo : ici c'est l'ergonomie, pas la mise en page.
- **Texte français le long du filet** (cas [societe]) : déjà cadré à ≈ 12 pt par `[competence-privee]` ; vérifier qu'une régénération ne l'a pas rabaissé. [SUPERSÉDÉ le 07/12/2026 pour « Texte français le long du filet » : ne plus contrôler un texte en seconde langue, il n'en existe plus ; règle en vigueur : UNE SEULE LANGUE par livrable, celle du destinataire, aucune phrase de l'autre langue sur la page (`[competence-privee]`, ordre du 25/08/2026 ; charte `work/greffe-voix-marque/charte-voix-societe-societe.md` ; contrôle V13 de `brochures/outils/verifier_brochure_pdf.py`) ; le plancher de taille de la ligne précédente vaut pour tout le texte]
- **Hauteur de ligne / interlignage** suffisant pour ne pas tasser les lignes ; **longueur de ligne** ni trop courte ni excessive (confort de balayage).

**Alternatives images (WCAG 1.1.1)** :
- Toute image **porteuse de sens** (carte d'itinéraire, photo d'établissement nommé, pictogramme informatif) doit avoir un **texte alternatif** dans le support qui le permet (HTML : `alt` ; PDF balisé : texte de remplacement / `/Alt`). Image **purement décorative** → `alt` vide / artefact, jamais un alt bruité.
- Sur un livrable destiné aussi au **numérique** (PDF balisé, page web), signaler les images sans alternative ; sur un print pur, le rappeler pour la déclinaison écran sans bloquer.

## Le mécanisme de décision (sauter, ou un autre ajustement)
Pour chaque défaut, choisir le levier du MOINS au PLUS intrusif :
1. Le bloc déborde de peu → micro-resserrement d'espacement pour le tenir sur la page courante.
2. Sinon → bascule entière à la page suivante (le saut de page).
3. Si ça crée un grand blanc gênant → réorganiser un élément voisin ou redimensionner une image pour rééquilibrer.

Critère d'arbitrage : le levier qui **réduit le plus la friction avec le moins de perturbation**, ET qui n'introduit AUCUN nouveau défaut. Deux gardes dures :
- **Plancher de lisibilité** : le resserrement a une limite ; au-delà, on bascule à la page suivante plutôt que d'écraser le texte en bouillie.
- **Boucle de re-mesure** : tout ajustement décale le reste et peut créer une veuve ailleurs. Donc mesurer → corriger → RE-MESURER → recommencer jusqu'à stabilité (zéro nouveau défaut). La vérification finale est une **convergence**, pas un check terminal unique.

**Défauts d'accessibilité : signaler avant d'agir (garde marque).** Un défaut de contraste se corrige souvent en changeant une **couleur**, or la couleur est l'identité/marque, hors du périmètre de friction pure (critère souverain : on ne touche jamais la marque). Donc, par défaut, un échec de contraste WCAG se **SIGNALE** (avec le ratio mesuré, le seuil visé et la cause), il ne se corrige pas en silence. On n'agit seul que sur les leviers **non identitaires** : remonter une taille de corps sous le plancher, ajouter un libellé là où la couleur portait seule l'info, poser un texte alternatif manquant. Un changement de teinte de marque = proposition à valider (`[competence-privee]` décide le seuil), jamais une retouche autonome.

## Cohésion conditionnelle
Une unité de lecture (bloc, encadré, fiche, image + sa légende) ne s'éparpille JAMAIS entre deux pages SI elle tient sur une page : `break-inside: avoid`, elle bascule entière. Si elle est plus grande qu'une page, la cohésion atomique est impossible (un `break-inside: avoid` sur un bloc trop grand produit un blanc systématique) : couper à une **frontière propre** (jamais au milieu d'une phrase ou d'un item), avec report d'en-tête pour un tableau. Blanc en bas toléré, contenu largué non.

## Jugement gradué par profil
Le seuil agir / signaler / silence ET le niveau de rapport se calent sur QUI produit (`[competence-privee]`) :
- **l'humain** : confiance haute. Agir sur les défauts nets, et RAPPORTER ce qui a été ajusté.
- **un proche** : montrer un avant/après visuel, sans jargon (clientèle / marketing, zéro défaut qui fait « cheap »).
- **un proche** : agir en silence, livrer propre, ne jamais l'embêter avec un choix technique.

Risque faible (insécable, micro-veuve, micro-alignement) → agir en silence pour tous. Enjeu (réorganiser, déplacer une image) → signaler ou demander selon le profil.

## Qualifier la source avant de promettre un levier
L'éventail d'ajustements DÉPEND de la source disponible :
- **Source dispo** (HTML / markdown / source du doc) → tous les leviers, on régénère propre.
- **PDF figé** sans source → pas de resserrement fin : régénérer depuis une source reconstruite, [SUPERSÉDÉ le 07/12/2026 pour « régénérer depuis une source reconstruite » d'emblée : ne plus reconstruire une source avant de l'avoir cherchée ; règle en vigueur : ARCHIVE-FIRST (G16 de `~/.claude/CLAUDE.md`, ordre du 24/07/2026) : fouiller soi-même à rebours l'archive La Solution (`chercher_archive`, compétence `rappel-archive`, `work/archive-conversationnelle/search.py`) puis le coffre à pièces (compétence `coffre-a-pieces`) ; source retrouvée = palier « Source dispo » ; confiance BASSE après fouille = marqueur `[ARCHIVE-FIRST: cherché <sources> à rebours, confiance BASSE]` et meilleur candidat daté, et seulement alors reconstruire] ou surimprimer / recomposer (esprit chirurgie PDF de `verrou-de-coherence`). Dire la limite, jamais un faux « c'est bon ».
- **Format non maîtrisé** (PSD calques, exotique, scanné) → mesurer ce qu'on peut, dire la limite exacte, proposer le palier. Best-effort honnête.

## Apprentissage des préférences (sous confirmation)
Deux étages, jamais une gravure spéculative (règle des deux occurrences, comme les dictionnaires de corrections) :
- **Par personne** : si l'humain tranche une fois un cas (ex. « ici je préfère un saut de page plutôt qu'un resserrement »), le RETENIR et ne plus reposer la question pour ce cas. Une préférence ne se fige qu'après confirmation.
- **Par genre de doc** : presets de finition par type (un contrat se finit autrement qu'une brochure : marges, interligne, sobriété). La compétence s'améliore à chaque doc.

Route la promotion d'une préférence durable via `skill-forge` / `memoire-gouvernance`, jamais gravée en dur ici.

## Rapport de finition (adaptatif)
Ce qui a été ajusté et pourquoi, calé sur le profil : détaillé pour l'humain, avant/après visuel pour un proche, rien pour un proche. C'est la condition pour faire confiance à un outil qui modifie une mise en page (l'utilisateur doit savoir ce qui a bougé). **Diagnostique, jamais un score-cible** : un chiffre flatte mais un doc « 9/10 » peut être froid ; la mesure localise un défaut, elle ne note pas le doc.

## Vérification finale par mesure (souverain)
Avant toute livraison : rastériser, mesurer, valider qu'aucun défaut ne subsiste et qu'aucun n'a été introduit. En **process frais** (le cache de glyphes de pymupdf produit des diffs fantômes selon l'ordre de rendu, leçon `verrou-de-coherence`). Aucune sortie sans ce passage.

## Structure des pages de synthèse : un contrôle typographique vert ne la contrôle pas (gravé le 17/09/2026)

Cas payé (agenda client, chantier brochure-paris-client, trois versions livrées d'affilée avec le même défaut) : le sommaire dérivait ses lignes de deux formes de créneau, « heure / NOM DU LIEU / catégorie » pour un lieu fixé, « heure / CATÉGORIE / lieux » pour un créneau à options ; lues à la suite, les lignes inversaient la nature de leur titre une fois sur deux. Chaque version portait un contrôle VERT : trois lignes par carte mesurées sur le PDF rendu, aperçus regardés pour la mise en page, gardes de budget et de cadratin. Aucun ne LISAIT la page. l'humain : « tu as inversé plusieurs fois la catégorie et le lieu [...] il n'y a eu aucun contrôle de ton travail ».

La classe : tout ce que ce détecteur mesure (lignes, gaps, aplat, tailles, images) est de la FORME ; la NATURE de ce qu'une cellule porte est de la STRUCTURE, et une page de synthèse (sommaire, tableau, planning, index) n'est juste que si chaque colonne porte la même nature sur toutes ses lignes. L'aperçu ne le voit pas : l'œil valide la mise en page et lit les titres comme des mots, pas comme des colonnes.

- **Question fermée** : « existe-t-il une ligne dont la cellule de titre n'appartient pas à l'ensemble fermé attendu pour cette colonne, ou dont la cellule de détail n'est pas un objet connu de la même nature que sur les autres lignes ? » OUI = défaut BLOQUANT, on ne livre pas.
- **Sonde** : texte de la page RENDUE (`fitz.open(pdf)[n].get_text()`), imprimé ligne par ligne, chaque triplet (petit libellé, titre, détail) comparé à la règle de structure écrite ; jamais la source, jamais l'aperçu.
- **Seuil** : zéro ligne hors structure ; zéro mot de service dans le rendu (TBC, « à confirmer », guide) : ce qui manque se dit dans le message d'envoi.
- **Câblage** : la règle de structure vit dans le bâtisseur comme une assertion qui rend le code 1 (exemple : `gardes()` de `brochures/src-paris/agenda/build.py`, titre = catégorie, détail = lieu connu, zéro TBC), jamais seulement dans la relecture.

Leçon : `lessons/2026-09-17-un-controle-typographique-vert-ne-controle-pas-la-structure-d-une-page-de-synthese.md`. Branche fine (agenda de séjour) : `[competence-privee]` § 7 bis.

## Contrôleur final (dernière passe avant de livrer)
Checklist explicite, un seul « non » bloque la livraison :
1. Critère friction respecté (rien touché hors friction de lecture).
2. Zéro défaut résiduel ET zéro défaut introduit (boucle de re-mesure convergée).
3. Source qualifiée, leviers cohérents avec elle.
4. Seuil et rapport calés sur le profil.
5. Vérif finale en process frais faite.
6. Aucun choix volontaire « corrigé » par erreur.
7. **Accessibilité (si le module v0.2 est sollicité)** : contrastes mesurés au seuil visé (AA par défaut), tailles au-dessus du plancher, alternatives images vérifiées sur les déclinaisons numériques. Les échecs identitaires (couleur de marque) sont SIGNALÉS, pas corrigés en silence.
8. **Structure des pages de synthèse (17/09/2026)** : sur le TEXTE RENDU de chaque sommaire, tableau ou planning, lu ligne par ligne, chaque colonne porte la même nature sur toutes les lignes, et aucun mot de service (TBC, guide) ne subsiste. Une ligne qui inverse deux natures = « non ».
9. **Blanc résiduel après un RETRAIT (17/09/2026)** : tout élément retiré d'une page (sous-ligne, bloc, carte) déclenche une re-mesure de la page, jamais un simple re-rendu. Sonde : sur le PDF rendu, le bas du dernier bloc de contenu de chaque page (hors folio et pied), en points ; seuil : un bas de contenu sous 75 % de la hauteur de page sur une page de grille = « non » (trou), on remonte la grille ou on donne la hauteur libre aux images avant de livrer. Cas payé : agenda client v18 à v22, sous-lignes retirées sur ordre, grille laissée à sa place, cinq versions livrées avec un trou sous le titre et des pages aux deux tiers vides ; l'humain : « verrou de finition se branlait les couilles là, il aurait dû sursauter pour repasser sur le document ».

## Frontières (compose, ne double pas)
- **`verrou-de-coherence`** = cohérence INTER-parties d'un ensemble (conformité à une référence validée). Verrou-de-finition = qualité INTRA-document. ADN commun « mesurer pas juger », objets disjoints. ORDRE sur un ensemble multi-parties : `verrou-de-coherence` D'ABORD (aligner les parties), finition ENSUITE (polir chaque page) ; sinon on polit une page qui va être réalignée. Objets partagés depuis le 02/09/2026 : l'APLAT de page et la FENÊTRE d'image sont des tokens de canon, DÉFINIS et relevés par le verrou de cohérence sur la référence (clip déclaré, champ `scissor`, confirmé au pixel ; pixel modal, fill en provenance) ; la finition les CONTRÔLE sur chaque page produite (items « Aplat de page » et « Image ») et remonte l'écart, elle ne les redéfinit jamais. Pour un gabarit [societe] figé, la valeur de référence est celle de `doctrine/formats-brochures-societe.md` section 3, confirmée, jamais re-découverte.
- **`image-fidele`** = l'image se lit comme la chose (le canon de l'OBJET). Finition = géométrie / netteté / placement de l'image DANS la page, pas son contenu. Séquence : `image-fidele` rend l'image, finition la place.
- **`fabrique-de-document`** = identité visuelle + pipeline + règles PRÉVENTIVES à la génération (CSS : keep-with-next, orphans, insécables) des docs maison. Finition = doctrine souveraine + passe CURATIVE sur TOUT doc (maison ou libre, source ou figé). Fabrique applique en amont, finition gouverne et rattrape en aval.
- **Module accessibilité vs une revue d'accessibilité large** : le barème WCAG ici est un **contrôle de finition MESURÉ sur un doc livrable précis** (contraste / tailles / alternatives, au rendu réel), dans l'ADN « mesurer pas juger ». Il ne remplace pas un audit d'accessibilité produit complet (navigation clavier, lecteurs d'écran, ARIA d'une UI) ; sur ce besoin, router vers la compétence dédiée. Frontière nette : finition = le livrable figé sur la page ; audit produit = le parcours interactif.
- **Revue d'une interface interactive (greffe du 07/12/2026)** : la « compétence dédiée » de la ligne ci-dessus est `[competence-privee]`, annexe `references/design.md`, sections 9 (revue d'interface avant publication), 10 (audit technique) et 11 (polir ou refondre). Méthode aspirée de `pbakaus/impeccable` (Apache-2.0, lu le 07/12/2026), sur ordre du 07/12/2026. Ses notes (heuristiques sur 40, audit sur 20) suivent une tendance d'une passe à l'autre ; elles n'entrent pas dans ce verrou, qui refuse le score-cible.

## Branchement
Auto-déclenchement **étroit** : quand on FINALISE un doc livrable. Garde-fou optionnel en bout de `fabrique-de-document` et de `[competence-privee]`. Pas partout, aux bons chokepoints.

## Honnêteté pré-prod
Le DESIGN est cohérent (vérifié au CRV). Restent de **grade prod**, à éprouver sur de vrais docs, jamais annoncés « vérifiés » : la précision du détecteur (faux positifs / négatifs), le calibrage exact des seuils de tolérance, l'efficacité de l'apprentissage. Le `banc-de-declenchement` teste le DÉCLENCHEMENT de la compétence, pas la justesse de la mesure (qui se valide en réel).

## Déclencheurs
Auto : on finalise un document livrable. Explicites : « verrou de finition », « finis le doc », « polish final ». Jamais si noyé dans un copier-coller. Pré-prod tant que non passé au `banc-de-declenchement`.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux** : « verrou de finition » (« vérou de finition », « verrou de fini sion »), « finis le doc », « polish final » (« pollich final », « polisse final »), et la plainte orale : « c'est sur deux pages », « c'est pas centré », « le titre est tout seul en bas ».
- **Sortie parlée** : le rapport de finition se dit selon le profil (l'humain : ce qui a bougé, en une ou deux phrases ; un proche : l'avant/après part en images côté machine ; un proche : rien) ; jamais un ratio de contraste, des coordonnées en points ni une liste de défauts lue.
- **Zéro autorisation** pour les leviers à faible risque (insécable, veuve, micro-alignement, saut de page) ; un échec de contraste sur une couleur de marque reste SIGNALÉ en une phrase, jamais corrigé en silence.
- **Travail de fond** : rastériser, mesurer, ajuster et re-mesurer jusqu'à stabilité en process frais part à un ouvrier côté machine (`spawn-cli-autonome`), qui livre le PDF fini avec son rapport et notifie.
- **Limite de l'outil d'attente** : la boucle de re-mesure dépasse son délai ; l'ouvrier va jusqu'à la convergence et livre lui-même, la voix lit ensuite le verdict du contrôleur final.
- « C'est fini, c'est propre » ne se prononce qu'après la vérification finale passée côté machine et LUE, jamais supposée.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.


<!-- greffe-fin-de-paragraphe-composee-2026-12-08 -->

## Une fin de paragraphe se compose, elle ne se subit pas (gravé le 08/12/2026)

_Leçon `lessons/2026-12-08-chat-18-brochure-societe-v10.md`, L2 ; candidate L7 du 17/09/2026, récurrence prouvée._

Dans un bloc à largeur fixe, une dernière ligne d'un ou deux mots (« transport. », « langues. ») se voit avant le
texte, et la coupe d'un nom propre (« New / York ») aussi. Deux gestes, mesurés sur le RENDU :
1. **Choisir la justification** : entre la largeur maximale et 100 pt de moins, garder le même nombre de lignes et
   prendre celle qui rend la dernière ligne la plus pleine ; seuil 0,33 de la ligne la plus longue. Fonction de
   référence : `composer()` de `[racine-locale]` (v10 [societe] : pire 0,41, médiane 0,8).
2. **Insécables** (U+00A0) dans les noms qui ne se coupent pas (« New York », « Côte d'Azur », « Fashion Weeks »,
   noms de maisons) et devant « : » ; le coupeur ne casse que sur l'espace ordinaire, le dessin pose une espace.
Question fermée avant livraison : chaque paragraphe rendu a-t-il une dernière ligne d'au moins un tiers de la plus
longue, et aucun nom propre coupé ? Non = recomposer, jamais réécrire pour remplir.
