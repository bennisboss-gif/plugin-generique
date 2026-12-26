---
name: image-fidele
portee: ouverte
description: "Discipline de fidélité d'une image au CANON d'un objet : quand une image doit représenter un objet reconnaissable (aliment, produit, animal, lieu typé), le résultat doit coller à l'apparence que les gens lui prêtent spontanément, jamais une variante atypique ni une source médiocre qui se lit comme autre chose. Impose : sourcer ou rendre vers la forme canonique ; une référence sert d'INSPIRATION, jamais recycler une mauvaise source ; VÉRIFIER que le rendu se lit comme l'objet avant de livrer ; jamais de source filigranée. La lecture se juge par l'AUDIENCE visée (ce que le nom évoque au lecteur : musée = salle, château = édifice plein cadre, marché de Noël = chalets), jamais de vue aérienne ni de détail. S'AUTO-DÉCLENCHE dès qu'on source, rend ou intègre une image d'objet ou de lieu dans un livrable (brochure, agenda, fiche). DÉCLENCHEURS : 'image fidèle', 'rends-le fidèle', «fidélité d'image», 'photo de lieu'."
---

# Image fidèle

Quand une image doit représenter un **objet reconnaissable** (un aliment, un produit, un animal, un lieu typé), ce qui compte n'est pas qu'elle soit « une image de la chose », mais qu'elle se LISE comme la chose : qu'elle colle à l'apparence canonique que les gens lui prêtent spontanément. Née d'un raté réel (la saga du pois chiche, retouche la passe froide 20/06/26) : des sources médiocres ont donné des blobs méconnaissables jusqu'à ce que l'humain fournisse une référence propre et pointe la vraie règle, se servir de la référence pour rendre sa PROPRE version fidèle au lieu de recycler une mauvaise source.

## Le canon, jamais la variante atypique

Sourcer ou rendre vers la forme TYPIQUE de l'objet, celle qu'évoque son nom, pas un exemplaire bizarre, abîmé ou ambigu. Un pois chiche doit être rond, beige, à la forme caractéristique, pas une boule de cuivre générique ni un blob informe. Au doute « est-ce que ça se reconnaît ? », viser par défaut le plus reconnaissable.

## La référence = inspiration, pas source à recycler

Une image de référence, fournie ou trouvée, sert à GUIDER le rendu d'une version propre, pas à être découpée et recollée telle quelle si elle est médiocre. Ne pas s'entêter sur une source qui ne donne rien : changer d'approche tôt et rendre sa propre version à partir de ce que la référence montre.

## Vérifier par mesure, jamais à l'aveugle

Avant de livrer, contrôler que le rendu se lit bien comme l'objet (un tiers le reconnaîtrait). Même discipline que `verrou-de-coherence` : regarder le résultat réel, ne pas expédier un blob en espérant. Un échec de lecture = on reprend la source ou le rendu, on ne livre pas en l'état. [SUPERSÉDÉ le 07/12/2026 pour « regarder le résultat réel » donné comme la discipline de `verrou-de-coherence` : ne plus vérifier au regard ce qui se mesure ; règle en vigueur : position, taille, présence d'encre des glyphes sur le rastère et contraste se MESURENT d'abord sur le rendu réel (`verrou-de-coherence`, « Principe souverain » ; `verrou-de-finition`, « Mesurer, jamais juger à l'œil ») ; le regard reste dû après la mesure pour le seul jugement de sens, « se lit comme l'objet » pour le lecteur visé (section « L'image se lit par l'AUDIENCE » plus bas)]

## Copyright (ferme)

Ne JAMAIS composer une image filigranée ou manifestement protégée. Si la seule source dispo est protégée, rendre une version ORIGINALE inspirée de l'apparence canonique, jamais un copier-coller de l'œuvre.

**Un ordre que je refuse se dit EN TÊTE du tour, avec sa voie de sortie (ancrage du 28/09/2026, faute AG-40).** Cas payé : « pour La Defense Christmas Market, floute le truc en bas à droite » (filigrane d'un site de presse) ; refus fondé sur le droit d'image, mais glissé dans une ligne du bilan de la v38, sans voie de sortie. Deux règles fermées : (1) un refus est la PREMIÈRE ligne du tour, avec la raison et les voies (photo libre de droits, licence, photo dont l'humain a les droits) ; (2) toute image tierce, fournie par l'humain comprise, porte sa provenance dans son sidecar (qui l'a fournie, quand, droits connus ou « droits : à confirmer »). Leçon : `lessons/2026-09-28-une-image-se-filtre-avant-d-etre-montree.md`.

## Montage : placer un objet (gravé le 28/09/2026)

Cas fondateur : page Private Tour de l'agenda Paris, cinq bateaux « dans le mur » le même soir, puis 0 juge sur 3 pour dire le meilleur montage présentable. Leçon : lessons/2026-09-28-placer-un-objet-dans-une-photo.md.

**Deux gestes AVANT toute géométrie :**
- **A. La source se lit comme le client la lira.** Un bateau-restaurant de 200 couverts au néon se lit « dîner-croisière collectif », pas « Private Tour ». Une source qui ment sur l'offre est fausse avant d'être mal placée : en changer.
- **B. Même point de vue que le fond.** Mesurer la plongée du fond (hauteur de caméra, horizon, px/m) et celle de la source. Une source photographiée au ras de l'eau ne se pose JAMAIS sur un fond pris en hauteur : on verrait son toit, on voit son flanc, et aucune homographie n'invente la face cachée. Écart de plus de ~5 deg = changer de source.

**Quand aucune source libre ne tient A et B :** éditer par IA le FOND SEUL (consigne : l'objet voulu, vu depuis la hauteur du fond), puis greffer le SEUL objet sur le fond en pleine résolution. Masque = différence entre la sortie IA et le fond, limitée à la zone de l'objet ; le reste reste l'original. Script de référence : `brochures/src-paris/agenda/_montage-privatetour/greffe_ia.py` (branche chantier/agenda-v35, livré en Agenda v36). [CORRIGÉ le 07/12/2026 : le script est versionné sur main, ajouté par `4e269ad76` le 28/09/2026 (Agenda v36) ; la branche chantier/agenda-v35 n'est plus à chercher ; source : `git ls-files brochures/src-paris/agenda/_montage-privatetour/greffe_ia.py`]

**Outil et licence de la sortie (gravé le 29/09/2026).** Leçon : `lessons/2026-09-29-une-image-generee-porte-la-licence-de-son-plan.md`.
- **Phase de test (cadre fixé par l'humain le 29/09/2026) :** la licence de la SORTIE (plan du service, ou licence des poids) se CONSIGNE en une ligne dans le sidecar, pour le futur passage en production. Elle ne bloque aucune pose, ne fait refuser aucune garde et ne se remonte pas à l'humain : aucun projet n'est exploité commercialement tant qu'il ne l'annonce pas lui-même. **Passage en production** : le champ racine `"production": true` de `doctrine/livrables-clients.json` (absent = phase de test ; il vaut pour tout le registre ; seul l'humain le fait passer à true). **Forme de la ligne consignée**, lue par la garde R4 ter le jour venu : `licence : <outil ou poids> (non commercial) ; à régulariser en production`.
- **Voie par défaut : l'outil local `image-locale`** (serveur MCP `editer_image`, `generer_image`, `agrandir_image`, `detourer_image`, ou `[racine-locale]`) : édition Qwen-Image-Edit-2511 sur [noeud] et sur [noeud], génération Z-Image-Turbo sur [noeud] (poids Apache-2.0), agrandissement Real-ESRGAN x4plus (BSD-3-Clause) et détourage BiRefNet (MIT) sur [noeud] ; sans compte, sans quota, sans limite de taille ni de format. **Magic Hour passe au second rang** (gardé en secours dans Composio, décision de l'humain du 29/09) : plan gratuit plafonné à 640 px et à UNE image par appel. **Image neuve avec des personnes, un véhicule ou des drapeaux : Nano Banana 3 par Composio d'abord** (22/12/2026, environ 0,07 USD en 2K, choix de l'humain), mode d'emploi dans `[competence-privee]`, table du geste 1 ; Z-Image-Turbo y avait rendu des gestes et une voiture impossibles.
- **Licences non commerciales à consigner** (préférer les permissives quand le choix est gratuit, sans rien bloquer en phase de test) : FLUX.1 Kontext dev, FLUX.2-dev, Qwen-Image-2.1 (son GGUF n'affiche aucune licence), `bria-rmbg` (pour rembg, passer `birefnet-general`, MIT), et les agrandisseurs 4x-UltraSharp et 4x-Remacri.
- **Une édition se mesure avant de se montrer :** corrélation des vignettes en niveaux de gris entre la sortie et le fond, hors zone de l'objet, au moins 0,9 (référence 29/09 : l'essai qwen3 de Magic Hour fait 0,92 ; le premier essai local, 0,25, a été refusé : scène recomposée). Sous le seuil, la sortie ne part ni en greffe ni en planche.
- **Édition locale, deux réglages mesurés le 29/09/2026 :** (1) la ZONE, qui est le réglage qui tient le fond : dès que l'on sait où va l'objet, passer `zone` (`x0,y0,x1,y1` en fractions de l'image, la même zone que celle de la greffe) ; seul ce rectangle est refait et le reste est gardé par construction (0,998 en 896×672, environ 35 minutes sur CPU). Sans zone, Qwen-Image-Edit recompose la scène même quand la consigne demande de tout garder (896×672 : 0,44, refusé). (2) la TAILLE, largeur et hauteur en multiples de 112 (l'outil les choisit seul quand on ne donne ni largeur ni hauteur : 896×672 pour un fond 4:3) ; hors de ces tailles la recomposition est pire (512×384 : 0,19 avec les modèles 2509 et 2511 ; 448×336 : 0,82). La mesure reste due : la zone garantit le fond, pas le cap ni l'échelle de l'objet, qui se jugent à l'œil et se rejouent en changeant la graine. [SUPERSÉDÉ le 07/12/2026 pour « qui se jugent à l'œil » : ne plus juger à l'œil le cap ni l'échelle de l'objet greffé ; règle en vigueur : on les MESURE d'abord, le cap par la droite avant-sortie marquée en pixels (geste 2 ci-dessous), l'échelle par les px/m d'un repère de taille connue à la même profondeur (geste 4 ci-dessous), et l'on ne regarde qu'après la mesure ; source : `verrou-de-finition`, section « Mesurer, jamais juger à l'œil » (aucune position ni taille ne se juge à l'œil, on l'EXTRAIT par outil), héritée de `verrou-de-coherence`, « Principe souverain : mesurer, jamais présumer » (corps porté au dépôt le 25/06/2026, commit `839e28dcb` ; aucune source du dépôt ne date ce principe au jour près)]

**Sept gestes binaires, avant de montrer quoi que ce soit :**
1. **Où mène la voie ?** Nommer la sortie naturelle de l'objet (l'arche, pas la pile ; la route, le trottoir) et la marquer en pixels.
2. **Cap** : la droite avant vers sortie ne coupe AUCUN quai, mur, rive ni foule avant la sortie. Joindre l'image du cap à l'aperçu.
3. **Orientation** : une source de profil ne se pose que là où le cap est parallèle au plan de l'image ; sinon homographie (l'avant qui s'éloigne plus petit et plus haut) ou autre source.
4. **Échelle par profondeur** : un repère de taille connue à la même profondeur (passant 1,7 m, arche, voiture) donne les px/m à cette hauteur d'image ; chaque extrémité de l'objet se dimensionne à SA profondeur, et l'objet doit tenir sous ce qu'il traverse (tirant d'air d'une arche).
5. **Ligne de contact** (flottaison, sol) sur le plan de la scène ; reflet ou ombre collés à la ligne et pivotés avec l'objet ; aucune gîte qui n'existe pas dans la source.
6. **Sujet** : si l'objet est le sujet, il occupe le premier plan ; trop grand pour tenir entier, il se coupe au bord du cadre plutôt que d'être réduit.
7. **Retouche de marque** : cloner ou interpoler la surface voisine, jamais flouter (le flou laisse une tache).

Vérification avant de montrer : juges indépendants (cap, perspective, intégration) ; un « présentable » par moins de deux juges ne part pas.

## Personnes, véhicules, marques : la question se pose AVANT la pose, et un effacement se prouve avant de se promettre (ancrage du 28/09/2026)

Cas payés (brochures Paris, fautes TAB-08 et CS-02). Ordre du 21/08/2026 : « Les photos où il y a des véhicules ou personnes, supprime-les toi-même proprement », puis, faute d'effet : « efface les de la photo proprement ou DIS MOI [...] quel site ou autre IA je dois utiliser ». L'effacement maison (détection YOLO puis remplissage LaMa) a été promis sans être prouvé : traînées sur la fresque de la Bourse de Commerce, fantômes sur le Louvre, Orsay et Picasso ; Gustave Moreau jamais traité (environ 7 visiteurs au premier plan du Cultural Spots v18 servi, constat du 28/09) ; un vendeur et des passants sur le marché de Noël du v18. La règle vivait dans un handoff (« à graver par W2 ») et dans le motif à DÉDUIRE d'une photo éliminée, jamais comme question posée avant la pose.

**Trois gestes fermés, dans cet ordre :**
1. Par candidat, avant la pose : un visage net, un groupe au premier plan, un véhicule, une plaque, une marque ou un nom de compagnie sont-ils visibles ? Oui = candidat suivant. Seule exception : une foule lointaine et floue qui fait l'ambiance d'un marché ou d'une rue, jamais un visage net.
2. Aucune candidate propre : effacer, puis regarder l'AVANT/APRÈS à 100 % sur la zone effacée AVANT d'écrire « effacé ». Traînée, fantôme ou texture répétée visible = échec, dit tel quel dans le tour.
3. Échec de l'outil maison : le DIRE dans le tour et passer à la voie qui a tenu le 28/09, l'édition d'image par IA sur le fond (section « Montage » ci-dessus) ; jamais promettre une seconde passe du même outil.

automatisme : aucune garde ne tranche, un détecteur de personnes rougirait sur les œuvres (tableaux, statues) qui sont le sujet même d'un musée ; la question vit dans la lecture de la planche (geste 2 de la section « L'image se lit par l'AUDIENCE »).

## Un candidat vit en zone de préparation, jamais à l'emplacement canonique (ancrage du 28/09/2026, faute AG-34)

Cas payé : le montage raté n°3 du Private Tour écrit dans `assets/privatetour.jpg` avant validation, avec le risque d'une v36 bâtie dessus ; l'humain a dû exiger « montre-le moi pour validation avant toute pose ». Question fermée : le sidecar de l'image porte-t-il « PLANCHE VUE » ? Non = elle vit sous `_montage-<clé>/` ou `candidats/`, jamais sous `assets/<clé>.jpg`. Filet Code : R4 de `engine/hooks/livrable_client_gate.py` (sha du sidecar différent de l'image = refus du bâtisseur).

## Composition

Compose avec les disciplines de rendu visuel et `verrou-de-coherence` (mesure avant livraison). Distincte : ne touche pas au gabarit ni à la cohérence multi-parties, seulement à la fidélité de l'objet représenté.

Voisines des livrables [societe] et [societe] (ajout du 07/12/2026, corrections du lot 5) : `canon-du-passe` tient la MISE EN PAGE validée de la couverture et de la dernière page et renvoie ici pour le canon des objets (ses lignes 30 et 151) ; `[competence-privee]` tient QUI émet le livrable où l'image se pose. Avant de sourcer ou de rendre une image pour un lieu déjà servi, chercher d'abord l'image déjà validée : sidecar portant « PLANCHE VUE » ou liste `PLANCHE-VUE-HERITAGE.txt` du dossier d'assets (contrat du sidecar, `[competence-privee]`, section « Une photo se LIT par l'audience avant de se poser »), puis l'archive à rebours (ARCHIVE-FIRST, G16, `~/.claude/CLAUDE.md` : ne pas re-générer un artefact réputé exister sans fouille) ; ne sourcer ou rendre une nouvelle image qu'après.

Déclenchement marqué **pré-prod** tant qu'il n'est pas passé au `banc-de-declenchement`. [SUPERSÉDÉ le 07/12/2026 pour « marqué pré-prod » : ce marqueur est levé ; règle en vigueur : section « L'image se lit par l'AUDIENCE », paragraphe « Où ça mord » (20/09/2026) : le déclenchement par ce corps a été mesuré absent, le gate R3 de `engine/hooks/livrable_client_gate.py` mord sans dépendre de lui]

## L'opacité est une MESURE, pas une couleur déclarée (gravé le 08/08/2026)

Une plainte sur un **rendu** ne se vérifie jamais sur la **déclaration**.
« C'est déjà déclaré blanc pur » ne répond pas à « ça ne paraît pas blanc » :
entre les deux il y a la composition alpha, la compression de la source et le
fond sur lequel l'objet se pose.

Cas d'école, logotype hôtel client. Le détourage faisait `alpha = 255 - gris`,
ce qui est correct sur un tracé noir. L'encre réelle mesurait **#4C4C4A**, un
gris moyen, donc le cœur du tracé n'atteignait que **180/255 d'opacité** et
**aucun pixel n'était pleinement opaque**. La couleur était juste, l'alpha ne
l'était pas.

Geste :

1. Mesurer l'encre dominante de la source avant tout détourage. Ne jamais
   supposer un tracé noir.
2. Réétalonner l'alpha par un facteur **mesuré** : `facteur = 255 / (255 - gris_encre)`,
   puis `alpha' = min(255, alpha * facteur)`. Le cœur monte à 255, la rampe
   d'antialiasing des bords reste proportionnelle, donc ni crénelage ni halo.
3. Rendre l'avant/après dans la sortie : gris de l'encre, alpha du cœur,
   comptage des pixels opaques, facteur appliqué.
4. Contrôler sur le **rendu final** (pixmap du PDF, pas le PNG source), et
   présenter chaque variante **sur son vrai fond**, jamais sur un damier.

Règle générale à retenir : quand quelqu'un signale un écart entre ce qu'il voit
et ce qui est censé être, la première hypothèse est que le code a raison sur
l'**intention** et tort sur l'**effet**.


<!-- greffe-la-cmap-ment-seul-le-rendu-prouve-2026-08-14 -->

## [noeud] CMAP D'UNE POLICE EXTRAITE MENT : SEUL LE RENDU PROUVE

_Occurrence datée du 14/08/2026, brochure [societe]. Elle DURCIT la leçon déjà gravée
« une police extraite d'un PDF est un sous-ensemble », qui disait le fait mais pas la sonde._

La leçon existante avertissait qu'un sous-ensemble ne porte que les glyphes déjà employés.
J'ai donc voulu VÉRIFIER avant de composer, et j'ai vérifié la mauvaise chose.

### Le faux vert, mesuré

`JDGWUW+Vogun-Medium` extrait du PDF annonce **394 glyphes en cmap**, couverture latine
complète, tous les accents français présents, `À Â Ç È É Ê Î Ô Ù Û à â ç è é ê ë î ï ô ù û ü
œ æ « » ’`. Sur cette seule mesure, la police paraissait utilisable.

Composée puis **rastérisée et regardée**, elle rend une ligne quasiment vide : seuls `é`
et `’` sortent. Tout le reste est du blanc. Le PDF se génère, s'ouvre, se lit, se mesure
comme un fichier valide. Aucune exception, aucun avertissement.

### Pourquoi la cmap ment

La cmap est une **table de correspondance**, elle dit vers quel identifiant de glyphe pointe
un caractère. Le sous-ensembleur la conserve souvent entière parce qu'elle est petite, et ne
retire que les **contours** des glyphes non employés. Le pointeur reste, la forme est partie.

Corollaire qui vaut au-delà des polices : **une table d'index n'est pas un inventaire de
contenu.** Vérifier la présence d'une entrée ne prouve jamais la présence de ce qu'elle
désigne.

### Les deux sondes, dans cet ordre

1. **Contours** : parcourir les glyphes visés avec un stylo de mesure et rejeter ceux dont
   les bornes sont vides. Attention, sur les glyphes COMPOSÉS cette sonde rend elle-même des
   faux négatifs, elle ne suffit donc pas.
2. **Rendu, souveraine** : composer une planche avec exactement les caractères dont on a
   besoin, la rastériser, et **la regarder**. C'est la seule preuve. Deux minutes. [SUPERSÉDÉ le 07/12/2026 pour « la regarder. C'est la seule preuve » : ne plus prouver la présence des glyphes par le seul regard ; règle en vigueur : sur la planche rastérisée, la présence de chaque caractère se MESURE d'abord, puis on regarde après la mesure ; source : `verrou-de-finition`, « Mesurer, jamais juger à l'œil », et `verrou-de-coherence`, « Principe souverain » et ses outils PDF ; méthode de mesure proposée le 07/12/2026 (aucune source du dépôt ne l'écrit encore) : boîte du caractère par PyMuPDF `get_text`, encre comptée dans cette boîte sur le `get_pixmap`, une boîte sans pixel d'encre = glyphe absent]

### Et quand la police manque vraiment

Chercher l'originale d'abord, et vérifier sa licence. Vogun est une police **commerciale**
de Yukita Creative : on ne la télécharge pas sur un site de piratage parce qu'un livrable
presse. On substitue avec une police libre, on choisit la substitution **à l'œil sur une planche comparative au corps réel** [SUPERSÉDÉ le 07/12/2026 pour « à l'œil » : ne plus choisir la substitution au seul regard ; règle en vigueur : sur la planche comparative au même corps, rastérisée, les écarts mesurables contre le texte d'origine se MESURENT d'abord, et le regard ne départage qu'après la mesure ; source : `verrou-de-coherence`, « Principe souverain » (aucune taille ni position ne se juge à l'œil), `verrou-de-finition`, « Mesurer, jamais juger à l'œil » ; méthode de mesure proposée le 07/12/2026 (aucune source du dépôt ne l'écrit encore) : chasse de la ligne, hauteur d'x, hauteur de capitale, position de la ligne de base]
contre le texte d'origine, jamais sur un nom de famille
typographique, et **on dit l'écart au commanditaire** avec le geste qui le lève s'il détient
le fichier sous licence.

Substitutions retenues ce jour-là, pour mémoire de méthode : Playfair Display 600 pour un
display serif à fort contraste, Carlito pour Calibri (clone métrique, substitution invisible).

## L'image se lit par l'AUDIENCE, pas par le sujet : « ce que le nom évoque au lecteur » (gravé le 20/09/2026, ordre)

Cas payé, Agenda client v30 : pour « marché de Noël des Tuileries », une grande roue derrière une grille, techniquement prise au
marché. l'humain : « est-ce que tu vas chercher l'intérêt des humains pour ce marché, est-ce qu'ils pensent à la Grande Roue ? Tu
n'as pas ce processus de réflexion [...] les touristes ne pensent certainement pas à ça ». Même jour : un détail architectural
pour la Fondation Louis Vuitton, une façade derrière sa grille pour le Musée du Luxembourg, un château vu du ciel réduit à un
timbre. Le canon de cette compétence disait « la forme TYPIQUE, celle qu'évoque son nom » ; il manquait le sujet de la phrase :
évoque À QUI. La fidélité se juge dans la tête du LECTEUR VISÉ, jamais dans la mienne ni dans celle du photographe.

**Geste, fermé et dans cet ordre :**

1. Écrire la lecture attendue en 6 mots AVANT toute recherche, au nom du lecteur visé (« un chalet illuminé, vin chaud » pour
   un touriste américain qui lit *Christmas market*). Sonde : la ligne `lecture attendue : « ... »` existe dans le sidecar de la
   photo. Absente = la recherche n'a pas commencé.
2. Regarder la planche contact et cocher UNE case par candidat : « se lit comme la lecture attendue » oui/non. Seuil : un
   candidat coché non ne se pose jamais, même s'il est le seul, même s'il vient du site officiel.
3. Refus à l'œil, sans exception : vue aérienne (l'édifice trop petit dans son cadre), détail ou fragment, façade derrière une
   grille, attraction de foire, plat en gros plan, un tableau de plus quand le volume en porte déjà un.
4. Par genre, la lecture par défaut : musée = une salle avec des œuvres ; château = l'édifice qui remplit le cadre à hauteur
   d'homme ou d'eau, sinon une salle d'apparat ; marché de Noël = chalets et lumières ; restaurant = la salle ; jardin = l'allée
   ou le bassin, pas la grille.
5. Sur Wikimedia Commons, les salles d'un musée vivent dans la catégorie « Interior of <musée> » (et ses sous-catégories de salles) ; la recherche plein texte rend surtout façades, objets de collection et photos hors du lieu (l'abbaye de Chaalis classée sous Jacquemart-André, faute CS-04 du 22/08/2026). Chercher d'abord la catégorie, lire le titre et l'URL avant la planche.

Où ça mord : Code = `engine/hooks/livrable_client_gate.py` (R3 : sidecar sans « lecture » = refus) ; Chat = ce geste, servi par le
plugin, et la question D de `[competence-privee]`. Ce cas lève le marqueur pré-prod de cette compétence : le déclenchement
« dès qu'on source, rend ou intègre une image » a été mesuré absent le 20/09/2026 (quatre photos posées sans que ce corps se
charge), d'où le gate mécanique qui ne dépend plus de lui.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « image fidèle », « rends-le fidèle », « fidélité d'image », « photo de lieu » (transcrits « image fidel », « rends le fidèle », « photo du lieu »). Une plainte orale du type « ça ressemble pas à un pois chiche » ou « on voit pas le musée » vaut déclencheur.
- **Sortie à l'oral.** Une image ne se décrit pas à la voix en guise de livraison, et une planche de candidats ne se lit pas. Le rendu, la planche et le sidecar « lecture » partent côté machine (zone de préparation, puis emplacement canonique) ; la voix dit en une phrase ce qui a été posé et où le regarder.
- **Pas d'autorisation** pour le choix évident : la forme canonique de l'objet et la lecture par l'audience se tranchent seules. Seule la question AVANT la pose sur les personnes, véhicules et marques reste due, posée en une phrase. [CORRIGÉ le 07/12/2026 : cette « question » n'est pas posée à l'humain, c'est le test fermé que je fais moi-même par candidat avant la pose (section « Personnes, véhicules, marques », geste 1, 28/09/2026 ; ordre du 21/08/2026 « supprime-les toi-même proprement ») ; un échec de l'effacement, lui, se dit dans le tour (même section, gestes 2 et 3) ; source : cette même section du corps]
- **Travail de fond.** Sourcer, rendre, mesurer l'opacité, vérifier la lecture : ouvrier côté machine (compétence `spawn-cli-autonome`), qui pose dans le livrable et notifie avec un aperçu consultable.
- **Limite de l'outil d'attente.** Jamais « j'attends le rendu puis je l'intègre » : après expiration, seules les lectures marchent. L'ouvrier rend, vérifie et intègre lui-même ; la voix lit son verdict de lecture.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
