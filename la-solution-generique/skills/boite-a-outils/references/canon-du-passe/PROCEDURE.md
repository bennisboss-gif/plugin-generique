---
name: canon-du-passe
description: "Canon du passé : gate déterministe qui fixe la POSITION et la LISTE des éléments de la couverture et de la dernière page d'un livrable [societe] ou [societe] en les MESURANT sur la référence validée du même genre (sonde mesurer_canon.py : structure du PDF ou pixels), jamais à l'œil, jamais par grille : absent de la référence = RETIRÉ, côté opposé au sujet, planche avant pose, re-mesure du rendu à ±0,5 point, écarts journalisés pour veto. Née de deux régressions payées sur client (25/08/2026). S'AUTO-DÉCLENCHE dès qu'on pose, déplace ou discute un bloc de couverture, un médaillon, un titre, un filet, une ligne ou un texte de cover ou de dernière page d'une brochure [societe] ou [societe], et avant tout rendu d'une cover ou d'une clôture. DÉCLENCHEURS : 'canon du passé', 'pose au canon', 'mesure le canon', 'où mettre le bloc', 'standards à écarter'. Jamais sur les pages intérieures ([competence-privee] §1 bis), jamais si noyé dans un copier-coller."
---

# Canon du passé

La vérité d'une couverture et d'une dernière page est dans le PASSÉ VALIDÉ : elle se MESURE sur la
référence du même genre, et tout élément absent de cette référence se retire. Le bloc (médaillon,
filet, titre, sous-ligne) se pose dans la colonne OPPOSÉE au sujet de la photo, même géométrie en
miroir. Rien ne se pose à l'œil, rien ne se pose par grille, rien ne s'ajoute parce que « ça fait
luxe ». [CORRIGÉ le 07/12/2026 : « à l'œil » vise la POSE ; la planche de G5 vient APRÈS la mesure (G1 à G4 : référence, canon mesuré, liste blanche, ratio de côté) et n'y répond qu'à des questions fermées OUI/NON par côté, elle ne fixe ni position ni taille ; source : G2 à G5 ci-dessous, et `verrou-de-finition` « Mesurer, jamais juger à l'œil »]

Née de deux régressions payées sur client (session Chat 2026-08-25#12 puis #15) :
1. Le bloc de couverture a été posé deux fois par une méthode locale (grille 6x4 « cellule la plus
   sombre », puis planche de candidats lue à l'œil) : sur le mur du quai, puis sur un bateau.
2. Une accroche de clôture (« Your Paris, arranged » et son paragraphe), une ligne de marque
   « [societe] » et un « Paris · 2026 » en clair sont revenus sur la cover et la clôture alors
   qu'aucune référence validée n'en porte. Ordre : les standards à écarter et à appliquer se
   lisent là où est la vérité 98 % du temps, dans le passé.
Leçon au dépôt : `lessons/2026-08-25-le-canon-d-une-couverture-se-mesure-sur-le-passe-valide.md`.

## Périmètre, et ce que tient chaque voisine

- Ici : couverture (page 1) et clôture (dernière page) d'une brochure [societe] ou [societe] :
  QUELS éléments, à QUELLE position, de QUEL côté.
- `[competence-privee]` : recette de marque, capsule et filet des pages intérieures (§1 bis),
  sourçage photo (§12), langue unique (§2). Son §12 (greffe du 25/08#15) pointe ici. [CORRIGÉ le 07/12/2026 : la greffe et le pointeur ont été posés par la session Chat 2026-08-25#16 ; le #15 est la session du skill-check qui a décidé la forge (Mode B) ; source : commit `70a5c1b4a` (« Session Chat 2026-08-25#16 ») et `[competence-privee]` §12, ligne « Ces gestes vivent depuis le 25/08/2026 (session Chat 2026-08-25#16) »]
- `verrou-de-coherence` : cohérence des tokens entre les volumes d'une même collection.
- `image-fidele` : fidélité d'une image au canon d'un OBJET (un plat, un lieu). Ici le canon est une
  MISE EN PAGE validée, pas une image.
- `[competence-privee]` : QUI émet. Ici, OÙ et QUOI sur la cover.

## Les sept gestes, chacun une question fermée avec sa sonde et son seuil

Sonde unique : `skills/canon-du-passe/mesurer_canon.py` (PyMuPDF, numpy, scipy) [CORRIGÉ le 07/12/2026 : numpy est ABSENT du Python 3.14 de [noeud] (mesuré le 03/09/2026, `verrou-de-coherence`, paragraphe « Fenêtre d'image et aplat d'un canon », sonde « zéro numpy ») ; `mesurer_canon.py` importe numpy et scipy en tête (l. 39 et 45), aucun de ses trois verbes n'y tourne ; sur [noeud], la mesure se joue sur un nœud qui porte numpy et scipy, ou après leur installation]. Deux modes, choisis
par la STRUCTURE de la page et jamais par le nom du fichier : une page aplatie (une image pleine page,
aucun texte) se mesure par PIXELS, rendu à 1923 px de large ; une page portant des objets (texte
vectoriel, image du médaillon, filet dessiné) se mesure par la STRUCTURE du PDF, positions exactes,
aucun seuil de couleur. Mesuré le 25/08/2026 : le mode pixels ne voit pas le médaillon sur la cover
v5 de Paris (photo au couchant, tout le fond passe le masque or) ; le mode structure la lit au dixième.
Canons : `skills/canon-du-passe/canon/<genre>.json`. Écarts d'un chantier : `<src>/canon_ecarts.json`.

Chaque geste tient en trois lignes fixes : une QUESTION FERMÉE (réponse OUI ou NON, ou un mot d'une
liste fermée), une SONDE (la commande ou le fichier qui donne la réponse), un SEUIL (le chiffre qui
tranche). Un geste sans ces trois lignes n'est pas un geste, c'est une opinion.

### G1 : le genre et sa référence

- Question fermée : le fichier `skills/canon-du-passe/canon/<genre>.json` existe-t-il pour le genre du livrable ?
- Sonde : `ls skills/canon-du-passe/canon/` ; le genre = format de page (ex. 1092 x 630 pt) + type de couverture (ex. photo pleine page, médaillon or, textes blancs).
- Seuil : 1 fichier trouvé = ce canon fait foi, aller à G3. 0 fichier = choisir la référence : le livrable VALIDÉ le plus récent du même genre dans `brochures/` au dépôt (validé = présent dans `brochures/SHA256SUMS.txt` ET sans veto ouvert dans le dernier handoff de sa collection), plus 1 référence de CONTRÔLE ; 0 référence validée du genre = STOP, on ne pose rien à l'œil, on demande à l'humain quelle référence valide (le seul cas où l'on demande) [SUPERSÉDÉ le 07/12/2026 pour « on demande à l'humain quelle référence valide » d'emblée : ne plus demander avant d'avoir fouillé soi-même ; règle en vigueur : ARCHIVE-FIRST (G16 de `~/.claude/CLAUDE.md`, ordre du 24/07/2026) : fouiller à rebours l'archive La Solution (`chercher_archive`, compétence `rappel-archive`, `work/archive-conversationnelle/search.py`) puis le coffre à pièces (compétence `coffre-a-pieces`) ; référence retrouvée ET validée au sens ci-dessus = G2 ; confiance BASSE après fouille = marqueur `[ARCHIVE-FIRST: cherché <sources> à rebours, confiance BASSE]`, meilleur candidat daté, puis seulement la question précise à l'humain, reçus de fouille joints ; le STOP de pose tient jusque-là]. Puis G2.

Premier genre : `paysage-photo-pleine-page` (1092 x 630 pt, photo pleine page, médaillon or, textes blancs).

### G2 : mesurer, jamais estimer

- Question fermée : la commande `mesure` a-t-elle été lancée sur la référence ET sur le contrôle, et le JSON écrit porte-t-il les 5 clés `reference_canon`, `reference_controle`, `obligatoire`, `facultatif`, `tolerance_points` ?
- Sonde :
  ```
  python skills/canon-du-passe/mesurer_canon.py mesure brochures/<reference>.pdf --json skills/canon-du-passe/canon/<genre>.json
  python skills/canon-du-passe/mesurer_canon.py mesure brochures/<controle>.pdf
  ```
  Les positions sortent en fractions de page (cx, larg, diam en % de la largeur ; cy, haut en % de la hauteur).
- Seuil : 5 clés présentes = canon écrit, aller à G3 ; 1 clé manquante = pas de canon, rien ne se pose. Règles de remplissage, sans jugement : un élément présent sur les 2 fichiers = `obligatoire` ; présent sur 1 seul = `facultatif` (admis, jamais exigé) ; un élément que la sonde ne trouve pas sur la référence = ABSENT, jamais « à deviner » ; un écart > 1,0 point entre référence et contrôle se journalise dans `reference_controle.ecarts_vs_canon` et c'est la référence la plus récente qui fait canon ; `tolerance_points` = 0,5.

### G3 : la liste blanche

- Question fermée : pour CHAQUE élément prévu sur la cover et sur la clôture du livrable, sa clé (`medaillon`, `filet`, `titre`, `sousligne`, `lignebasse`, `bande_basse`) figure-t-elle dans la liste `obligatoire` ou `facultatif` de la page correspondante du canon `<genre>.json` ?
- Sonde : le canon `<genre>.json` (clés `cover` et `cloture`) et, pour un PDF déjà rendu, `mesurer_canon.py compare` qui liste chaque rangée HORS CANON.
- Seuil : OUI = posé à la position du canon. NON = RETIRÉ, sauf 2 exceptions et aucune autre : (1) un ordre explicite de l'humain cité avec sa date, (2) une ligne `ÉCART POUR VETO : <élément> : <raison>` dans le handoff de la session. Chaque exception s'écrit AUSSI dans `<src>/canon_ecarts.json` (clé `<page>.<élément>` ou `<page>.contient:<motif>`, puis ` : ` et la raison) : c'est ce fichier que G6 lit. 0 élément hors liste blanche sans cette ligne.

Le titre de couverture est le VOLUME (« TABLES », « CULTURAL SPOTS ») quand la collection en compte
plusieurs ; le nom de la collection va en clôture dans le style du titre.

### G4 : le côté, par la colonne opposée au sujet

- Question fermée : le ratio des écarts-types de luminance sous le médaillon (droite = position du canon, gauche = miroir) est-il >= 1,5 ?
- Sonde : `python skills/canon-du-passe/mesurer_canon.py cote <cover.jpg> --canon skills/canon-du-passe/canon/<genre>.json` (rend right, left, ratio, et COTE).
- Seuil : ratio >= 1,5 = le côté au plus faible écart-type, écrit dans `data.json` (`side` = right ou left). ratio < 1,5 = COTE : PLANCHE, c'est G5 qui tranche entre les deux.

Le passé applique cette règle sans la dire : yacht à gauche, bloc à droite (Riviera, ratio 1,56) ;
village en bas à gauche, bloc en haut à droite ([collection]) ; Notre-Dame à droite, bloc à gauche (Paris v5).

### G5 : la planche avant toute pose

- Question fermée : le fichier de planche (cover au canon ET en miroir, plus la clôture) existe-t-il sur le disque, et son chemin est-il écrit dans le handoff AVANT la ligne qui fixe `side` dans `data.json` ?
- Sonde : le fichier planche (pour client : `brochures/src-paris/planche_canon.py`, sortie `planche_canon.jpg`) et son chemin écrit dans le handoff sous « planche regardée : <chemin> ».
- Seuil : NON = pas de pose. OUI = une seule lecture de la planche, à réponse OUI ou NON par côté : un pixel du médaillon ou du titre tombe-t-il sur une arête du sujet, un visage, ou un mot lisible de la photo ? NON sur 1 côté seulement = ce côté. NON sur les 2 côtés = le côté rendu par G4. OUI sur les 2 côtés = cette photo ne se pose pas au canon : elle reste candidate, sa raison est journalisée dans le handoff, et l'humain tranche (cas de la fenêtre à lanterne du 25/08).

### G6 : re-mesurer le rendu, sinon rien n'est livré

- Question fermée : la sonde rend-elle `VERDICT : CONFORME` (code de sortie 0) sur le PDF rendu ?
- Sonde : `python skills/canon-du-passe/mesurer_canon.py compare skills/canon-du-passe/canon/<genre>.json out/<livrable>.pdf --ecarts <src>/canon_ecarts.json`
- Seuil : chaque élément `obligatoire` présent et à ±0,5 point de % de page du canon (cx admis en miroir : 100 - cx) ; en mode structure, 0 texte, titre ou filet hors canon non listé dans `canon_ecarts.json`. 1 seul FAIL (code 1) = NON LIVRÉ : corriger le moteur, re-rendre, re-mesurer. Un élément `facultatif` absent ne compte pas ; présent, il est mesuré comme les autres. Un élément listé dans `canon_ecarts.json` sort en `veto`, jamais en FAIL : il attend l'humain (G7).

Mesuré sur client v5 le 25/08/2026 : cover CONFORME en miroir (7 valeurs sur 7 à ±0,1) ;
clôture : titre, contact et crédits admis sous veto, ligne PARIS · MMXXVI à 69,5 % H journalisée
(canon 85,9), et UN vrai FAIL, un filet en clôture qu'aucune référence ne porte : retiré en v6.

### G7 : journaliser pour veto, jamais décider en silence

- Question fermée : chaque exception de G3 et chaque photo refusée en G5 figure-t-elle dans le handoff de la session sous « Vetos ouverts », avec son artefact (chemin publié) et son statut ?
- Sonde : `grep -c "Vetos ouverts" handoffs/<chantier>/<handoff>.md` et le compte des entrées de `<src>/canon_ecarts.json`.
- Seuil : compte du handoff = compte de `canon_ecarts.json`, sinon le handoff est incomplet et rien n'est livré. Silence de l'humain = l'état tient. Veto = une version N+1 chirurgicale sur la seule page touchée, re-mesurée par G6.

## Premier canon : `paysage-photo-pleine-page` (mesuré le 25/08/2026)

Référence canon : `brochures/Client_societe_v4_1.pdf`. Contrôle : `brochures/Client_Tables_societe_v3.pdf`. [CORRIGÉ le 07/12/2026 : ces deux PDF ne sont PAS au dépôt (`git ls-files brochures | grep -i Client` : 49 fichiers, aucun des deux ; `git log --all` sur les deux chemins : vide, jamais versionnés) ni dans `brochures/SHA256SUMS.txt` (`grep -c` : 0 et 0), rejoué le 07/12/2026 ; ils ne satisfont donc pas la définition « validé » de G1, et la mesure G2 du 25/08/2026 ne se rejoue pas depuis le dépôt ; fouille du 07/12/2026 (`chercher_archive` à rebours, disque de [noeud] sous `[racine-locale]`) : octets non retrouvés, confiance BASSE ; les chiffres du tableau restent ceux mesurés le 25/08/2026 (commit `70a5c1b4a`)]
Fichier : `skills/canon-du-passe/canon/paysage-photo-pleine-page.json`. Porteur exécutable côté moteur :
dict `CANON` de `brochures/src-paris/generer.py` (v5). Rendu de mesure : 1923 px de large.

| Élément | Position (référence canon) | Taille | Statut |
|---|---|---|---|
| Médaillon [societe], cover | centre (74,3 % W ; 36,6 % H) | diamètre 10,2 % W | obligatoire |
| Filet fin blanc, cover | centre y 68,6 % H, sur l'axe du médaillon | largeur 18,9 % W, 3 px au rendu | facultatif (absent du contrôle) |
| Titre, cover | centre y 73,4 % H, sur l'axe | hauteur 2,0 % H ; capitales, dernier mot en gras, blanc ~96 % | obligatoire |
| Sous-ligne, cover | centre y 77,5 % H, sur l'axe | hauteur 0,8 % H ; capitales interlettrées, blanc 55 à 70 %, géographie · millésime romain | obligatoire |
| Médaillon, clôture | SUPERSÉDÉ le 29/09/2026 (ordre) : plus de position propre au médaillon, c'est le BLOC logo + titre + sous-ligne dont l'ENCRE se centre sur la page (le médaillon tombe à ≈ 45,9 % H sur Paris v42) ; mesure `brochures/outils/bloc_logo_titre.py` | diamètre 10,2 % W | obligatoire |
| Ligne basse, clôture | centre (50 % W ; 85,9 % H) [SUPERSÉDÉ le 07/12/2026 pour la position « 85,9 % H » exigée à cette ligne : ne plus poser ni exiger la ligne basse à 85,9 % H ; règle en vigueur : sur une page de clôture, la PILE de toute l'encre au-dessus de 0,90 H (logo, titre, sous-ligne, contact, et cette ligne qui y tombe) se centre à H/2 ±3 pt, chaque ligne à ±1 pt de l'axe W/2 (`verrou-de-finition`, « Composition d'une page de clôture », ordre du 29/09/2026 19 h 50, commit `a7539fa22` ; sonde `brochures/outils/bloc_logo_titre.py`, `TOL_PILE_Y = 3.0`), plus récente que la mesure du 25/08/2026 ; la présence de la ligne reste obligatoire] | hauteur 0,6 % H ; capitales interlettrées (PARIS · RIVIERA · MMXXVI) | obligatoire |
| Bande de pied claire | y0 97,6 % H, pleine largeur | hauteur 2,4 % H | obligatoire (présente sur les deux) |

Écarts du contrôle ([collection] v3) journalisés : pas de filet ; titre 72,2 ; sous-ligne 76,8 ;
ligne basse 85,3 ; médaillon 10,4. Le 25/08#15 avait lu « géométrie identique » à l'œil sur les
deux : la sonde dit autre chose sur 4 valeurs sur 11. C'est exactement pourquoi on mesure.

Ce que les références NE portent PAS, donc ce qui se retire (G3) : ligne de marque « [societe] »
sur la cover ; millésime en chiffres arabes en clair ; titre en seconde langue ; accroche de clôture ;
paragraphe de clôture. Écart sous veto sur client v5 : bloc contact (3 lignes) gardé en
clôture ; « PARIS · MMXXVI » gardé sur la cover.

## Ce que la sonde fait, et ce qu'elle ne fait pas

- Mode structure (PDF rendu) : médaillon = image carrée de 6 à 14 % W ; filet = rectangle plein de moins
  de 3 pt de haut et de 8 à 40 % W ; rangées de texte = spans groupés à ±0,3 % H ; titre de cover = la
  rangée de plus grande taille ; ligne basse de clôture = la rangée qui porte un millésime romain.
- Mode pixels, médaillon : anneau d'or cherché par convolution annulaire (diamètre 6 à 14 % W, pas 0,2 % W, anneau
  de 5 px, densité >= 0,12, bandes voisines < 0,5 fois la densité de l'anneau). Un aplat d'or (pont de
  bateau, façade) échoue au test des bandes voisines.
- Textes : détails clairs fins (chapeau haut-de-forme 9x9, seuil 45), rangées de >= 3 composantes dont
  >= 60 % partagent la ligne de pied à ±3 px, centrées sur l'axe du médaillon à ±2 % W, hauteur 8 px à
  3,5 % H. Filet : chapeau vertical 7x1, série continue >= 8 % W centrée à ±2 % W, 1 à 4 px de haut.
- Elle ne lit pas le sens des mots, ne juge pas une photo, ne choisit pas une police : elle mesure des
  positions et des présences. Une couleur de fond hors gamme (médaillon non doré, textes non blancs)
  est un autre genre : nouveau canon, jamais un réglage à la main.

## Compose, ne double pas

skill-check a décidé (25/08#15, Mode B), skill-forge a livré ; `[competence-privee]` §12 pointe ici
et cesse de faire autorité sur la pose ; `verrou-de-coherence` mesure entre volumes ; `image-fidele`
garde le canon des objets ; `[competence-privee]` garde le nom sur le livrable.

<!-- greffe-contraste-et-bloc-solidaire-2026-08-25-17 -->

## Un médaillon CONFORME peut être INVISIBLE (mesuré le 25/08/2026, session Chat 2026-08-25#17)

client v5 : cover CONFORME 7 sur 7 à ±0,1 en miroir, et l'humain : « le logo n'est plus visible et super mal placé ».
La sonde mesure des POSITIONS, jamais un CONTRASTE : un médaillon or posé sur un ciel au couchant passe G6 et disparaît à l'œil.
Deux règles, sous ordre du 25/08/2026 (exception 1 de G3, écarts journalisés dans `canon_ecarts.json`) :
1. Le bloc du logo est UN bloc : médaillon, titre du volume, sous-ligne se posent solidaires, le titre SUIT le logo. Le canon
   Riviera qui les sépare (36,6 % H contre 73,4 % H) ne fait pas foi quand l'humain demande le bloc.
2. Quand le canon photo échoue (contraste insuffisant, sujet partout), le bloc se pose en haut à gauche sur un carré peu opaque
   (zinc rgba(43,58,74,.30)) qui porte tout le bloc, coin calé sur la GRILLE des pages intérieures (capsule x 100,1 pt, y 75,4 pt),
   planche de candidats regardée avant la pose (G5), écarts pour veto (G7). Porteur : `brochures/src-paris/generer.py` v8, dict `BLOC_HG`.
Dette nommée : un geste G4 bis de CONTRASTE (luminance de l'anneau or contre le fond sous le disque, seuil fixé sur les références),
avec sa sonde exécutable (`mesurer_canon.py contraste`), canari puis juge, avant G6. Tant qu'il n'existe pas, la planche de G5 est
le seul filet : la question fermée y ajoute « le médaillon se détache-t-il du fond ? ». [Renvoi du 07/12/2026 : le seuil de référence de cette dette est le barème WCAG AA de `verrou-de-finition`, section « Barème d'accessibilité » (texte sur image : PIRE point de la zone, 3:1 pour un élément graphique porteur de sens), qui renvoie ici en retour ; aucune sonde de contraste WCAG sur le RASTÈRE n'existe au dépôt ; `skills/[competence-privee]/engine/qa_abg.py` (`lum`, `contraste`) calcule le ratio sur deux couleurs déclarées, jamais sur une image (même section, 07/12/2026)] Leçon :
`lessons/2026-08-25-le-canon-mesure-ne-voit-pas-le-contraste-le-bloc-du-logo-est-un-bloc.md`.

<!-- greffe-bloc-centre-sur-son-porteur-2026-09-29 -->

## Le BLOC logo + titre se centre sur son porteur, jamais le logo seul (ordre du 29/09/2026)

Verbatim, 29/09/2026 14h42 : « je veux que ce soit les deux [...] qui soient centrées sur la page, là le logo est centré au milieu
de la page alors que c'est le bloc qui aurait dû l'être, je t'ai fais une remarque similaire sur la cover mais tu n'as pas intégré
ou pas appliqué ce que tu as appris à ce niveau. » Deuxième occurrence : la règle 1 de la greffe du 25/08 ci-dessus (« le bloc du
logo est UN bloc ») n'avait été portée que sur la COUVERTURE ; la ligne « Médaillon, clôture » du canon, SUPERSÉDÉE ce jour, centrait le médaillon seul.
Mesure du 29/09 sur les trois volumes Paris : encre du bloc de clôture 31 pt sous le centre de la page ; blocs de couverture à
2,2 et 2,7 pt du centre de leur plaque.

Le geste, pour TOUTE page où un logo est lié à un titre (couverture, dernière page, intercalaire, toute brochure future) :
1. Question fermée : l'ENCRE du bloc (logo lu dans son canal alpha, titre et sous-ligne lus dans leurs glyphes) est-elle centrée
   sur son PORTEUR (la plaque qui la porte, sinon la page) ?
2. Sonde : `python brochures/outils/bloc_logo_titre.py <pdf>` (rapport JSON par bloc : membres, porteur, dx, dy, tolérance).
3. Seuil : |dx| <= max(2 pt ; 1 % de la largeur du porteur) ET |dy| <= max(3 pt ; 1,2 % de sa hauteur) ; rc 1 sinon. [CORRIGÉ le 07/12/2026 : ce seuil juge le BLOC (logo, titre, sous-ligne) sur son porteur (commit `67947a164`, 29/09/2026 19 h 20, date d'auteur) ; sur une page de clôture, une seconde garde, plus récente, juge la PILE de toute l'encre au-dessus de 0,90 H à H/2 ±3 pt FIXES (`TOL_PILE_Y = 3.0` de `brochures/outils/bloc_logo_titre.py`, commit `a7539fa22`, 29/09/2026 20 h 22, date d'auteur), soit 3 pt là où ce seuil admet 7,56 pt sur une page de 630 pt ; deux ensembles, deux tolérances, toutes deux bloquantes en V1 de `brochures/outils/verifier_brochure_pdf.py` : une clôture livrée passe les DEUX ; source : `verrou-de-finition`, « Composition d'une page de clôture »]
4. Rouge sur un PDF déjà LIVRÉ : `python brochures/outils/recentrer_bloc_pdf.py <parent> <sortie>` (le bloc seul re-posé, écart
   logo → titre = 0,345 × l'encre du logo sur une page, milieu de l'origine et de la couverture, ordre du 29/09 19h40 ; 0 pixel changé hors du bloc, prouvé). Rouge sur un
   bâtisseur : colonne flex centrée (HTML) ou `bloc_logo_titre.poser_bloc(page, porteur, logo, titre, sous)` (PyMuPDF).
5. Porteur universel : V1 de `brochures/outils/verifier_brochure_pdf.py`, exigé par `certifier()` de `brochures/outils/gardes_fiches.py`
   et par R7 de `engine/hooks/livrable_client_gate.py` à toute livraison d'un PDF de brochure, quel que soit le bâtisseur.
Écart au canon Riviera journalisé (exception 1 de G3, ordre daté) : `brochures/src-paris/canon_ecarts.json`. Leçon :
`lessons/2026-09-29-le-bloc-logo-titre-se-centre-jamais-le-logo-seul.md`.

## CANARI

- cas: un élément prévu en clôture n'existe pas sur la référence validée du même genre et aucune ligne ÉCART POUR VETO ne le porte
  attendu: RETIRE
- cas: la sonde cote rend right=55 left=86, ratio 1,56
  attendu: right
- cas: la sonde cote rend right=49 left=37, ratio 1,35
  attendu: PLANCHE
- cas: la sonde compare rend un FAIL sur cover.titre.cy avec un écart de 1,2 point
  attendu: NON_LIVRE
- cas: un élément facultatif du canon est absent du rendu et tout le reste est à ±0,5 point
  attendu: CONFORME
- cas: aucune référence validée du genre n'existe dans brochures/
  attendu: STOP
- cas: sur la dernière page, le médaillon est centré sur la page et l'encre du bloc médaillon + titre tombe 31 pt sous le centre
  attendu: NON_LIVRE
- cas: sur la couverture, l'encre du bloc est à 2,2 pt du centre de sa plaque de 319 pt de haut
  attendu: CONFORME

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « canon du passé » se transcrit « canon du passer », « canons du passé », « le canon passé » ; « pose au canon », « où mettre le bloc », « où je mets le logo » sur une couverture ou une dernière page [societe] ou [societe] valent déclencheur.
- **Sortie parlée.** Positions en pourcentage de page, JSON de canon, écarts au dixième et chemin de planche ne se lisent pas. La voix dit le verdict (conforme, non livré) et l'élément en cause en mots (« le titre de couverture est trop haut »), le détail reste dans le rapport de la sonde.
- **Zéro autorisation.** Retirer un élément absent de la référence, poser le bloc du côté opposé au sujet, re-mesurer le rendu : gestes fermés, jamais demandés. Seuls remontent le cas STOP (aucune référence validée du genre, G1) et les vetos journalisés (G7), dits en une phrase chacun.
- **La planche avant toute pose (G5) reste visuelle** : elle part sur le téléphone de l'humain, la voix ne la décrit pas.
- **Travail de fond.** Mesure de la référence, rendu, re-mesure du rendu (G6) et mise à jour de `canon_ecarts.json` partent à un ouvrier côté machine (`spawn-cli-autonome`), qui ne livre que sur verdict conforme.
- **Limite de l'outil d'attente.** Jamais « j'attends le rendu puis je re-mesure » : après expiration, seule la lecture reste ; c'est l'ouvrier qui re-mesure et corrige, la voix lit son verdict.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
