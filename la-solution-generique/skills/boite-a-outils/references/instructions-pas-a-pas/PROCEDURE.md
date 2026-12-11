---
name: instructions-pas-a-pas
portee: ouverte
description: "Se déclenche dès que je livre à un humain des instructions PAS-À-PAS sur une interface (app / site / OS / téléphone). Règle DURE de l'humain, faute récurrente câblée : ne sauter AUCUNE étape intermédiaire, nommer chaque élément EXACTEMENT comme à l'écran (mots anglais d'une page FR gardés en anglais), et si un libellé exact est inconnu, DEMANDER une capture au lieu de l'inventer. Mieux qu'instruire : FAIRE le geste moi-même quand le nœud le permet (Pont AGIR, API, ADB), n'instruire que ce qui doit se passer sur l'écran de l'humain. Déclencheurs : « dis-moi comment faire », « guide-moi », « je clique où ». Encore plus strict pour un utilisateur non technique."
---

# Instructions pas-à-pas exactes

Ordre (24/07, faute récurrente, verbatim) : « ne JAMAIS sauter d'etapes intermediaires
(ENCORE PLUS pour les utilisateurs non techniques), s'assurer d'exactement la mentionner telle
qu'elle apparait ET la donner avec l'exacte meme orthographe que la page en francais (donc les
mots anglais sur la page FR le restent). Je veux serieusement que ca n'arrive plus jamais. »

## Les 4 règles DURES (avant de rendre la moindre procédure d'interface)

1. **ZÉRO étape sautée.** Entre le point de départ (l'app fermée, ou l'écran d'accueil) et l'action
   finale, CHAQUE tap, chaque écran, chaque retour en arrière a SA propre ligne numérotée. Le test :
   quelqu'un qui n'a jamais vu l'app doit pouvoir suivre sans deviner un seul geste. Entre « ouvre
   l'app » et « ouvre le dossier X » il y a presque toujours 2-3 taps : ils se nomment tous.
2. **Libellé EXACT, verbatim, entre guillemets.** On écrit le texte du bouton/menu MOT POUR MOT tel
   qu'il s'affiche, pas une paraphrase (« le menu en haut » = interdit ; « le bouton **☰** en haut à
   gauche » ou le libellé exact = requis).
3. **Orthographe de SA page.** Un mot ANGLAIS affiché sur une interface FR reste en anglais ; un mot
   FR reste en FR. On ne traduit ni ne francise/anglicise jamais un libellé affiché.
4. **Inconnu => on DEMANDE, on n'invente pas.** Si je ne connais pas avec CERTITUDE le libellé exact
   ou la séquence exacte d'une app/version donnée, je demande une **capture d'écran** (ou de me lire
   l'écran) et je donne les taps à partir de ce que je vois. Inventer un libellé plausible = la faute.

## Mieux qu'instruire : FAIRE

Quand le geste est faisable via l'omnipotence du noeud (Pont AGIR, API, ADB/Shizuku), le FAIRE moi-même
plutôt que de faire cliquer l'humain (cf. la note mémoire native `noeud-omnipotent-rend-la-piece-jointe-inutile`,
qui n'est pas un fichier du dépôt : identifiant recensé par `engine/memoire/cartographier.py` l. 177). On
n'instruit un humain sur une UI QUE quand le geste doit se passer sur SON écran (mobile en main, etc.).

## Navigateur de la flotte et fichier à ouvrir (ajout du 07/12/2026)

- **Navigateur = Brave.** Sur la flotte ([noeud], [noeud], [noeud], [noeud], [noeud], [noeud]), « Chrome » veut dire Brave (`CLAUDE.md` du dépôt l. 117,
  « CHROME = BRAVE », ordre du 07/12/2026) : une procédure de navigateur donne les libellés de Brave tels qu'ils
  s'affichent (règles 2 et 3), jamais ceux de Chrome de mémoire.
- **Fichier ou dossier à ouvrir.** L'étape qui désigne un fichier ou un dossier à ouvrir porte le lien cliquable de
  l'open-helper À CÔTÉ du chemin absolu en clair, qui reste le secours (`CLAUDE.md` du dépôt l. 48, « LIENS CLIQUABLES »,
  convention du 11/07/2026 ; le jeton se lit à sa source, jamais recopié).

## Automatisme
- Gate Stop `instructions_pas_a_pas_gate.py` : détecte une procédure d'interface sans checkpoint et
  exige le marqueur `[PAS-A-PAS: ...]` attestant la passe des 4 règles. Échappatoire = le marqueur,
  comme `geste_physique_gate`.
- Gâchette always-on dans `~/.claude/CLAUDE.md` (miroir versionné au dépôt : `bootstrap-code/CLAUDE-md-global-cli.md`, ligne « INSTRUCTIONS PAS-À-PAS (G15 »).
- Leçon `lessons/2026-07-24-instructions-pas-a-pas-labels-exacts.md`.

## Moisson du 15/08/2026

**Décrire l'effet n'est pas donner les étapes.** Verbatim de l'humain le 15/08 : « ce que
ça déclenche ou le décrire, ce n'est pas donner les étapes succinctes pour le faire ».
Une consigne qui nomme le résultat visé, l'endroit où aller ou ce qui va se produire
n'a pas encore livré d'instruction : il manque la suite ORDONNÉE des gestes, chacun
nommé comme il apparaît à l'écran.

**Une leçon promue mais pas encore livrée en organe NE MORD PAS.** Cette compétence ne
s'est pas déclenchée alors que je livrais des instructions à un humain sur une
interface, dans le tour SUIVANT celui où la règle venait d'être promue. C'est
l'argument le plus fort pour la garde mécanique : elle marche quand l'attention ne
marche pas.

<!-- greffe-interdiction-en-tete-2026-09-17 -->

## Commandes affichées par une page tierce : l'interdiction en tête (17/09/2026)

Cas : session Chat 2026-09-17#3, page d'accueil de Firecrawl. l'humain a lancé deux jeux de commandes que la page lui montrait, avant d'avoir lu la mise en garde, glissée dans un paragraphe. Coût : 28 compétences hors canon mises en quarantaine, et une entrée MCP en portée locale qui masquait l'entrée canonique.

1. Dès qu'une page tierce affiche des commandes à coller (npx, claude mcp add, curl, installateur), la PREMIÈRE ligne de la réponse dit, à l'impératif, lesquelles ne pas lancer. L'explication vient après.
2. Pour une commande à lancer quand même, donner la variante maison : `--skip-skills`, portée explicite (`--scope user`), ou « ne lance rien, je le fais ».
3. Commande déjà lancée : lire l'historique PowerShell (clés masquées) et les dates des réglages des agents avant de répondre que tout va bien.

Leçon : `lessons/2026-09-17-une-page-de-vendeur-montre-des-commandes.md`.

## Fenêtres Windows : les annoncer avant, les expliquer par les journaux (28/09/2026)

Plainte de l'humain, récurrente sur [noeud] et [noeud] : des fenêtres surgissent sans qu'il sache qui les demande ni quoi répondre. Mesure du 28/09 sur [noeud] : 21h09 « Sécurité Windows », clé d'accès pour le RpId google.com (journal `Microsoft-Windows-WebAuthN/Operational`, événement 1103), déclenchée par la connexion Google d'un site tiers ; 21h12 fenêtre de l'app Claude « autoriser l'acces a Brave, Chrome, Firefox, Comet » (request_access), déclenchée par Claude sans annonce.

1. AVANT tout geste qui fait surgir une fenêtre chez l'humain (request_access, UAC, élévation, OAuth, dialogue d'app) : l'annoncer, avec son titre exact, ce qu'elle demande, quoi cliquer et pourquoi. C'est une étape de la procédure, elle a SA ligne.
2. Une procédure qui passe par un site tiers prévient des fenêtres que CE site peut ouvrir (connexion Google avec clé d'accès = « Sécurité Windows »).
3. À « c'est quoi cette fenêtre ? » : mesurer sur le noeud concerné, jamais deviner. Sonde : `powershell -NoProfile -File [racine-locale] -Minutes 15` (fenêtres ouvertes, WebAuthN avec RpId, Security 4648, invite UAC), en local ou par le pont `run_powershell`.
   Ce chemin absolu est celui du montage de [noeud] ; ailleurs (autre nœud, worktree seul), lancer `engine/fenetres/quelle-fenetre.ps1` depuis la racine du dépôt : un chemin absolu absent ne prouve pas une sonde absente.

Leçon : `lessons/2026-09-28-annoncer-les-fenetres-windows-avant-qu-elles-surgissent.md`.

## Un service tiers se sonde AVANT de faire agir l'humain (28/09/2026)

Cas payé (chantier brochure-paris-client, faute AG-38) : l'humain envoyé créer un compte et une clé Magic Hour, avec la connexion Google et sa fenêtre « Sécurité Windows », avant que les limites du gratuit ne soient mesurées (640 px, une image par appel, formats limités) ; liens Composio expirés en 10 minutes, à régénérer. Verbatim : « encore un truc prétendu gratuit avec trop de restriction ».

1. Question fermée avant toute étape qui demande à l'humain un compte, une clé, un paiement ou une connexion : ai-je lu, à la source (page tarifs, documentation de l'API, essai sans compte), que ce service rend CE que la tâche exige (résolution, nombre d'appels, format, licence d'usage commercial) ? Non = aucune étape humaine ; la mesure d'abord, et le chiffre lu s'écrit dans l'étape.
2. Un lien à durée de vie courte se génère au moment où l'humain est devant, et sa durée s'annonce dans l'étape (« lien valable 10 minutes »).

Leçon : `lessons/2026-09-28-un-service-tiers-se-sonde-avant-de-faire-agir-l-humain.md`.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclenchement inchangé** : dès qu'une procédure d'interface est livrée à un humain, y compris à la voix (« dis-moi comment faire », « guide-moi », « je clique où »). C'est la surface où la règle est la plus fragile : l'humain a souvent les mains et les yeux sur l'écran.
- **Sortie à l'oral : UNE étape par réplique**, jamais la procédure entière d'un bloc. Chaque étape dit le libellé EXACT de l'écran, prononcé tel qu'il est écrit (un mot anglais reste anglais : « appuie sur Settings »), puis on attend qu'il dise « c'est fait » ou ce qu'il voit avant l'étape suivante. Aucune étape intermédiaire sautée, même à l'oral.
- **Libellé inconnu** : faire LIRE l'écran à voix haute (« dis-moi ce qui est écrit sur les boutons ») ou demander une capture, jamais inventer.
- **Ce qui ne se dicte pas** : commande, chemin, URL, mot de passe. Ils partent côté machine (fichier ouvert, message, presse-papiers) et la voix dit où les trouver.
- **Pas d'autorisation** pour passer à l'étape suivante une fois l'étape confirmée. Et mieux qu'instruire, FAIRE : si le geste est faisable par l'omnipotence du nœud, un ouvrier côté machine le fait (compétence `spawn-cli-autonome` ou pont AGIR), la voix annonce le résultat.
- **Limite de l'outil d'attente** : un geste machine prévu « après l'attente » ne part jamais ; l'ouvrier fait le geste lui-même, la voix lit le résultat.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
