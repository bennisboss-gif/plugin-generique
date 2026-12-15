---
name: fabrique-de-document
portee: ouverte
description: >-
  Fabrique de document : génération des documents internes soignés (états de chantier, rapports, notes, docs
  pédagogiques) au standard maison « Lignée des compétences ». Ancre sur le design.css CANONIQUE de la Lignée,
  rendu weasyprint, polices Manrope / Spectral / IBM Plex Mono. Impose : double registre technique |
  pour-les-nuls en COLONNES HORIZONTALES par défaut ; palette de statut au teal ; SORTIE au format final ciblé
  (PDF par défaut via weasyprint ; .docx / .xlsx avec formules / .pptx NATIFS éditables via python-docx /
  openpyxl / python-pptx), jamais un HTML brut sauf demande ; QA page par page par rastérisation OBLIGATOIRE
  avant livraison (Office = ré-ouverture du fichier). COMPOSE, ne double pas : dossier-patchnote garde la
  Lignée, [competence-privee] garde les collections [societe]. S'AUTO-DÉCLENCHE dès qu'on produit un document
  interne livrable. DÉCLENCHEURS EXPLICITES : 'fabrique un doc', 'fabrique un dock', 'rends-moi ça en PDF propre', 'au standard
  maison'.
---

# Fabrique de document

## Note de fondation
Née le 18/06/26 d'un fil **parallèle** au chantier chef d'orchestre, après un council léger et un skill-check : l'humain voulait un état de chantier *beau* au standard maison, et a tranché deux règles durables (sortie au format final ; lecture technique/pour-les-nuls côte à côte horizontal). Cette compétence porte le **socle commun** de tous les documents internes soignés. Elle ne fabrique pas le contenu, elle impose la *forme* et le *pipeline*.

## Principe souverain
On ne réinvente jamais l'esthétique d'un document. Il existe **un seul** système visuel maison, canonique et versionné (la « Lignée des compétences »). Chaque doc le réutilise, paramétré ; il ne le *forke* pas. Mesurer la référence, propager à l'identique (esprit verrou-de-coherence).

## 1. Ancrage visuel : le design.css canonique
La source de vérité visuelle est le `design.css` de la base persistée Lignée (pointeur dans la note mémoire de persistance Lignée) [CORRIGÉ le 07/12/2026 : aucun `design.css` n'est suivi en clair au dépôt (`git ls-files`, 07/12/2026) ; il vit dans le bundle chiffré de la Lignée, `lignee/vNN_bundle.bin` (contenu listé par `state/flush-lignee-v016.md` l. 30 et 103, et par la ligne « Base regenerable » de `bootstrap-code/note-memoire-claude-ai.md`, miroir de la note mémoire), non ouvert ni vérifié ici ; l'édition courante se lit dans `state/lignee-version-stamp.json`], pas un CSS réécrit de tête.
- Récupérer la base persistée (canal chiffré, sha256, fallback double hébergeur), en extraire `design.css` + le dossier `fonts/`.
- Réutiliser tel quel ; n'**étendre** que par ajout en fin de fichier (couche de statut, composant deux-registres, override de pied de page), sans toucher au canonique persisté.
- Identité : fer sombre + teal (--iron #13181c, --teal #23a594, --ink #191d21), signature = l'épine de versions. Polices **Manrope** (display) · **Spectral** (corps) · **IBM Plex Mono** (data).

## 2. Pipeline
weasyprint, calqué sur le render.py maison [CORRIGÉ le 07/12/2026 : `render.py` n'est pas suivi en clair au dépôt (`git ls-files`, 07/12/2026) ; il vit dans le même bundle chiffré `lignee/vNN_bundle.bin` (mêmes sources qu'en section 1), non ouvert ni vérifié ici] : `<link rel="stylesheet" href="design.css">` dans le HTML, `HTML(string=DOC, base_url=HERE).write_pdf(...)`, fonts en relatif `fonts/X.ttf`. Un script de rendu (helpers + f-strings) plutôt que du HTML écrit à la main quand le contenu se répète.

## 3. Le double registre (technique | pour-les-nuls)
Quand un document explique une chose en deux niveaux (notamment **les modifications de compétences**), les deux registres vont en **colonnes côte à côte, horizontales**, jamais empilées par défaut.
- Gauche = **lecture technique** : carte sombre, accents mono (Plex), dense.
- Droite = **pour les nuls** : carte claire, Spectral, métaphores, zéro jargon.
- `display:flex` deux colonnes `flex:1`, `align-items:stretch` (hauteurs égales), un en-tête commun nommant l'objet.
- **Repli** (garde du 10e homme) : si un bloc technique est trop dense pour une demi-largeur A4 (mono large, tableau, ligne longue), il passe pleine largeur **ou** la paire s'empile pour cet item seulement. L'horizontal est le défaut, pas une camisole.

## 4. Palette de statut
Maximum **5 états**, harmonisés sur le teal (pas un arc-en-ciel) : fait/actif (teal #23a594), en cours (ambre #cf9a3f), ouvert (ardoise #5e7488), en attente/différé (mauve #8a6fae), hold/bloqué/risque (terre #bf5a3c). Pastille + point coloré.

## 5. Sortie = format final ciblé
Préférence durable de l'humain (miroir dans [competence-privee]). On livre **le document dans son format de consommation final** (PDF pour un état, un rapport, une note ; **.docx / .xlsx / .pptx natifs** quand le livrable doit être *édité* dans Office), **jamais** un HTML brut à convertir soi-même. HTML seulement si la demande est explicitement de l'itération ou de l'interactif. Au moindre doute « PDF ou HTML ? », c'est PDF. **Choix du moteur selon le format ciblé** : voir la section 8 (Moteurs Office natifs).

## 6. QA obligatoire
Avant toute livraison : **rastériser chaque page** (pymupdf, scale 2.0) et l'inspecter à l'œil. [SUPERSÉDÉ le 07/12/2026 pour « l'inspecter à l'œil » comme contrôle de mise en page : ne plus juger au seul regard ce qui se mesure ; règle en vigueur : la page se MESURE d'abord avec pymupdf (bloc coupé et titre largué par `get_text("dict")`, bbox comparée aux marges de page ; veuve et orpheline par comptage de lignes aux frontières ; page bancale par `get_pixmap`), si bien que les défauts que la phrase suivante dit ratés par les scans se détectent par cette mesure ; le « détecteur » de `verrou-de-finition` n'est pas un exécutable, ses sondes partielles réelles sont `brochures/outils/verifier_brochure_pdf.py`, `brochures/outils/bloc_logo_titre.py` et `skills/verrou-de-coherence/sonder_canon_page.py` ; le regard ne vient qu'après la mesure (rendu des accents, chaînes `content:` du CSS) ; source : `verrou-de-finition`, section « Mesurer, jamais juger à l'œil » (22/06/2026, corrigée le 07/12/2026), héritée de `verrou-de-coherence`, « Principe souverain »] Les scans automatiques ratent structurellement les débordements de mise en page, les orphelins, et les chaînes `content:` du CSS. Contrôler page par page, en particulier : aucun **titre orphelin** (un titre de section ou son intro lâché en bas de page, séparé du corps qui le suit), aucune ligne seule larguée, aucun bloc coupé en deux, accents et caractères spéciaux rendus, zéro tiret cadratin. Corriger, re-rendre, re-vérifier. Aucune livraison sans ce passage.

Graphique dans un document (radar, courbes, barres) : chaque série, seuil compris, prend sa couleur distincte en trait plein, jamais une en couleur et les autres en pointillés ; la légende reprend les mêmes couleurs (ordre du 13/12/2026, règle et contrôle dans `skills/web-artifacts/SKILL.md`, section « Graphiques : une couleur pleine par série » ; `python skills/web-artifacts/scripts/qa_artifact.py --graphique-seul <script ou svg>`).

## 7. Garde typographique : sauts de page et orphelins (préventif)
Un titre de section ne reste **jamais** seul en bas de page, séparé du contenu qu'il introduit ; une unité de lecture ne se coupe jamais en deux entre deux pages. Le défaut se **prévient à la source** dans le CSS standard, il ne se rafistole pas au cas par cas dans un document :
- `break-after: avoid` sur les titres et amorces (`.eyebrow, h1.sec, p.body`, intros de section) : le titre reste collé au bloc suivant ; weasyprint honore la règle, la cascade fait redescendre tout le cluster d'un coup.
- `orphans: 2; widows: 2` sur les paragraphes de corps : jamais une ligne seule en haut ou bas de page.
- `break-inside: avoid` sur les blocs atomiques (carte, encadré, item de liste, image + sa légende, closing) pour qu'ils ne se coupent pas en deux.

Qualité de mise en forme **avant** remplissage : un blanc en bas de page est acceptable, un titre largué ou un bloc éparpillé ne l'est pas. Garde : `break-inside: avoid` sur un bloc plus grand qu'une page produit un blanc systématique, donc la cohésion reste conditionnelle à la taille du bloc.

**Frontière (gravée le 22/06/26).** Ceci est le volet **préventif** : les règles CSS posées à la GÉNÉRATION des docs maison. La **doctrine** de finition et la passe **curative** sur tout document (mesure des défauts, choix de l'ajustement entre saut de page / resserrement / réorganisation, jugement gradué par profil, apprentissage des préférences, vérif finale par mesure) vivent dans `verrou-de-finition`. Fabrique applique en amont, finition gouverne et rattrape en aval. Ne pas dupliquer la doctrine ici.

## 8. Moteurs Office natifs (greffe B1 : .docx / .xlsx / .pptx)

La fabrique reste **chef d'orchestre** (forme, double registre, palette de statut, QA) et **délègue la « mise en fichier » selon le format ciblé**. Le rendu **PDF reste weasyprint** (sections 1, 2, inchangé) ; pour un livrable **éditable dans Office**, elle délègue à trois moteurs bas niveau, jamais à un skill Anthropic brut.

| Format ciblé | Moteur bas niveau | Classe | Quand |
|---|---|---|---|
| `.pdf` | weasyprint (existant) | render.py maison [CORRIGÉ le 07/12/2026 : hors dépôt suivi, dans le bundle chiffré `lignee/`, voir section 2] | défaut : état, rapport, note à *consommer* |
| `.docx` | **python-docx** | `office.DocxMaison` | document Word à *éditer* (courrier, note collaborative) |
| `.xlsx` | **openpyxl** | `office.XlsxMaison` | classeur Excel, **vraies formules** (`=SUM`, `=B2*C2`…) recalculées à l'ouverture |
| `.pptx` | **python-pptx** | `office.PptxMaison` | présentation PowerPoint à *éditer* (formes natives, pas une image) |

- **Emplacement** : `skills/fabrique-de-document/office/`, `palette.py` (pont d'identité maison → Office), `docx_moteur.py`, `xlsx_moteur.py`, `pptx_moteur.py`, `__init__.py`. Import : `sys.path` sur `skills/fabrique-de-document/`, puis `from office import DocxMaison, XlsxMaison, PptxMaison`.
- **Identité maison portée** : `palette.py` transcrit les mêmes constantes que le `design.css` canonique (fer sombre `#13181c` + teal `#23a594`, palette de **statut à 5 états** harmonisée teal, polices maison Manrope/Spectral/IBM Plex Mono **avec repli système sûr** Calibri/Cambria/Consolas car les .ttf maison ne sont pas garanties installées côté Office). **Principe souverain respecté** : on ne forke pas l'esthétique ; si le canonique change, on met à jour `palette.py` en un seul endroit et les trois moteurs suivent.
- **Double registre** (section 3) **porté en Office** : `double_registre(titre, tech, nuls)` existe sur les trois moteurs, tableau 2 colonnes en docx, deux cartes côte à côte en pptx, carte sombre `technique` | carte claire `pour-les-nuls`.
- **Installation des moteurs** : `py -3 -m pip install python-docx openpyxl python-pptx` (déjà installées sur le poste : python-docx 1.2.0, openpyxl 3.1.5, python-pptx 1.0.2 ; Python `py -3`). [CORRIGÉ le 07/12/2026 : fait écrit le 27/06/2026 (commit `b5d6535da`), sans nœud ; mesuré sur [noeud] ([noeud]) le 07/12/2026 vers 18 h : python-docx, openpyxl et python-pptx ABSENTS de `py -3` (Python 3.14.6) comme de `[racine-locale]` (3.12), `pip show` rend « Package(s) not found » ; pymupdf 1.28.0 et weasyprint 69.0 présents sous `py -3` ; rien n'est affirmé ici pour un autre nœud : avant d'appeler un moteur Office, `py -3 -m pip show python-docx openpyxl python-pptx`, et l'installation ci-dessus si absent]
- **QA Office** : la rastérisation pymupdf (section 6) vise le PDF. Pour Office, la garde équivalente est la **re-ouverture** (re-parse) du fichier produit comme preuve d'ouvrabilité, + une relecture des formules `.xlsx` comme chaîne `=...` (preuve de nativité). Harnais de référence : `work/greffe-office/test_office.py` (produit les 3 fichiers et les re-parse). Quand un fichier Office doit aussi être inspecté à l'œil, l'ouvrir dans l'app Office ou le convertir en PDF pour rastériser. [SUPERSÉDÉ le 07/12/2026 pour « inspecté à l'œil » : ne plus juger un fichier Office au seul regard ; règle en vigueur : le convertir en PDF, puis le MESURER comme en section 6 (même jeton), le regard ne venant qu'après la mesure ; source : `verrou-de-finition`, section « Mesurer, jamais juger à l'œil »]
- **Frontière** : ces moteurs portent la **mécanique de mise en fichier**, pas le contenu ni la décision de forme (qui restent à la fabrique). Le gabarit **Carrousel social** (ci-dessous) peut produire un `.pptx` natif via `PptxMaison` au lieu d'un export image, quand l'éditable est demandé.

## Gabarits de document (greffe : src _CX5Ls02oE8, OA6ZqQU-OKs, fthhcP747x8)

Deux gabarits NOMMÉS qui réutilisent le socle (design.css canonique, pipeline weasyprint, QA rastérisation), pour des formats récurrents. Un gabarit paramètre le socle, il ne le forke pas (Principe souverain).

- **Carrousel social** (depuis un script → slides). Transformer un texte/script en une suite de **slides numérotées** au format vertical (carré 1080×1080 ou portrait 1080×1350), une idée par slide, avec une **barre de progression** (slide k / N) et une slide d'accroche + une slide de clôture/CTA. Règles : titre fort par slide, un seul message, contraste lisible sur petit écran, cohérence de palette (teal maison ou la palette de marque selon la cible). Rendu via le pipeline weasyprint (une page CSS par slide, `@page { size: 1080px 1080px }`) ou export image par rastérisation pymupdf. Garde QA identique (inspection page/slide par page). Pour une marque [societe], la palette et la voix viennent de `[competence-privee]` ; ce gabarit ne porte que la MÉCANIQUE carrousel.
- **Rapport stratégique** (style conseil). Gabarit pour un livrable d'analyse/recommandation au registre cabinet de conseil : page de garde, **synthèse exécutive en tête** (la recommandation d'abord, le raisonnement ensuite), sections numérotées, encadrés de constat, tableaux de comparaison, et une page « prochaines étapes » actionnable. Reprend le double registre maison quand un point doit être lu à deux niveaux. Sortie PDF par défaut (section 5), QA obligatoire (section 6). Le CONTENU stratégique n'est pas porté ici (c'est l'analyse de l'utilisateur) ; ce gabarit porte la FORME conseil.
- **Entité qui émet** (renvoi du 07/12/2026) : un carrousel ou un rapport qui SORT au nom d'[societe] ou d'[societe] fixe d'abord sa maison émettrice par `[competence-privee]` (qui s'auto-déclenche sur tout livrable sortant, sa description) ; nom légal « [societe] » (`state/entites-societe-societe.md` l. 13-14) ; le libellé « [societe] / [societe] » n'est jamais une marque. Ces gabarits ne portent que la forme.

## Carve-outs (compose, ne double pas)
- **dossier-patchnote** garde la Lignée (son instrument, son versionnage). Cette compétence ne touche pas au registre.
- **[competence-privee]** garde les collections de luxe [societe] (autre marque, autre palette).
- **verrou-de-finition** porte le polish final mesuré (passe curative + jugement) ; fabrique n'en porte que le volet préventif (section 7).
- Cette compétence porte uniquement le **standard commun des docs internes** et le pipeline.

## Déclencheurs
Auto : dès qu'on produit un document interne livrable. Explicites : « fabrique un doc », « fabrique un dock », « rends-moi ça en PDF propre », « au standard maison ».

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « fabrique un doc » (transcrit « fabrique un dock », « fabrique un doque »), « rends-moi ça en PDF propre » (« en pé dé èf propre »), « au standard maison » ; les reconnaître sans demander.
- **Sortie indicible.** Un PDF, un fichier Word, Excel ou PowerPoint ne se lit pas : il se produit côté machine, et la voix dit en une phrase ce qu'il contient et où il est (dossier nommé en clair, lien d'ouverture envoyé par écrit). Jamais de HTML, de CSS ni de chemin dicté.
- **Étape évidente non demandée.** Format final (PDF par défaut), double registre, palette, contrôle qualité page par page : tout est déjà tranché par cette compétence. Pas de « PDF ou HTML ? », pas de « je lance le rendu ? ».
- **Travail de fond.** Le rendu par weasyprint et la rastérisation de contrôle sont longs : ils partent à un ouvrier côté machine (`spawn-cli-autonome`) qui rend, vérifie chaque page, corrige et livre le fichier fini avec une notification.
- **Limite de l'outil d'attente.** Jamais « j'attends le rendu puis je corrige » : une fois le délai expiré, la voix ne peut plus que LIRE le compte rendu de contrôle déposé par l'ouvrier ; les corrections vivent dans sa boucle, pas dans la conversation.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
