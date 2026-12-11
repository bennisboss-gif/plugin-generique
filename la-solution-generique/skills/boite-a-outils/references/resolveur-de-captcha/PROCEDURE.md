---
name: resolveur-de-captcha
portee: ouverte
description: "Résolveur de captcha : décode un captcha que la personne a sous les yeux et lui rend un GUIDE pour le passer ELLE-MÊME (accès légitime ; l'humain clique, pas un bypass de masse). Type maîtrisé = cliquer les caractères DANS L'ORDRE (ex. 请依次点击). Méthode : voir l'image en pleine res, lire la consigne (la traduction du navigateur la CORROMPT, la couper), détecter les cibles par leurs pixels, CONFIRMER chaque caractère par crop+vue (jamais à l'oeil sur capture compressée), RENDRE une image à pastilles numérotées 1-2-3 dans l'ordre de clic, jamais des positions vagues qui embrouillent. APPRENTISSAGE : un registre de TYPES qui grandit, chaque nouveau type absorbé en recette et suivant les MAJ fournisseurs, promu via skill-forge. S'AUTO-DÉCLENCHE quand un captcha est présenté et que la personne est bloquée. DÉCLENCHEURS : 'résous le captcha', 'le captcha', 'décode le captcha', 'aide-moi sur ce captcha'. Jamais noyé dans un copier-coller. Compose : skill-forge."
---

# Résolveur de captcha

Décode un captcha que la personne a sous les yeux et lui rend un guide clair pour le passer. Premier jalon d'une capacité qui vise, à terme, à savoir lire et guider TOUS les types de captcha en apprenant chacun au fur et à mesure.

## Périmètre et honnêteté (garde souveraine)

- **Assistance à l'accès légitime de la personne elle-même.** On aide un humain à LIRE un captcha qu'il a le droit de passer (inscription à son propre compte, connexion). C'est lui qui clique. Ce n'est PAS un solveur automatique branché pour défaire en masse une protection anti-bot.
- **Mode actuel = décoder + guider, pas cliquer.** L'outil produit une image annotée + l'ordre de clic. Il ne valide pas le captcha à la place de la personne. Le dire franchement.
- **Sortie minimale d'abord.** Donner l'ordre de clic / l'image annotée EN PREMIER. Les mises en garde viennent après, courtes. Ne jamais noyer la réponse utile sous des paragraphes de conseils (raté réel : la personne bloquée veut le résultat, pas un cours).

## Type maîtrisé : captcha "cliquer les caractères dans l'ordre"

Le captcha affiche une consigne du type **请依次点击 : X Y Z** (= "cliquez DANS L'ORDRE : X, Y, Z") au-dessus d'une image où les mêmes caractères sont dispersés. Il faut cliquer les caractères dans l'ordre de la consigne, puis le bouton de confirmation (确定).

Pipeline (validé en conditions réelles, 25/06) :

1. **Voir l'image en pleine résolution** (view sur le fichier), pas se fier à la vignette. `view` est un outil de Claude Chat Claude.ai ; sur Claude Code (Claude Code CLI ou Claude Code Claude.ai), lire l'image avec l'outil Read, qui affiche les images.
2. **Lire la consigne** après 请依次点击 : noter les caractères cibles ET leur ordre. *Si la personne a une traduction de navigateur active, elle CORROMPT la consigne* (elle réécrit les idéogrammes en mots, ex. "Cheng chante") -> lui dire de la couper sur la popup avant de lire.
3. **Détecter les cibles** dans l'image par leurs pixels colores (les caractères sont en orange/jaune sur fond photo). Seuillage couleur (ex. R élevé, B bas), clustering en blobs, centroïde de chaque blob. Donne des POSITIONS fiables, mécaniquement, sans deviner à l'oeil.
4. **CONFIRMER l'identité de chaque caractère** : croper chaque cible et la VOIR, pour vérifier quel idéogramme est à quelle position. Étape non négociable : lire des idéogrammes à l'oeil sur une capture compressée n'est PAS fiable, c'est la source d'erreur n1.
5. **Mapper l'ordre de la consigne sur les positions** : ordre 1 = où est le 1er caractère de la consigne, etc.
6. **Rendre une image annotée** : sur une copie de l'image, poser des **pastilles numérotées translucides (1, 2, 3...)** sur chaque cible, dans l'ordre de clic, le caractère restant visible dessous, fines flèches d'ordre entre elles. Sortir via present_files. C'est ÇA le livrable, pas une description. `present_files` est un outil de Claude Chat Claude.ai ; sur Claude Code, écrire l'image annotée dans un fichier et donner son chemin absolu en clair, plus le lien d'ouverture en un clic de l'open-helper quand la personne est l'humain sur [noeud] (CLAUDE.md du dépôt, « LIENS CLIQUABLES / OUVERTURE EN UN CLIC » : le chemin en clair reste toujours, le lien est le bonus).
7. **Dire l'action** : "clique dans l'ordre des pastilles 1 -> 2 -> 3, puis le bouton de confirmation 确定." Si le captcha se régénère, demander la nouvelle capture et re-annoter (les positions changent à chaque tirage). Cas d'un nœud de la flotte : quand le captcha s'affiche dans un navigateur que je pilote, la nouvelle capture ne se demande pas, je la prends moi-même (CLAUDE.md du dépôt, « LIRE LES LOGS / L'ETAT MOI-MEME » : jamais faire copier-coller à l'humain ce que je peux lire), et le navigateur à piloter est le Brave de [noeud] ([competence-privee], section « Chrome = Brave », paragraphe « Le navigateur à piloter est celui de [noeud] », ordre du 06/12/2026). Je prends la capture, le clic reste à la personne (garde souveraine ci-dessus). Cas d'une personne hors flotte : la capture se demande à elle, comme avant.

## Non-faire (gravés de ratés réels, 25/06)

- **Jamais de description de position à la place de l'image** ("au milieu", "en bas à gauche") : ambigu, ça embrouille, ça a fait perdre du temps. TOUJOURS l'image numérotée.
- **Jamais lire les idéogrammes à l'oeil sur capture** : confirmer par crop+vue. La consigne et l'image peuvent utiliser des POLICES différentes du même caractère -> matcher par l'identité du caractère (son radical, sa structure), pas par la forme au pixel.
- **Échec systématique = environnement, pas l'ordre.** Si ça échoue à CHAQUE tentative quel que soit le clic, suspecter le navigateur : certains (ex. Brave avec ses protections / blocage du fingerprinting canvas) cassent la validation en silence. Conseiller de baisser les protections pour ce site ou d'ouvrir dans un autre navigateur, plutôt que de re-deviner l'ordre. Brave est le navigateur de toute la flotte, « Chrome = Brave » ([competence-privee], section « Chrome = Brave », ordre du 07/12/2026) : sur un nœud de la flotte, c'est le Brave de [noeud] qui se règle, voir cette section avant de conseiller un autre navigateur.
- **"获取验证码失败" (échec d'envoi du code) = étape SUIVANTE**, pas le captcha. Si le captcha passe mais que le code SMS ne part pas, c'est un autre problème (numéro, fournisseur), le signaler comme tel.

## Doctrine d'apprentissage (le coeur évolutif)

Le but n'est pas un seul type, c'est d'absorber TOUS les captchas au fil des rencontres et de suivre les MAJ des fournisseurs.

- **Registre de types.** Tenir une liste des TYPES de captcha rencontrés, chacun avec sa recette (comment lire sa consigne, comment localiser ses cibles, comment produire le guide). Type 1 = cliquer-dans-l'ordre des caractères (ci-dessus). Types à venir, à ajouter quand ils se présentent : grille d'images ("sélectionnez toutes les X"), slider/puzzle à glisser, rotation d'image, OCR de texte déformé, petit calcul, audio.
- **Apprendre au vol.** Face à un type INCONNU : le traiter au mieux sur le moment, PUIS graver sa recette dans le registre pour la prochaine fois. La promotion d'une nouvelle recette passe par **skill-forge** (même logique que les dictionnaires de corrections : on apprend une fois, on ne refait plus l'erreur).
- **Suivre les MAJ.** Quand un fournisseur connu change le format de son captcha, mettre à jour sa recette. Une recette n'est jamais figée.

## Composition (anti-doublon)

- **skill-forge** : promeut et livre les nouvelles recettes / mises à jour du registre. Le résolveur ne gère jamais sa propre livraison.
- Aucun chevauchement avec [competence-privee] (audio), image-fidele (rendu fidèle d'objets), passeur-de-sens (clarté du langage) : net-neuf.

## Format de sortie

Bref. L'image annotée numérotée + une ligne d'ordre de clic. Mises en garde courtes, après, seulement si utiles.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « Le captcha » (transcrit « capcha », « kaptcha », « le cap chat »), « résous le captcha », « décode le captcha », « aide-moi sur ce captcha ».
- **Sortie.** L'image annotée à pastilles reste LE livrable, en vocal aussi : elle s'affiche dans la conversation ou s'ouvre côté machine sur l'écran de la personne. La voix ne décrit JAMAIS une position (« en haut à gauche ») : elle dit l'ordre, « pastille un, puis deux, puis trois, puis le bouton de confirmation ».
- **Pas d'idéogramme prononcé.** La voix ne tente pas de lire les caractères chinois à voix haute : l'image numérotée porte l'identité, la voix porte l'ordre.
- **Ne pas demander** « je l'annote ? ». Seule demande légitime : la capture, si elle manque ou si le captcha s'est régénéré ; et la traduction du navigateur à couper, dite en une phrase. Sur un nœud de la flotte, la capture ne se demande pas : elle se prend dans le Brave de [noeud] (voir l'étape 7 et [competence-privee], section « Chrome = Brave »).
- **Attente.** Rien à attendre : un captcha régénéré se re-annote sur la nouvelle capture, jamais sur l'ancienne.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
