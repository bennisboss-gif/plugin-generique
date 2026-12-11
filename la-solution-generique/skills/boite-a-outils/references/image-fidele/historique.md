# image-fidele : historique

Lignes retirées ou réécrites du corps `skills/image-fidele/SKILL.md`, gardées mot pour mot pour le retour arrière. La règle en vigueur reste dans le corps ; ouvrir ce fichier seulement pour retrouver une forme antérieure.

## Finition jugée à l'œil (07/12/2026, corrections du lot 5)

Constats A de l'audit du lot 5 (section 3.3, `handoffs/audit-ecosysteme-competences/annexes/constats-lecture-lot5-2026-12-07.md`) : le cap et l'échelle de l'objet « se jugent à l'œil », la vérification « regarde le résultat réel » au nom de `verrou-de-coherence`, la présence des glyphes se prouve en regardant le rastère (« C'est la seule preuve »), la police de substitution se choisit « à l'œil » ; contre `verrou-de-finition`, section « Mesurer, jamais juger à l'œil », et `verrou-de-coherence`, « Principe souverain ». Les quatre lignes gardent leur texte et reçoivent un jeton SUPERSÉDÉ ; le regard reste dû après la mesure pour le jugement de sens (lecture par l'audience). Lignes d'origine (`87eab278b`, l. 21, 44, 143, 149-150 ; l. 143, 149 et 150 dans leur encodage cassé d'alors), la proposition des l. 149-150 étant désormais rejointe sur une seule ligne pour porter son jeton :

```text
Avant de livrer, contrôler que le rendu se lit bien comme l'objet (un tiers le reconnaîtrait). Même discipline que `verrou-de-coherence` : regarder le résultat réel, ne pas expédier un blob en espérant. Un échec de lecture = on reprend la source ou le rendu, on ne livre pas en l'état.
- **Édition locale, deux réglages mesurés le 29/09/2026 :** (1) la ZONE, qui est le réglage qui tient le fond : dès que l'on sait où va l'objet, passer `zone` (`x0,y0,x1,y1` en fractions de l'image, la même zone que celle de la greffe) ; seul ce rectangle est refait et le reste est gardé par construction (0,998 en 896×672, environ 35 minutes sur CPU). Sans zone, Qwen-Image-Edit recompose la scène même quand la consigne demande de tout garder (896×672 : 0,44, refusé). (2) la TAILLE, largeur et hauteur en multiples de 112 (l'outil les choisit seul quand on ne donne ni largeur ni hauteur : 896×672 pour un fond 4:3) ; hors de ces tailles la recomposition est pire (512×384 : 0,19 avec les modèles 2509 et 2511 ; 448×336 : 0,82). La mesure reste due : la zone garantit le fond, pas le cap ni l'échelle de l'objet, qui se jugent à l'œil et se rejouent en changeant la graine.
   besoin, la rastÃ©riser, et **la regarder**. C'est la seule preuve. Deux minutes.
presse. On substitue avec une police libre, on choisit la substitution **Ã  l'Å“il sur une
planche comparative au corps rÃ©el** contre le texte d'origine, jamais sur un nom de famille
```

## Accents posés et script de référence (07/12/2026, corrections du lot 5)

Constat E (passages sans accents, l. 29-55) : accentués par diacritiques seuls (preuve : le texte sans diacritiques, `unicodedata.normalize('NFD')` puis retrait des Mn, est identique avant et après). Constat C (l. 37) : le script est versionné sur main (`4e269ad76`, 28/09/2026), la ligne reçoit un jeton CORRIGÉ. Lignes d'origine :

```text
## Montage : placer un objet (grave le 28/09/2026)
Cas fondateur : page Private Tour de l'agenda Paris, cinq bateaux « dans le mur » le meme soir, puis 0 juge sur 3 pour dire le meilleur montage presentable. Lecon : lessons/2026-09-28-placer-un-objet-dans-une-photo.md.
**Deux gestes AVANT toute geometrie :**
- **A. La source se lit comme le client la lira.** Un bateau-restaurant de 200 couverts au neon se lit « diner-croisiere collectif », pas « Private Tour ». Une source qui ment sur l'offre est fausse avant d'etre mal placee : en changer.
- **B. Meme point de vue que le fond.** Mesurer la plongee du fond (hauteur de camera, horizon, px/m) et celle de la source. Une source photographiee au ras de l'eau ne se pose JAMAIS sur un fond pris en hauteur : on verrait son toit, on voit son flanc, et aucune homographie n'invente la face cachee. Ecart de plus de ~5 deg = changer de source.
**Quand aucune source libre ne tient A et B :** editer par IA le FOND SEUL (consigne : l'objet voulu, vu depuis la hauteur du fond), puis greffer le SEUL objet sur le fond en pleine resolution. Masque = difference entre la sortie IA et le fond, limitee a la zone de l'objet ; le reste reste l'original. Script de reference : `brochures/src-paris/agenda/_montage-privatetour/greffe_ia.py` (branche chantier/agenda-v35, livre en Agenda v36).
```

```text
1. **Ou mene la voie ?** Nommer la sortie naturelle de l'objet (l'arche, pas la pile ; la route, le trottoir) et la marquer en pixels.
2. **Cap** : la droite avant vers sortie ne coupe AUCUN quai, mur, rive ni foule avant la sortie. Joindre l'image du cap a l'apercu.
3. **Orientation** : une source de profil ne se pose que la ou le cap est parallele au plan de l'image ; sinon homographie (l'avant qui s'eloigne plus petit et plus haut) ou autre source.
4. **Echelle par profondeur** : un repere de taille connue a la meme profondeur (passant 1,7 m, arche, voiture) donne les px/m a cette hauteur d'image ; chaque extremite de l'objet se dimensionne a SA profondeur, et l'objet doit tenir sous ce qu'il traverse (tirant d'air d'une arche).
5. **Ligne de contact** (flottaison, sol) sur le plan de la scene ; reflet ou ombre colles a la ligne et pivotes avec l'objet ; aucune gite qui n'existe pas dans la source.
6. **Sujet** : si l'objet est le sujet, il occupe le premier plan ; trop grand pour tenir entier, il se coupe au bord du cadre plutot que d'etre reduit.
Verification avant de montrer : juges independants (cap, perspective, integration) ; un « presentable » par moins de deux juges ne part pas.
```

## Encodage cassé réparé (07/12/2026, corrections du lot 5)

Constat E (l. 111-155) : 25 lignes en UTF-8 lu comme Windows-1252 (« datÃ©e »). Le texte juste n'existe dans aucune révision : la section est née cassée dans `91a740083` (14/08/2026) et l'est restée dans toutes les suivantes (`git log -S "C'est la seule preuve. Deux minutes"`). Réparé par l'inverse exact de la casse, ligne à ligne : `ligne.encode('cp1252').decode('utf-8')`, sans échec sur les 25 lignes. Bloc d'origine :

```text
_Occurrence datÃ©e du 14/08/2026, brochure [societe]. Elle DURCIT la leÃ§on dÃ©jÃ  gravÃ©e
Â« une police extraite d'un PDF est un sous-ensemble Â», qui disait le fait mais pas la sonde._

La leÃ§on existante avertissait qu'un sous-ensemble ne porte que les glyphes dÃ©jÃ  employÃ©s.
J'ai donc voulu VÃ‰RIFIER avant de composer, et j'ai vÃ©rifiÃ© la mauvaise chose.

### Le faux vert, mesurÃ©

`JDGWUW+Vogun-Medium` extrait du PDF annonce **394 glyphes en cmap**, couverture latine
complÃ¨te, tous les accents franÃ§ais prÃ©sents, `Ã€ Ã‚ Ã‡ Ãˆ Ã‰ ÃŠ ÃŽ Ã” Ã™ Ã› Ã  Ã¢ Ã§ Ã¨ Ã© Ãª Ã« Ã® Ã¯ Ã´ Ã¹ Ã» Ã¼
Å“ Ã¦ Â« Â» â€™`. Sur cette seule mesure, la police paraissait utilisable.

ComposÃ©e puis **rastÃ©risÃ©e et regardÃ©e**, elle rend une ligne quasiment vide : seuls `Ã©`
et `â€™` sortent. Tout le reste est du blanc. Le PDF se gÃ©nÃ¨re, s'ouvre, se lit, se mesure
comme un fichier valide. Aucune exception, aucun avertissement.

### Pourquoi la cmap ment

La cmap est une **table de correspondance**, elle dit vers quel identifiant de glyphe pointe
un caractÃ¨re. Le sous-ensembleur la conserve souvent entiÃ¨re parce qu'elle est petite, et ne
retire que les **contours** des glyphes non employÃ©s. Le pointeur reste, la forme est partie.

Corollaire qui vaut au-delÃ  des polices : **une table d'index n'est pas un inventaire de
contenu.** VÃ©rifier la prÃ©sence d'une entrÃ©e ne prouve jamais la prÃ©sence de ce qu'elle
dÃ©signe.

### Les deux sondes, dans cet ordre

1. **Contours** : parcourir les glyphes visÃ©s avec un stylo de mesure et rejeter ceux dont
   les bornes sont vides. Attention, sur les glyphes COMPOSÃ‰S cette sonde rend elle-mÃªme des
   faux nÃ©gatifs, elle ne suffit donc pas.
2. **Rendu, souveraine** : composer une planche avec exactement les caractÃ¨res dont on a
   besoin, la rastÃ©riser, et **la regarder**. C'est la seule preuve. Deux minutes.

### Et quand la police manque vraiment

Chercher l'originale d'abord, et vÃ©rifier sa licence. Vogun est une police **commerciale**
de Yukita Creative : on ne la tÃ©lÃ©charge pas sur un site de piratage parce qu'un livrable
presse. On substitue avec une police libre, on choisit la substitution **Ã  l'Å“il sur une
planche comparative au corps rÃ©el** contre le texte d'origine, jamais sur un nom de famille
typographique, et **on dit l'Ã©cart au commanditaire** avec le geste qui le lÃ¨ve s'il dÃ©tient
le fichier sous licence.

Substitutions retenues ce jour-lÃ , pour mÃ©moire de mÃ©thode : Playfair Display 600 pour un
display serif Ã  fort contraste, Carlito pour Calibri (clone mÃ©trique, substitution invisible).
```

## Contradictions internes tranchées (07/12/2026, corrections du lot 5)

Constat B (l. 76 contre l. 181-183) : le marqueur pré-prod est levé par la section « L'image se lit par l'AUDIENCE » (20/09/2026) ; la l. 76 reçoit un jeton SUPERSÉDÉ, et une ligne vide la sépare du titre qu'elle touchait (constat E, l. 76-77). Lignes d'origine :

```text
Déclenchement marqué **pré-prod** tant qu'il n'est pas passé au `banc-de-declenchement`.
## L'opacité est une MESURE, pas une couleur déclarée (gravé le 08/08/2026)
```

Constat B (l. 189 contre l. 61-62) : la « question AVANT la pose » est le test fermé fait par candidat (section « Personnes, véhicules, marques », 28/09/2026), pas une question à l'humain ; la ligne vocale reçoit un jeton CORRIGÉ. Ligne d'origine :

```text
- **Pas d'autorisation** pour le choix évident : la forme canonique de l'objet et la lecture par l'audience se tranchent seules. Seule la question AVANT la pose sur les personnes, véhicules et marques reste due, posée en une phrase.
```

## Relecture adverse du lot 5 (07/12/2026, corrections du lot 5)

Constats de la relecture adverse : (1) « Principe souverain » de `verrou-de-coherence` daté du 22/06/2026 sans source : le corps n'en porte aucune date au jour près (« juin 2026 », l. 11) et il a été porté au dépôt le 25/06/2026 (commit `839e28dcb`) ; date retirée, commit de création cité ; (2) deux procédures de mesure (boîte `get_text` et encre `get_pixmap` ; chasse, hauteur d'x, capitale, ligne de base) présentées comme règle en vigueur sans source qui les écrive : requalifiées en « méthode de mesure proposée le 07/12/2026 (aucune source du dépôt ne l'écrit encore) », contenu gardé ; la règle en vigueur reste « mesurer d'abord, regarder après ». Formes d'avant (HEAD du worktree, déjà jetonnées dans ce lot) :

```text
- **Édition locale, deux réglages mesurés le 29/09/2026 :** (1) la ZONE, qui est le réglage qui tient le fond : dès que l'on sait où va l'objet, passer `zone` (`x0,y0,x1,y1` en fractions de l'image, la même zone que celle de la greffe) ; seul ce rectangle est refait et le reste est gardé par construction (0,998 en 896×672, environ 35 minutes sur CPU). Sans zone, Qwen-Image-Edit recompose la scène même quand la consigne demande de tout garder (896×672 : 0,44, refusé). (2) la TAILLE, largeur et hauteur en multiples de 112 (l'outil les choisit seul quand on ne donne ni largeur ni hauteur : 896×672 pour un fond 4:3) ; hors de ces tailles la recomposition est pire (512×384 : 0,19 avec les modèles 2509 et 2511 ; 448×336 : 0,82). La mesure reste due : la zone garantit le fond, pas le cap ni l'échelle de l'objet, qui se jugent à l'œil et se rejouent en changeant la graine. [SUPERSÉDÉ le 07/12/2026 pour « qui se jugent à l'œil » : ne plus juger à l'œil le cap ni l'échelle de l'objet greffé ; règle en vigueur : on les MESURE d'abord, le cap par la droite avant-sortie marquée en pixels (geste 2 ci-dessous), l'échelle par les px/m d'un repère de taille connue à la même profondeur (geste 4 ci-dessous), et l'on ne regarde qu'après la mesure ; source : `verrou-de-finition`, section « Mesurer, jamais juger à l'œil » (aucune position ni taille ne se juge à l'œil, on l'EXTRAIT par outil), héritée de `verrou-de-coherence`, « Principe souverain » (22/06/2026)]
   besoin, la rastériser, et **la regarder**. C'est la seule preuve. Deux minutes. [SUPERSÉDÉ le 07/12/2026 pour « la regarder. C'est la seule preuve » : ne plus prouver la présence des glyphes par le seul regard ; règle en vigueur : sur la planche rastérisée, la présence de chaque caractère se MESURE d'abord (boîte du caractère par PyMuPDF `get_text`, encre comptée dans cette boîte sur le `get_pixmap` : une boîte sans pixel d'encre = glyphe absent), puis on regarde après la mesure ; source : `verrou-de-finition`, « Mesurer, jamais juger à l'œil », et `verrou-de-coherence`, « Principe souverain » et ses outils PDF]
presse. On substitue avec une police libre, on choisit la substitution **à l'œil sur une planche comparative au corps réel** [SUPERSÉDÉ le 07/12/2026 pour « à l'œil » : ne plus choisir la substitution au seul regard ; règle en vigueur : sur la planche comparative au même corps, rastérisée, les écarts mesurables contre le texte d'origine (chasse de la ligne, hauteur d'x, hauteur de capitale, position de la ligne de base) se MESURENT d'abord, et le regard ne départage qu'après la mesure ; source : `verrou-de-coherence`, « Principe souverain » (aucune taille ni position ne se juge à l'œil), `verrou-de-finition`, « Mesurer, jamais juger à l'œil »]
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
