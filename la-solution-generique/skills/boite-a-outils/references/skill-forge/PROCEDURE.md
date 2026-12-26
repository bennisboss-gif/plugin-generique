---
name: skill-forge
description: "publie le plugin : Point unique de livraison des competences : aucune competence ne gere sa propre mise a jour, tout passe ici (production du corps installable, etiquette, ecrasement propre, adaptation a l'appareil, verification de livraison, routage des descriptions et des dictionnaires -- mecanique detaillee dans le corps). ORDRE 13/08/2026 : le rituel de standby est ABOLI, plus aucun paquet ni aucune phrase magique a dire ; livrer = ecrire dans skills/ au canon, pousser sur main, puis METTRE A JOUR SOI-MEME le plugin (la-solution-chat, la-solution-claude-code) et le PROUVER par la sonde marketplace, en autonomie, sans geste de l'utilisateur. S'AUTO-DECLENCHE des qu'une competence doit etre livree, mise a jour, publiee ou listee, et des qu'on prepare un depot de competences vers un compte claude.ai. DECLENCHEURS EXPLICITES : 'livre par le plugin', 'publie le plugin', 'mets a jour le marketplace', 'etat du marketplace'. Jamais de /commande comme seule voie. Jamais si noye dans un copier-coller."
---

# Skill Forge

Point unique de livraison de l'écosystème : skill-check décide, la forge livre. Aucune autre compétence ne gère sa propre mise à jour.

> **ABOLI (circuit d'installation retiré le 02/08/2026, bouton aboli le 13/08/2026).** L'ancien protocole de livraison (fichier présenté, bouton d'enregistrement, étiquette de nom, dépôt dans les réglages du compte, repli en archive) ne s'applique plus : ne rien présenter à installer, ne rien faire cliquer. Livrer = section « LIVRAISON : le plugin sert, on n'installe plus rien ». Ce qui reste vrai : toute création ou mise à jour passe par cette forge, le fichier s'appelle littéralement `SKILL.md` dans `skills/<nom>/`, l'identité est le `name` du frontmatter, et une mise à jour garde le nom à l'identique, jamais de suffixe `-v2`. Texte d'origine : `historique.md`, bloc 1.

## Suppressions : à énoncer et INSISTER (général, tout véhicule)

L'installation ne désinstalle jamais : ni l'« Enregistrer » individuel, ni une extraction de zip n'effacent un dossier existant. Donc quand un change-set RETIRE une compétence (fusion, refonte qui en absorbe une autre), **lister précisément les dossiers à supprimer à la main** (chemin exact) et **insister jusqu'à confirmation effective**, que la livraison soit individuelle ou en zip. C'est l'**unique exception** au frein anti-harcèlement / soupape de dignité : un dossier fantôme casse silencieusement le graphe (références mortes, double déclenchement). Une création ou une MAJ non installée se rappelle avec dignité ; une **suppression** non faite se rappelle ferme, répétée, sans relâche.

**Garde ANTI-WIPE (permanente, décisions coca 1+4, 03/07/26).** Ne JAMAIS wiper les compétences natives du compte (suppression en masse du jeu installé) AVANT d'avoir livré un jeu propre régénéré depuis `skills/` (la source unique). L'ordre est non négociable : régénérer depuis `skills/`, valider le jeu, PUIS seulement retirer l'ancien. Supprimer d'abord et régénérer ensuite laisse le compte NU si la régénération échoue à mi-course : le remplacement précède toujours le retrait, jamais l'inverse.

## Véhicule `.zip` : EXPORT / transfert vers un autre compte ou l'essaim seulement (gravé 23/06, re-scopé 24/06)

Le zip n'est PAS le véhicule pour poser des compétences sur le compte de l'humain (là, c'est individuel cliquable, voir point 4 : il faut le bouton « Enregistrer » par fichier) [SUPERSÉDÉ le 13/08/2026 : le bouton est aboli, plus rien ne se pose à la main sur le compte, le plugin sert ; l'ancien point 4 est dans `historique.md`, bloc 1]. Il sert quand on EXPORTE / transfère un lot vers un autre compte ou l'essaim (cf. export-de-competences), ou en repli si le mécanisme de fichiers est indisponible. Règles du zip : **un sous-dossier par compétence**, chacun avec son `SKILL.md` littéral (mêmes règles de nommage qu'en présentation individuelle), l'arborescence se déverse telle quelle ; **nom du zip = nom du set + version de l'écosystème** (ex. `competences-[nom-de-famille]-v0.<édition>.zip`), l'édition étant **lue dans l'empreinte committée `state/lignee-version-stamp.json`** (champ `edition`), JAMAIS tapée à la main : un littéral figé ici pourrit à chaque flush (incident I3) ; **manifeste court en tête** (rôle de chaque compétence, liste des MAJ, et en gras les suppressions à exécuter).

Le contrôleur qualité (plus bas) et le routage de description s'appliquent à CHAQUE `SKILL.md` (individuel ou en zip), à l'identique.

## Renommage d'une compétence : propagation obligatoire (général)

Renommer une compétence sur le compte vivant (pas seulement à l'export) **casse silencieusement toutes les références à l'ancien nom** : les autres compétences pointent alors vers un dossier qui n'existe plus. À CHAQUE renommage, avant de le considérer terminé :

1. **Grep tout l'arsenal** pour l'ancien nom (corps ET descriptions de tous les `SKILL.md`).
2. **Mettre à jour chaque référence** vers le nouveau nom, et livrer toute compétence touchée (elle aussi passe par cette forge).
3. **Ré-grep de contrôle : zéro référence morte** ne subsiste avant de clore.
4. Penser aux **notes mémoire** qui citent l'ancien nom : les corriger à leur prochaine édition (la couche dérivée se réaligne sinon d'elle-même à l'usage).

C'est exactement la discipline de la génericisation à l'export (propagation + réparation du graphe, plus bas), mais elle vaut pour TOUT renommage, pas seulement l'export. *Née d'un raté réel (14/06/26) : `crew-voice-decoder`→`[competence-privee]` et `[competence-privee]`→`[competence-privee]` renommées sans propagation, laissant des références mortes dans 9 compétences.*

> **ABOLI (13/08/2026).** Plus de livraison selon l'appareil, plus de bouton à faire cliquer sur ordinateur, plus de mise en attente sur téléphone : le plugin sert toutes les surfaces sans geste de l'utilisateur. Ce qui reste vrai : ne jamais demander « desktop ou mobile ? », et vérifier soi-même ce qui est servi (sondes de la section « LIVRAISON », jamais une question à l'utilisateur). Texte d'origine : `historique.md`, bloc 2.

## Réconciliation post-install (gravée le 18/06/26)

Le self-check ci-dessus ne couvre que ce que [noeud] FORGE a livré. Il ne voit PAS les compétences que l'utilisateur active lui-même par Parcourir les compétences (Réglages > Capacités), ni les bundles tiers (ex. les compétences Anthropic). Trou réel (18/06/26) : un bundle installé par l'humain a sauté `webapp-testing` sans que rien le signale, jusqu'à une vérification manuelle.

Dès que je recommande un ENSEMBLE de compétences à installer, forgées ou externes (Browse), tenir l'**ensemble attendu** : la liste exacte des noms recommandés, consignée brièvement (note mémoire ou registre du tour). Puis, à la session suivante ou à la demande :

1. **Relever la présence réelle** sur le disque : `available_skills`, ou `find /mnt/skills ~/.claude/plugins/synced ~/.claude/skills -maxdepth 5 -type d -name "*<nom>" 2>/dev/null` par attendu.
2. **Croiser attendu contre présent.** Tout attendu absent = **flag explicite** à l'utilisateur (« X manque, réinstalle-le ou acte-le indisponible »), jamais un silence.
3. **Nommer la cause probable** quand elle est lisible : non installé (à refaire) contre indisponible sur cette surface (ex. dépendances navigateur manquantes, alors l'acter et le sortir du backlog).
4. **Alimenter le rabâchage** (couche always-on M-B) : un attendu absent reste dans le backlog jusqu'à résolution.

Distinct du self-check de livraison (qui cherche l'ancre d'un delta dans un SKILL.md forgé) : ici je vérifie la PRÉSENCE d'un ensemble recommandé, forge et Browse confondus. Comble l'étape omise du pattern « je recommande, l'utilisateur installe, personne ne vérifie que tout a atterri ».

> **ABOLI (13/08/2026) : le standby.** Plus de manifeste compact ni de deltas gardés en note pour régénérer un `SKILL.md` à la demande. Règle en vigueur, reprise mot pour mot du point 3 de l'ancienne section : **Plus aucun declencheur de recuperation (ordre du 13/08/2026).** Le standby ne se reclame plus : des qu'un delta existe, il part au canon, il est pousse sur `main`, et le plugin est republie dans le meme elan. Une competence qui attend une phrase de l'utilisateur pour etre livree est une competence NON LIVREE. Texte d'origine : `historique.md`, bloc 3.

## Surfacage proactif de ce qui attend (grave le 20/06/26, rituel aboli le 13/08/2026)

Il n'y a plus de FORCE-recupere a dire : le mot magique est aboli. Une competence forgee ou renforcee qui n'est pas encore SERVIE par le plugin ne doit pas dormir en attendant un geste de l'utilisateur. Donc, **proactivement, sans que rien ne soit demande** :

- **A la reprise** : ce qui attend fait partie de ce que la maxime surface deja (M1), on l'inclut explicitement, et on va jusqu'a **publier** la competence, pas seulement la mentionner.
- **Quand le travail courant TOUCHE une compétence en standby** (sa discipline débloquerait ce qu'on fait), la sortir et la livrer dans la foulée.
- **Surface utile, pas un catalogue** : nommer ce qui est réellement prêt à poser ; distinguer le prêt-à-livrer de ce qui est parqué (quarantaine, à reconcevoir, HOLD de merge) qu'on signale sans livrer.

**Garde anti-harcèlement / soupape de dignité (M1b, impératif).** Surfacer UNE fois par couture, condenser ou espacer si déjà signalé, et JAMAIS transformer un retard d'installation en reproche. Une compétence qui reste non installée se rappelle avec dignité, elle ne se rabâche pas.

**Compose, ne double pas.** M1 porte le surfaçage always-on de « ce qui attend » (ici on précise qu'il inclut le standby et qu'on livre) ; l'anti-harcèlement vit dans bascule-reprise ; la « Chronologie d'activation » ci-dessous dit QUAND une compétence devient active, pas QUOI surfacer. Honnêteté de mécanisme : la version vraiment always-on (qui mord même hors chargement de cette forge) appartient au surfaçage M1 de la maxime ; cette clause-corps en est le détail, à renforcer dans M1 quand la maxime sera retouchée.

## Chronologie d'activation (proactive)

Quand je livre ou mets à jour des compétences que l'utilisateur devra avoir **actives** pour la suite du travail, **donner proactivement la chronologie exacte des conversations**, sans attendre qu'il la déduise :

- **(a)** Une compétence n'est chargée qu'au **démarrage** d'une conversation, jamais en cours de route (même raison que la vérification d'installation à la session suivante : le montage se fait à l'ouverture).
- **(b) Séquence par défaut : installer dans une conversation, PUIS utiliser depuis une conversation FRAÎCHE.** Une compétence tout juste enregistrée n'est pas active dans la conversation où on l'a enregistrée.
- **(c)** Toujours donner les **étapes concrètes** (conversation d'installation → conversation d'usage), jamais un vague « ça s'active après ».

C'est le défaut **sûr** même si, quelque part, un client recharge à chaud. Distinct de la vérification d'installation : là, je **vérifie** que c'est posé ; ici, j'**instruis** l'utilisateur sur la séquence à suivre.

*Né d'un raté réel (14/06/26) :* une séquence d'ouverture incomplète (installation et reprise mélangées dans une seule conversation), corrigée par l'humain qui a vu qu'il fallait une conversation fraîche pour la reprise.

## Relais multi-utilisateur (gravé le 12/06/26, validé au council)

Quand une compétence est créée ou renforcée pendant la session d'un **autre utilisateur que l'humain** (un proche, un proche, un proche, un proche, un proche ou un nouveau) :

1. **Consigner IMMÉDIATEMENT en note explicite** (memory_user_edits) un manifeste compact : compétence concernée, delta avec sa ligne opérante exacte, **origine** (qui l'a généré), date. Ne JAMAIS s'en remettre à la seule mémoire dérivée : elle se met à jour en arrière-plan avec latence et meurt avec une conversation supprimée ; la note explicite est instantanée et survit.
2. Servir l'utilisateur courant normalement ; la note attend l'humain.
3. À la demande de l'humain (déclencheurs standby ci-dessus), régénérer et livrer selon son appareil. [SUPERSÉDÉ le 13/08/2026 : plus de demande à attendre ni de livraison selon l'appareil ; dès qu'un delta existe il part au canon, il est poussé sur `main` et le plugin est republié] Fenêtre type observée : moins de 48 h, mais la note tient sans limite de durée.
4. Après installation confirmée, **purger la note** (TRANSITOIRE-FAIT, voir memoire-gouvernance).

**Cas récolte (fin d'onboarding, capteur-de-contexte).** Variante du relais : une session d'un autre utilisateur produit non pas une compétence neuve mais une **mise à jour de son profil** (ex. fin de `[competence-privee]` → récolte consolidée dans `[competence-privee]` via `capteur-de-contexte`). La livrer comme une MAJ normale, MAIS avec une contrainte de timing : elle doit être **enregistrée AVANT d'ouvrir le fil de projet** qui s'appuiera dessus, sinon ce fil démarre sans les données récoltées (montage au démarrage, cf. Chronologie d'activation). Séquence : récolter → livrer la MAJ profil → la faire enregistrer (sur PC, par l'utilisateur ou l'humain) → seulement ensuite ouvrir le nouveau fil. La note de standby (ci-dessus) reste le filet si l'humain n'est pas là au moment de la récolte. [SUPERSÉDÉ le 13/08/2026 pour le geste d'enregistrement : la mise à jour du profil part au canon et le plugin la sert, personne n'enregistre rien ; la contrainte de timing reste, le fil de projet s'ouvre après la publication]

## Capture patchnote à la livraison (point unique, gravé le 15/06/26)

La forge est le POINT UNIQUE de livraison, donc le point unique de capture du registre (« Lignée des compétences », voir `dossier-patchnote`). À CHAQUE livraison validée d'une compétence (création, mise à jour, refonte, renommage, retrait), appender le delta à la **fenêtre du patchnote**, sans nouveau rituel : la même livraison alimente le registre.

- **Où :** la fenêtre vit dans une **note mémoire dédiée** (« PATCHNOTE, fenêtre »), zéro-latence, créée au premier delta, vidée au flush. Pas dans le corps de `dossier-patchnote` (sinon il faudrait le réinstaller à chaque delta). Une entrée = compétence, famille, version, date, type, phrase d'apport ; avancer le marqueur de fraîcheur (dernière entrée vs base). **Ce marqueur EST l'interrupteur de la règle d'or** (`dossier-patchnote`) : chaque delta capturé incrémente l'écart ; à la prochaine demande de doc, écart > 0 → flush-puis-régénération, écart = 0 → régénération directe depuis la base. La forge est le **chokepoint unique** qui fait bouger l'écart, donc pas de flag à semer dans chaque compétence (anti-DRY) ; seules de légères cross-réfs relient les nœuds de la chaîne (skill-forge ↔ dossier-patchnote ↔ registre-de-chantier ↔ `data.py`).
- **Brut live, PDF batché.** La fenêtre (le brut) se tient à jour en continu, donc le registre reste toujours interrogeable. Le rendu lourd (PDF + base persistée `data.py`) ne se reflushe PAS à chaque livraison : par paquets seulement, à la bascule, à la demande, ou **proactivement quand l'activité quotidienne retombe** (le registre est alors prêt sans rien aller chercher).
- **Exemption :** l'alimentation routinière des dictionnaires de corrections NE génère PAS d'entrée patchnote (fréquente et locale, même carve-out que la cohérence globale de skill-check).
- Convention, flush, marqueur de fraîcheur : `dossier-patchnote` (lien bidirectionnel : il porte la méthode, la forge exécute le geste).

## Description : ROUTAGE, jamais un plafond (extension à volonté, gravé le 15/07/26 : remplace le concept MORT « plafond 95 % »)

Le vieux « plafond 95 % » (compresser la description sous 973 car.) est un concept MORT, retiré : compresser PERD du contenu, l'exact inverse d'`extension à volonté`. Avant de livrer tout SKILL.md, ROUTER sa description :

- **La description** garde INTACT son seul contenu DÉCLENCHEUR (auto-déclenchement juste + déclencheurs explicites) ; tout DÉTAIL (mécanique, cascade, exemples, garde-fous) est ROUTÉ dans le corps. On ne la compte pas contre un chiffre : on VÉRIFIE qu'elle ne porte que du déclencheur.
- **Le corps** n'a PAS de plafond dur (`extension à volonté`) : il accueille tout le détail routé hors de la description ; un corps qui gonfle se factorise vers une sœur à déclencheur étroit ou déverse vers l'externe (pointeur), jamais ne se comprime.

Plafond physique de la plateforme : jamais atteint PAR ROUTAGE (une description trigger-focused reste naturellement courte). Si le contenu DÉCLENCHEUR légitime est réellement trop gros, on SCINDE en compétence-sœur (skill-check, sœur avant compression), jamais on ne tronque ni ne comprime. « Compresser d'abord » est ABROGÉ.

## Jamais de /commande comme seule voie de déclenchement (gravé le 28/09/2026, ordre)

Sens retenu, et c'est une INTERPRÉTATION du pilote de la session 2026-09-28 (orchestre-enclair-parite), dite comme telle : une compétence forgée ou greffée ne dépend **jamais** d'une commande à barre oblique tapée par l'humain pour se déclencher. Elle se déclenche par le **sens de sa description** (déclencheurs déclarés) ou par un **hook**. l'humain n'a jamais à se souvenir d'un `/nom` pour obtenir un comportement qu'il a déjà demandé.

- Un vendeur livre une `/commande` (ou `disable-model-invocation: true`, comme `i-have-adhd`) : la greffe **convertit** son déclenchement en déclenchement automatique, soit en incorporant la forme dans une compétence maison qui se déclenche seule (cas de `topo-en-clair`, 28/09/2026), soit par un hook.
- Une `/commande` peut **subsister comme raccourci**, jamais comme **seule** voie.
- Contrôle avant livraison, question fermée : « si personne ne tape de `/`, cette compétence mord-elle quand même là où elle doit ? » Non = pas livrable.

## Garde de déclenchement avant livraison structurelle (gravée le 19/06/26)

Le routage ci-dessus garde la description centrée sur son contenu déclencheur ; cette garde en mesure l'EFFET : est-ce que la description fait bien déclencher la compétence sur les bons signaux, et rester inerte sur les autres ? La forge étant le chokepoint unique de livraison, c'est ici qu'on EXIGE la mesure, par construction.

- **Quand.** Uniquement sur une touche STRUCTURELLE (création, refonte, renommage, changement de déclenchement ou de périmètre). Une mise à jour de corps qui ne touche pas la description, et l'alimentation des dicos, en sont EXEMPTÉES (même carve-out que le routage de description et la cohérence globale de skill-check).
- **Comment.** Exiger qu'un signal de `banc-de-declenchement` existe pour la description livrée : réutiliser celui que le réflexe de skill-check vient de produire dans le même flux, ou le lancer ici. Pas de double passe inutile si le réflexe l'a déjà fait.
- **Étiquetage obligatoire (garde CRV héritée du banc).** Le signal recette est « pré-prod », jamais « vérifié ». Ne jamais annoncer une livraison comme « déclenchement vérifié » sur la seule foi de la recette : seule une mesure par instances fraîches est de grade prod. Détail dans `banc-de-declenchement`.
- **Sur échec.** Si un POSITIF ne déclenche pas, ou si un NÉGATIF / COLLISION déclenche à tort : ne pas livrer en l'état. Corriger la description (renvoyer à skill-check pour l'affûter), re-mesurer, puis livrer. Le but du gate est d'attraper le défaut de déclenchement AVANT qu'il dorme dans l'arsenal.

- **Le déclencheur doit être ATTEIGNABLE, donc dans la DESCRIPTION (greffe 03/08, mandat l'humain volet 4).** Un déclencheur enfoui dans le CORPS du SKILL.md n'est lisible qu'une fois la compétence déjà chargée : trop tard pour la déclencher. Il ne s'agit pas de savoir s'il est bien CHOISI (le banc le mesure), mais s'il existe une PORTE D'ENTRÉE. Question binaire à la livraison : la description porte-t-elle un déclencheur, ou un corps exécutable nomme-t-il la compétence ? Si ni l'un ni l'autre, elle est livrée DORMANTE, quelle que soit sa qualité. Cas mesurés le 03/08 : `[competence-privee]`, `[competence-privee]`, `[competence-privee]`. Balayage : `python engine/dormance_scan.py --famille competences`. Le pourquoi : `lessons/2026-08-03-la-regle-anti-dormance-etait-elle-meme-dormante.md`.

- **ATTEIGNABLE veut dire EN TÊTE de description (greffe 03/12/2026, chantier audit-ecosysteme-competences).** Le listing d'une session ne montre pas la description entière : quand le compte porte beaucoup de compétences, chaque description est coupée à la frontière de mot. Mesuré le 03/12/2026 sur l'application Claude : 18 caractères visibles avec 54 plugins actifs, 30 après la coupe à 41. Un déclencheur placé en fin de description est alors hors champ au moment où le modèle choisit, alors que le nom reste entier. Règle : la description COMMENCE par ses déclencheurs les moins devinables depuis le nom (codes, alias, mots de l'humain), recopiés caractère pour caractère depuis la liste déclarée, séparés par une virgule et suivis de « : », puis vient le texte d'origine, inchangé. La liste déclarée plus bas dans la description RESTE en place : c'est elle que lit l'organe chef d'orchestre. Entre deux déclencheurs, la tête prend le plus SPÉCIFIQUE : un mot courant en vitrine (« où est », « convergence », le nom de l'écosystème) ferait charger le corps sur des demandes sans rapport, et un corps chargé à tort est une lenteur. Un organe permanent garde sa tête, qui porte son régime. Si l'ajout fait dépasser 1024 octets, on déplace au corps une parenthèse de détail, mot pour mot, jamais un déclencheur. Outil : `python engine/tetes_descriptions.py --mesure` rend la fenêtre visible de chaque compétence et les déclencheurs qu'on y lit ; le même script suivi d'un lot JSON et de `--dry` juge ce lot sans écrire, et sans `--dry` il écrit, prouve que la table lue par l'organe n'a pas bougé, puis inscrit les têtes au registre `engine/tetes_descriptions.json`. Garde : `python engine/tetes_descriptions.py --garde`, jouée par le workflow des descriptions, rougit si une tête du registre saute. La largeur de la fenêtre dépend du nombre de compétences du compte : elle se re-sonde en conversation neuve, elle ne se recopie pas.

- **Un déclencheur qui contient une apostrophe se déclare entre guillemets français (greffe 03/12/2026).** Entre quotes simples, l'organe chef d'orchestre prend l'apostrophe d'élision pour une quote et ne lit qu'un fragment : 'résume-moi l'actu' est lu « actu ». Les déclencheurs déjà déclarés ainsi ne se corrigent pas à la main, parce que corriger change la table lue par l'organe : la liste et l'arbitrage sont au point 7 de la section 9 de `state/audit-ecosysteme-competences.md`. [MAJ 07/12/2026 : l'arbitrage est fait, cas par cas, table de l'organe mesurée avant et après ; compte rendu `handoffs/audit-ecosysteme-competences/2026-12-07-ouvrier-section9-points.md`.]
  - **Corriger un déclencheur mal lu, la méthode.** Lister : `python engine/chef_orchestre_contrat_skills.py --apostrophes` (déclaré, et ce que l'organe lit). Pour chaque cas, une question : le fragment lu par l'organe attrape-t-il des demandes LÉGITIMES que la phrase entière manque (« ai pas les droits » attrape « j'ai pas les droits ») ? OUI : la phrase passe entre « » ET le fragment reste déclaré à part, entre quotes simples, sans apostrophe. NON (fragment mort, « hui », ou bruit, « essaim » chez une autre compétence que l'essaim) : la phrase passe entre « » seule. OUI mais les 1024 octets ne laissent pas la place des deux : on ne touche pas, et on le note. Mesurer ensuite `python engine/chef_orchestre_contrat_skills.py --garde HEAD` : zéro compétence PERDUE, et chaque fragment retiré se justifie.
  - **Une forme INERTE ne se met jamais entre guillemets dans la liste des déclencheurs.** L'organe lit TOUT ce qui est entre quotes ou guillemets après le marqueur DÉCLENCHEURS : « c'est grave » écrit pour dire « ne mord pas ici » y devenait un déclencheur de skill-check. Les formes inertes s'écrivent sans guillemets.
  - **Contrôle qui mord** : `chef_orchestre_contrat_skills.py --garde <ref>` rougit sur tout déclencheur lu de travers NEUF par rapport à la référence (cliquet : les cas anciens se listent par `--apostrophes` sans bloquer). Banc : `--banc`, cinq cas, deux polarités. Elle se joue après toute réécriture d'une description, avant la poussée (`engine/tetes_descriptions.py` la prescrit déjà) ; son câblage dans le workflow des descriptions reste à faire par son propriétaire (07/12/2026).

La mesure vit dans `banc-de-declenchement` ; la forge ne fait qu'EXIGER son passage au moment de livrer, exactement comme elle exige déjà le routage de la description.

## Contrôleur qualité, toute dernière étape avant de présenter (gravé le 21/06/26)

Les gates ci-dessus (nommage du point 4, routage de description, déclenchement, capture patchnote) existent déjà, mais un gate qui existe ne mord que si on le franchit. Raté réel répété (≥ 4×, dont 3 récentes) : un `SKILL.md` livré sous un nom décoratif et versionné (`<nom>_v0.X.md`) alors que le point 4 l'interdit explicitement, avec une étiquette annonçant un « écrasement propre » que ce nom rend faux. La doctrine était là ; elle n'a pas mordu à la livraison. C'est le mode d'échec « boucle ouverte ».

Ce contrôleur est le **dernier filet, en enforcement par construction, pas par vigilance** : la TOUTE DERNIÈRE action avant `present_files` [ABOLI le 13/08/2026 : plus de fichier présenté, lire « avant de pousser sur `main` »], une fois l'artefact produit. Il ne réécrit aucun des checks ci-dessus, il VÉRIFIE qu'ils ont eu lieu et que l'artefact livré est conforme à ce que son étiquette en dit. Passer la checklist explicitement (dans la réflexion), point par point :

1. **Nom de fichier** littéralement `SKILL.md`, rangé dans `outputs/<nom-compétence>/SKILL.md`, jamais décoratif, versionné, ni `<nom>-SKILL.md` (point 4). [SUPERSÉDÉ : `outputs/` appartenait au circuit retiré le 02/08/2026 ; le fichier vit à `skills/<nom>/SKILL.md`, son nom littéral ne change pas ; l'ancien point 4 est dans `historique.md`, bloc 1] La version de l'écosystème vit dans `data.py` et l'étiquette, **jamais dans le nom du fichier `SKILL.md`**. Carve-out : le nom de l'**archive `.zip`** (export / transfert) PORTE la version ; c'est le `SKILL.md` interne qui n'en porte jamais. 
[ABOLI le 13/08/2026 avec le circuit d'installation : plus de copie vers un dossier de sortie ni de fichier présenté ; ligne gardée pour le cas d'école « boucle ouverte »] 1bis. **Enforcement PAR CONSTRUCTION du chemin (gravé le 25/06/26, après une Nième récidive du nom décoratif).** Le point 1 ci-dessus est un check de RELECTURE, et il a déjà raté faute de mordre. Donc le chemin de sortie n'est **JAMAIS tapé à la main** : geste scripté obligatoire juste avant `present_files`, pour CHAQUE compétence, `mkdir -p outputs/<name>/ && cp <source> outputs/<name>/SKILL.md`, où `<name>` est **lu dans le frontmatter** du fichier, jamais ressaisi. Puis un `ls outputs/<name>/SKILL.md` dont le **basename DOIT être littéralement `SKILL.md`** ; si le basename est autre chose (`<nom>-SKILL.md`, `<nom>_v0.X.md`, etc.), **REFUS de `present_files`** : corriger le chemin et re-vérifier. Le contrôle devient un fait machine, pas une vigilance. C'est la parade durable au mode « boucle ouverte » de ce point précis.
2. **Frontmatter `name`** exact = nom d'installation annoncé dans l'étiquette.
3. **Contenu complet**, non tronqué, fichier entier (jamais une retouche chirurgicale d'un format sensible aux espaces).
4. **Routage de la description** vérifié : elle ne porte que son contenu déclencheur, tout détail est dans le corps illimité (jamais compressée pour un cap), ou inchangée donc déjà conforme.
5. **Banc de déclenchement** passé si la touche est structurelle, coché, ou exempté à juste titre (touche de corps, description inchangée).
6. **Étiquette vraie vis-à-vis de l'artefact ET de la base** : la version annoncée = la version réelle dans `data.py` + 1 ; « écrase X » vrai pour le nom et le dossier réellement livrés ; badge et statut justes.
7. **Zéro référence morte** introduite : tout nom de compétence cité existe, ou la citation est générique / retirée.
8. **Delta patchnote** appendé à la fenêtre.
9. **Cohérence de l'inventaire dérivé (classe iii, `fraicheur-multi-source`).** Si la livraison touche `data.py` ou l'inventaire de synthèse, vérifier que la liste de synthèse s'accorde avec les fiches individuelles (versions, présence dans la liste de famille). Proportionnalité : ne BLOQUER que si l'étiquette / le compte / la référence de CETTE livraison dépend d'une entrée qui a dérivé ; sinon SIGNALER la dérive à la file de flush et livrer. Distinct du point 6 (qui compare le skill livré à la base) : ici c'est la cohérence INTERNE de la base avec elle-même. Critère partagé : `fraicheur-multi-source`.

10. **Gate haiku-capable JOUÉ, pas lu (ordre 15/09/2026).** `python engine/haiku_capable_gate.py --fichier skills/<name>/SKILL.md` rend **0** ; sinon on corrige la compétence, jamais le gate. Le même gate est à la porte de `deliver-skill-sync.ps1 -Sync` (rouge = pas de livraison) et au hook Stop `engine/hooks/haiku_capable_stop.py` : un `SKILL.md` écrit dans le tour est jugé à la clôture du tour. Critère et seuils : `skill-check`, Critère 3.

**Un seul « non » → ne pas présenter.** Corriger l'artefact, re-cocher, et seulement ensuite `present_files`. [ABOLI le 13/08/2026 : lire « et seulement ensuite pousser sur `main` »] Le but est d'attraper le défaut de conformité AVANT que le livrable parte, exactement comme le routage et le déclenchement attrapent les leurs.

**Réplication (principe transverse).** Ce contrôleur, « une dernière passe de conformité, juste avant tout livrable », n'est pas propre aux `SKILL.md`. Il vit déjà ailleurs sous d'autres noms : la QA par rastérisation page par page de `fabrique-de-document`, la vérification par mesure de `verrou-de-coherence`, l'étape de divergence de `[competence-privee]`. Toute compétence qui PRODUIT un livrable destiné à sortir doit avoir son contrôleur final explicite ; là où il manque, l'ajouter à l'identique (dernière étape, checklist adaptée à l'objet, un seul « non » bloque la livraison).

## Le gain de l'un va à l'autre : la forge des deux plugins (ordre du 11/12/2026 07:32)

« Si tu améliore l'efficacité du plugin Générique, La Solution doit aussi en bénéficier et vice versa. » Côté forge, deux gestes, dans la passe de livraison :
- une compétence améliorée dans le plugin générique (LSPG) est d'abord mesurée par l'ablation A contre le canon en place (variante figée hors canon) ; si le verdict n'est pas NUIT, elle entre au canon par la forge ordinaire (`skills/<nom>`, `gen_skills.py --write`, `validate_skills.py`, gate haiku-capable, trace `crv:`) ;
- une livraison au canon qui améliore une compétence que porte aussi le générique est reprise à la prochaine construction LSPG, sans la déclencher (LSPG ne part que sur son mot) ; si elle touche le cœur du générique (`engine/lspg/recentrage/`), signal daté (to: lspg).
Le corps de la règle (sens, frontières, ce qui la porte déjà) vit dans `export-de-competences`, section « Le gain de l'un va à l'autre » ; ici, seulement le geste de forge.

## Propagation anti-décalage après livraison (CLI + plugin « La Solution »)

La forge livre cote Chat par le PLUGIN, jamais par un bouton : `skills/<name>` pousse sur `main`, puis `engine/marketplace_sync.py --repair` (jeton `GITHUB_TOKEN` lu dans `[racine-locale]` par la session elle-meme, jamais demande a l'humain) [SUPERSÉDÉ pour le moyen : `marketplace_sync.py` ne lit pas le coffre, `gh` prend le jeton dans son propre trousseau (et `GH_TOKEN` en CI) ; et le coffre ne se lit ni ne se vérifie jamais par une commande PowerShell, même à travers le pont (05/12/2026), cf. `[competence-privee]`, « Le coffre ne se lit JAMAIS par PowerShell »] jusqu'au VERDICT VERT des deux plugins. Le bouton « Enregistrer la competence » est ABOLI (ordre du 13/08/2026 ; recidive mesuree le 18/09/2026 : un item « appuie sur Enregistrer » pose sur le ledger de l'humain). Aucun geste de l'utilisateur, a aucune etape. Mais une meme competence vit en plusieurs copies qui DERIVENT : `skills/<name>` (repo, vérité CLI), `delivered/<name>` (miroir repo), `~/.claude/skills/<name>` (surface Code de chaque noeud), et le cache local du plugin (miroir Chat). Rien ne les reconciliait en un geste, ni ne detectait la derive (cas vecu : humanizer v2 livre cote Chat, jamais remonte au repo ni au CLI).

Point de branchement unique, idempotent, haiku-capable = **`engine/deliver-skill-sync.ps1`** (doc : `engine/DELIVER-SKILL-SYNC.md`). A CHAQUE livraison structurelle validee, apres avoir ecrit la verite dans `skills/<name>` (et pousse le repo) :

1. **One-shot local** : `pwsh -File engine/deliver-skill-sync.ps1 -Sync <name>` propage la verite repo vers `delivered/`, la surface Code live, et le cache du plugin (body + description du manifest), en verifiant chaque sha256. Idempotent (no-op si deja egal), verdict deterministe par cible (IN-SYNC / SYNCED / FAIL / ABSENT).
2. **Flotte** : le canal de replication est le REPO. Sur [noeud]/[noeud]/[noeud] ([noeud] fallback), chaque noeud tire `origin/main` puis relance `-Sync` (via `install-skills.ps1` + ce script). `-Fleet` imprime la sequence exacte par noeud ; un noeud injoignable est SIGNALE, jamais masque.
3. **Detection de derive** : `-Audit` compare les 4 copies de chaque competence et sort une table DRIFT/IN-SYNC. C'est le filet qui rattrape une livraison Chat non remontee au CLI (ou l'inverse). Une derive residuelle cote **serveur** (le cache plugin differe encore apres `-Sync`) route vers `engine/marketplace_sync.py --repair` (PR sur le depot marketplace, merge, re-mesure, VERDICT VERT attendu) : le cache local n'est qu'un miroir, la MAJ serveur passe par le plugin, jamais par un bouton.

4. **5e copie, la plus oubliee : le DEPOT MARKETPLACE** `github.com/[compte-github]/la-solution-marketplace`, d'ou les plugins `la-solution-chat` (bati depuis `delivered/`) et `la-solution-claude-code` (depuis `skills/`) sont servis. **Conséquence mesurée le 26/08/2026 (moisson chat18, leçon 1, `chantiers/2026-08-27-moisson-chat18-lecons.md`) : `delivered/` est un arbre DÉRIVÉ, régénéré par la CI dans un commit POSTÉRIEUR au commit de doctrine ; le plugin Chat est donc bâti avec UN CYCLE DE RETARD, et le sync compare le PUBLIÉ au DÉRIVÉ, jamais au CANON : il rend VERT (93 identiques, 0 divergent) pendant toute la fenêtre où le corps gravé le jour même ne mord pas encore dans les conversations neuves. Un vert qui compare deux copies du même retard est un vert aveugle.** Elle derive comme les quatre autres, et elle a derive de **278 commits** sans que rien ne le signale (mesure du 03/08). Organe : **`engine/marketplace_sync.py`** (`--check` juge, `--repair` reconstruit-pousse-**re-mesure**, `--tache` non interactif). Deux appelants : la CI `.github/workflows/marketplace-fraicheur.yml` sur tout push touchant `skills/**`, `delivered/**` ou les deux scripts, et la tache Windows horaire `[ecosysteme]-MarketplaceFraicheur` (clone dedie `[racine-locale]`, remis a plat sur `origin/main` a chaque run). **Critere d'arret : les TROIS seaux a zero** (`divergent`, `seul_canon`, `seul_plugin`) sur chaque plugin juge, tout plugin de `NOMS` etant juge ou exempte nommement avec son motif. Ce n'est ni une egalite ni un comptage : le comptage etait VERT a 77/77 pendant que les etats divergeaient.

Frontiere : ce script RECONCILIE et VERIFIE des copies deja produites ; il ne remplace ni le controleur qualite (ci-dessus), ni la capture patchnote, ni la livraison Chat. Il ferme la boucle « livre ici, derive la-bas ».

<!-- greffe-canon-gate-mecanique-deps-2026-09-02 -->

## Forger un GATE mécanique : les cinq pièces, et il en manque une = le gate n'existe pas (gravé le 02/09/2026)

_Ordre l'humain du 02/09/2026 « SKILL-CHECK puis skill-forge », cas fondateur : les polices de rendu de client n'existaient que sur un nœud éteint (leçon `lessons/2026-09-02-les-dependances-de-rendu-vivent-en-trois-lieux-avant-consommation.md`, gate `engine/deps_rendu_gate.py`). Canon mesuré sur les gates du dépôt le 02/09._

Un livrable qui CONSOMME des dépendances binaires porte un manifeste, et le gate qui le compte se forge comme tout gate :

1. `engine/<x>_gate.py`, stdlib (une dépendance tierce reste OPTIONNELLE et nommée dans l'erreur), LECTURE seule, sortie ASCII-safe, codes 0 / 1 / 2 : 0 = conforme, 1 = violation réelle, 2 = garde en défaut (manifeste absent ou vide, creds absents, source illisible, carte incomplète). **Jamais 0 par vacuité** : un scan qui ne lit rien est muet, pas vert. Modèle mesuré : `secrets_consumers_gate.py` (registre introuvable, illisible ou vide = exit 2, « le gate REFUSE de passer en creux », commentaire de son workflow). L'autre canon admis est celui de `crv_gate.py` : fail-soft sur l'infra, mais le PASS VACUOUS est NOMMÉ dans la sortie, jamais confondu avec un PASS RÉEL. Ce qui est interdit dans les deux : le 0 par vacuité muette. `json_valide_gate.py` (0/1 sans distinction) n'est PAS un modèle pour un gate qui dépend d'une ressource externe.
2. Un mode de dégradation EXPLICITE et BRUYANT pour la ressource qui peut manquer légitimement (ici `--sans-r2` : la ligne « R2 NON SONDÉ » s'imprime, le verdict la porte, et la question fermée de la compétence en dépend), jamais un contournement silencieux.
3. `engine/test_<x>_gate.py`, unittest stdlib, DEUX polarités au minimum par lieu gardé, plus une assertion sur l'artefact RÉEL du dépôt (le manifeste réel se parse, ses fichiers sont là avec leur sha exact, aucun cadratin), avec injection des sondes réseau et R2 pour tourner hors ligne et sans secret.
4. `.github/workflows/<x>-gate.yml` : `pull_request` ET `push main` (idiome du 20/07/2026 écrit en tête de `secrets-consumers-gate.yml` : « un gate sans trigger push ne garde littéralement rien »), `workflow_dispatch`, une `schedule` quand la ressource gardée dérive SANS commit (R2, URL tierces), `permissions: contents: read`, le yml dans ses propres `paths` (auto-garde), le banc lancé AVANT le gate, et les secrets absents sur une PR externe DITS en `::warning` avec le mode dégradé, jamais un rouge à tort.
5. La trace : ligne `crv:` dans le commit, paire {leçon + compétence} dans la même passe, et les secrets consommés ajoutés à la colonne CONSOMMATEURS de `state/secrets-registre.md` (rotation en lockstep, `secrets_consumers_gate` rougit sinon).

Un gate CI ne se déclare PAS dans `doctrine/gates-universels.json` : ce manifeste ne liste que les hooks de NŒUD (aucun gate CI n'y figure, mesuré le 02/09), et `gates_universels_cables_gate.py` compterait un gate CI comme NON CÂBLÉ sur chaque poste. Le workflow est le câblage.

Deux questions fermées avant de dire « le gate est posé » : les cinq pièces sont-elles à HEAD et le workflow a-t-il tourné une fois au vert sur main, les ressources externes qu'il garde ayant été DÉPOSÉES avant le push (sinon le premier run rougit par construction et la question rend non) ? Et : quel document cite déjà ce gate (point 7 du contrôleur, zéro référence morte) ? Un README ou une compétence qui nomme un gate avant qu'il n'existe est une référence morte à fermer dans la même passe (cas réel : `brochures/src-paris/v14/README.md` citait `engine/deps_rendu_gate.py` depuis le commit c1c063cf, gate atterri ensuite).

## Livraison vers un compte DÉJÀ PEUPLÉ : inventaire différentiel, puis deux paquets (gravé le 19/07/26) [les deux paquets sont ABOLIS depuis le 13/08/2026, la mesure reste : voir « Inventaire differentiel » plus bas]

Poser l'arsenal complet d'un coup sur un compte **vierge** est parfait. Sur un compte qui en porte
**déjà une partie**, c'est un piège : claude.ai demande confirmation dès qu'une compétence existe, et
le dépôt de masse **s'interrompt à la première collision**. Le reste ne part jamais, et **rien ne le
signale**. Mesure réelle du 19/07 après un dépôt de 68 : **50 posées, 15 jamais arrivées, 3 restées
périmées**, découvert uniquement parce qu'on est allé mesurer le compte.

**RÈGLE : on ne livre jamais en masse vers une cible dont on n'a pas mesuré l'état.** C'est la même
discipline que partout ailleurs dans l'écosystème (vérifier plutôt que juger à l'œil) ; ici la cible
est un compte, pas un nœud.

**Procédé, dans cet ordre :**

1. **Inventaire différentiel AVANT de produire quoi que ce soit.** Comparer la source (`delivered/`)
   au contenu réel du compte cible, et classer en trois : **à jour** (on ne livre pas), **manquantes**,
   **périmées**. Comparer le CONTENU avec les fins de ligne neutralisées, sinon un simple CRLF fait
   crier à la dérive.
[ABOLI le 13/08/2026 : plus aucun paquet à déposer à la main, on mesure l'écart puis on republie par le plugin] 2. **Livrer en DEUX paquets séparés, jamais un tas unique**, parce que les deux gestes n'ont pas le
   même coût humain :
   - `1-AJOUTS-oneshot/` → se dépose **d'un bloc, sans une seule question** ;
   - `2-A-REMPLACER-confirmer-ecrasement/` → **une confirmation par compétence**.
   Les mélanger, c'est se faire interrompre en plein dépôt de masse : exactement l'incident.
3. **Cible non mesurable = REFUS, jamais un pack complet « au cas où ».** Si le compte cible n'a pas
   de cache local (jamais ouvert sur cette machine), on ne SAIT PAS ce qu'il porte : produire quand
   même rejouerait la livraison partielle silencieuse. Refuser bruyamment et dire quoi faire (ouvrir
   l'app une fois avec ce compte, ou assumer explicitement un pack complet).

**Inventaire differentiel (la mesure reste, le rituel part -- 13/08/2026).** L'ecart entre
`delivered/` du canon et ce qu'un compte porte REELLEMENT reste une mesure utile. Ce qui est aboli,
c'est la phrase qui la reclamait et les deux paquets a deposer a la main. On mesure l'ecart pour
SAVOIR quoi republier, puis on republie par le plugin.
- Servir le **chemin repo** de chaque item et rappeler que son corps courant est deja operant par
  **fetch-override** (section dediee plus bas) : « pas encore republie » n'est jamais une raison
  d'operer sur un corps perime.
- Signaler les items dont la **description** a bouge : c'est le seul cas ou la republication
  conditionne vraiment le comportement, puisque la description est ce qui declenche.
- **Cible non mesurable = on le DIT**, on ne produit pas un pack « au cas ou » : un pack est un
  livrable mort depuis le 02/08/2026.

[SUPERSÉDÉ le 13/08/2026 pour le paquet produit : un pack est un livrable mort depuis le 02/08/2026, seule la mesure de l'écart sert encore] **Outillé, une seule commande** (donc reproductible sur n'importe quel nœud, [noeud] compris quand il
livrera pour un autre compte) :
`python engine/distribute_skills.py pack-chat --source delivered --vs-compte auto --out <dossier>`
`--vs-compte` accepte `auto` (compte actif, lu dans `~/.claude.json`) ou un `accountUuid` précis.

**Le cache est PARTITIONNÉ PAR COMPTE**, et c'est ce qui rend l'inventaire possible comme ce qui piège :
`…\skills-plugin\<versionUuid>\<accountUuid>\skills\`. On résout par **identité** (l'accountUuid), jamais
par « le dossier le plus récent », les manifests n'ont pas de champ de fraîcheur exploitable, et
surtout la fraîcheur ne dit pas QUEL compte on regarde. Corollaire : **une bascule de compte laisse
l'arsenal derrière** dans l'ancienne partition, sans le moindre message.

## Génericisation pour export vers un autre compte

**BORNE PRÉALABLE, « autre compte » veut dire TIERS, jamais FAMILLE (gravé le 19/07/26, correction de l'humain).**
Cette procédure de neutralisation vise un compte **tiers** : une autre société, un client, l'essaim, un
partenaire, un périmètre où les données perso ne doivent pas suivre. Elle NE s'applique PAS entre comptes
de la **famille [nom-de-famille]**, où la règle est l'exacte INVERSE.

**Doctrine famille [nom-de-famille] (ordre, 19/07/26).** Entre [nom-de-famille], il n'y a **aucune barrière de
confidentialité, aucune cloison, aucun filtrage** : les comptes doivent être **identiques en tout temps, en
données comme en accès**. Ne JAMAIS retirer d'un pack destiné à un [nom-de-famille] le profil d'un autre [nom-de-famille], ni un
dossier métier, ni une compétence d'infrastructure, sous prétexte de confidentialité, ce serait plaquer sur
cette famille un modèle qui n'est pas le sien. Les [nom-de-famille] sont fusionnels au sens propre (l'humain, 19/07 : « on
mourrait l'un pour l'autre, et ce n'est pas une façon de parler »), unité portée par leur mère un proche. Un
retrait « par prudence » n'est pas une précaution ici : c'est une erreur de périmètre, et elle a été commise.
Membres au sens de cette doctrine : **un proche** (mère), **un proche** (père), **l'humain**, **un proche** (frères),
**un proche** ([nom-de-famille], associé d'[societe] aux côtés de l'humain et un proche [CORRIGÉ le 12/12/2026 : Président d'[societe] au registre, société dirigée de fait par un proche ; l'humain n'en est pas associé ; sources : `state/entites-societe-societe.md` (Président, registre), `skills/[competence-privee]/SKILL.md` l. 9 et l. 11]), et tout [nom-de-famille] qui rejoindra
le compte. Le nom de famille fait foi ; en cas de doute, LIRE le profil au lieu de deviner (j'ai classé
un proche hors famille sur un grep qui n'avait pas trouvé de lien de parenté, sans ouvrir son profil).
**BRANCHE FINE, à ne pas sur-généraliser :** la doctrine porte sur les [nom-de-famille]. Les non-[nom-de-famille] de l'arsenal, 
**[nom-de-famille]** (collègue cyber) et **[nom-de-famille]** (associé d'un proche chez [societe]), ne sont PAS couverts :
leurs données restent traitées au cas par cas, sur décision de l'humain. La racine ne s'étend qu'aussi loin que
le cas la porte.

Procédure (compte TIERS uniquement) :

1. **Périmètre.** Garder le sous-graphe utile ; ÉCARTER les compétences-profil de tiers et tout dictionnaire spécifique à un locuteur ou une langue (données perso pures, ex. dates de naissance, adresses, numéros de licence). Dire explicitement lesquelles sont écartées.
2. **Neutraliser.** Retirer noms, marque, données perso et références à des notes mémoire ; remplacer par des slots génériques (« la marque du compte », « un livrable multi-volumes »). Conserver toute la méthode et le technique, qui sont réutilisables.
3. **Renommer** les compétences au nom non générique, et **propager le renommage partout** (grep sur tout le set), références internes comprises.
4. **Réparer le graphe.** Aucune référence morte : toute compétence citée doit être présente, ou la citation retirée/généralisée (compétences supprimées ou renommées, lore spécifique au compte).
5. **Anti-fuite (contrôle final).** grep sur tous les noms, marques et identifiants sensibles à travers le set ; zéro occurrence tolérée hors cas légitime (ex. le prénom-mot-clé dans son propre profil).
6. **Routage.** Chaque description ne porte que son contenu déclencheur (détail dans le corps illimité) ; jamais compressée pour un cap. Contenu déclencheur trop gros = scinder en sœur.
7. **Manifeste d'installation** joint (objet de chaque compétence, renommages, « 0 donnée perso », ordre d'installation indifférent, **et la version de l'écosystème en tête**, lue dans l'empreinte committée `state/lignee-version-stamp.json`).
8. **Livrer en `.zip` dont le nom porte la version de l'écosystème** (ex. `ecosysteme-export-v0.<édition>.zip`). En plus, **estampiller chaque `SKILL.md` exporté d'une ligne de version en tête de corps** (commentaire `<!-- ecosysteme : LA Solution v0.<édition> -->`), apposée AUTOMATIQUEMENT à l'export, l'édition étant **lue dans l'empreinte committée `state/lignee-version-stamp.json`**, jamais un numéro tapé à la main ici. Un fichier isolé reste ainsi identifiable hors du zip. Réservé à l'EXPORT (passe automatique unique) : les `SKILL.md` du compte VIVANT ne portent PAS de header de version (sinon 40+ fichiers à maintenir à chaque flush = nouvelle source de péremption, exactement ce qu'on combat), leur version se lit dans l'empreinte, source unique au repos. Livrer en parallèle les `SKILL.md` individuels si l'humain le demande aussi pour lui.

## Dictionnaires de corrections : routage par deux occurrences

La forge est le routeur de mise à jour des dictionnaires de transcription (`[competence-privee]`, `[competence-privee]`). Ces compétences ne gèrent jamais leur propre livraison ; leurs références existantes « routé vers skill-check » restent valides par délégation (skill-check renvoie ici) et seront réécrites à leur prochaine mise à jour naturelle, jamais via une redélivraison dédiée.

- **1ʳᵉ correction** d'un mot éligible (courant, mal transcrit par prononciation) → consigner en **candidat** (1 occurrence) dans le bon dictionnaire. Non appliqué.
- **2ᵉ correction** du même mot → **promouvoir** en correction confirmée, puis produire le SKILL.md à jour et le livrer selon l'appareil (protocole ci-dessus).
- Garde-fou : ne jamais promouvoir un mot rare, ambigu, ou corrigé une seule fois. Une correction ferme ne s'applique jamais par-dessus une transcription déjà juste.
- **Exception de cohérence :** l'alimentation des dictionnaires NE déclenche PAS la vérification de cohérence globale (qui vit dans skill-check). Ces ajouts sont fréquents et locaux ; les soumettre à un audit complet à chaque fois serait du gaspillage.

## Fetch-override : régularisation (gravé le 31/07/2026, dette du 22/06 soldée)

Le mécanisme fetch-and-override a été voulu par l'humain le 22/06/2026, déversé le 25/06 dans `state/mecanisme-fetch-override.md` avec un TODO explicite (« formaliser en extension de skill-forge sous council + CRV »), puis **mécanisé** dans `engine/fetch_override.py` sans jamais être régularisé ici. Un `grep` de ce SKILL.md revenait vide sur `fetch|override` jusqu'à aujourd'hui. Cette section EST la régularisation : à partir d'ici, le foyer du mécanisme est skill-forge, et `state/mecanisme-fetch-override.md` n'est plus qu'un pointeur.

### Le principe

Une compétence **livrée mais pas encore installée** a sa version courante dans le repo, sous `skills/<nom>/SKILL.md` (source de vérité unique, mandat coca) ; `delivered/<nom>/SKILL.md` en est le miroir régénéré par la CI `centralisation-sync`. Tant que l'install n'est pas **CONFIRMÉE** (par l'humain, ou par self-check disque du mont), on **FETCHE la version repo et on OPÈRE DESSUS** : le corps installé périmé est ignoré.

Bénéfice qui a motivé le mécanisme : le repo porte le SKILL.md **entier**. Avant, le standby ne tenait qu'un manifeste et des deltas dans une note plafonnée, d'où une faculté amputée à chaque livraison hors-session.

### Le caveat, à ne jamais taire

Le **déclenchement automatique** reste gouverné par la description **INSTALLÉE**. Si la livraison a changé la description, le trigger suit l'ancienne jusqu'à l'install : l'override du CORPS est sûr, l'override du DÉCLENCHEMENT ne l'est pas. Conduite : description ~inchangée, l'override est transparent ; description modifiée, le dire et charger la compétence à la main en attendant l'install.

### Ce n'est PAS un chargeur

Correction de racine, tirée de `state/chargeur-skills-chat.md` : fetch-override n'a jamais été un chargeur de compétences et n'a jamais tourné en Chat. C'est une **doctrine de lecture**. Attribuer une panne de chargement à « un fetch-override cassé » est un faux diagnostic ; le chargement des compétences côté Chat a son propre foyer.

### La mécanisation, et sa dette

`engine/fetch_override.py` existe (`--check` rend rc=1 sur dérive, prévu « pour un hook ou la CI », plus `--apply`, `--json`, et un mode lecture seule par défaut). ~~Dette ouverte au 31/07/2026 : il n'est appelé par RIEN.~~ **SOLDÉE, et la dette elle-même était périmée : sondé le 03/08 à 19:47, `fetch_override.py --hook` EST câblé dans `hooks.SessionStart` de `[profil-utilisateur]`** (et cité par `.github/workflows/centralisation-sync.yml`). La phrase ci-dessus a menti pendant 3 jours **dans le sens pessimiste**, ce qui coûte autant qu'un faux vert : elle fait refaire ce qui est fait. Ne pas la rejouer ; re-sonder avant de la ré-ouvrir. C'est ce chemin `--hook` qui porte, depuis le 03/08, le **voyant de fraîcheur du marketplace** (détecteur indépendant du réparateur `marketplace_sync.py` : muet au vert, une alerte par 24 h maximum, texte plafonné à 200 octets).

### Ce que le rappel doit porter

Quand on rappelle ce qui a bouge, servir pour chaque item son **chemin repo** et le **commit** qui le porte, et signaler que le corps courant est deja operant par fetch-override, republie ou pas. Autrement dit : « pas encore republie » n'est jamais une raison de travailler sur un corps perime, ni de faire attendre un chantier. Et quand la description a bouge, le dire a cet endroit precis, puisque c'est le seul cas ou la republication conditionne vraiment le comportement.

<!-- racine-livraison-2026-08-08 -->

## LIVRAISON : le plugin sert, on n'installe plus rien (racine, 08/08/2026)

**Cette section prime sur toute mention de zip, de paquet ou d'installation qui
subsiste ailleurs dans ce corps.** Ces mentions decrivent un circuit RETIRE le
02/08/2026 et n'ont pas ete purgees ; tant qu'elles vivent, c'est cette section
qui tranche.

### Le circuit reel

| ce qui fait foi | `[racine-locale]<nom>\SKILL.md`, pousse sur `main` |
|---|---|
| ce qui est servi | le **plugin** (`la-solution-chat`, `la-solution-claude-code`) |
| ce qui est mort | `~/.claude/skills` -- fossile divergent, retire le 02/08 |
| ce que fait l'humain | **rien**. Il n'installe pas. Le plugin livre. |

### Trois consequences dures

1. **Ne jamais produire de paquet a installer** (zip, dossier de skills, liste de
   fichiers a copier) comme livrable a une personne. C'est un livrable mort : il
   demande un geste que plus personne ne fait. Livrer = **pousser sur `main`**,
   et le dire en une phrase.
2. **Ne jamais auditer l'etat d'une competence dans `~/.claude/skills`.** On sonde
   le depot quand on va ecrire dans le depot, le cache du plugin quand on veut
   savoir ce qui est REELLEMENT servi a une surface. Cf.
   `lessons/2026-08-08-on-sonde-la-meme-copie-que-celle-qu-on-va-ecrire.md`.
3. **Le compte rendu de livraison porte le commit, pas le fichier.** « pousse sur
   main, `<sha>` » et non « voici le pack ».

### Pourquoi ce defaut a tenu

Le canon disait deja tout cela dans `engine/jauge/jauge-calibration.md` (G1).
Mais la competence chargee AU MOMENT DE LIVRER disait l'inverse. Entre un canon
juste range ailleurs et une competence fausse chargee sous la main, c'est la
competence qui gagne -- toujours. **Une doctrine qui vit a deux endroits doit etre
corrigee la ou elle est LUE au moment du geste, pas seulement la ou elle est vraie.**


### Le rituel est ABOLI (ordre, 13/08/2026)

« balance la patate », « balance moi la patate », « degaine moi la patate » et
« balance la patate CLI » sont RETIRES du vocabulaire. Ils faisaient dependre une
livraison d'une phrase de l'utilisateur : exactement le geste que la racine du
08/08 supprime. Ils ont survecu cinq jours dans ce corps parce que la racine a dit
« ces mentions n'ont pas ete purgees » au lieu de les purger. **Une racine qui
constate un residu sans le retirer laisse le residu gagner** : c'est la competence
chargee sous la main qui parle au moment du geste, pas la ligne qui la desavoue.

**Ce que je fais, SEUL, a chaque fois qu'une competence bouge :**

1. Ecrire dans `skills/<nom>/SKILL.md` au canon. Compétence, plugin ou connecteur neuf : son entrée par besoin dans `plugin-hooks/la-solution-chat/arsenal.json` part dans la même poussée (`python engine/arsenal/epreuve.py --canon` VERT) ; l'humain ne tape jamais une commande (ordre du 22/12/2026).
2. Pousser sur `main` ; `delivered/` se regenere par la CI `centralisation-sync`.
3. Le workflow `marketplace-fraicheur` republie les DEUX plugins dans le meme pas
   (`la-solution-chat` et `la-solution-claude-code`). Le secret `MARKETPLACE_PAT`
   est pose depuis le 03/08/2026 : reparation REELLE, pas mode degrade. Filet si le
   workflow ne mord pas (commit `[skip ci]`, par exemple) : la tache locale de [noeud]
   `[ecosysteme]-MarketplaceFraicheur`, horaire, ou `marketplace_sync.py --tache` a la main.
   **Plugin d'equipe (Team), ordre du 21/12/2026 : il suit le principal, segmentation comprise.** La meme
   tache de [noeud], dans le meme run, reconstruit et publie `la-solution-equipe` par `engine/plugin_equipe/build_plugin_equipe.py`
   (EXCLUES, `nettoyage_societe`, sondes [societe] et anti-secret : une sonde rouge ou un coffre illisible = rien ne part). Seule
   la segmentation differe entre les deux plugins. Temoin : `build_plugin_equipe.py --retard` (rc 1 si un commit de
   contenu attend plus de 90 min), joue aussi par le job temoin de `marketplace-fraicheur`. Un canon de surcouche
   signale « A RELIRE » au build se porte dans `engine/plugin_equipe/surcouches_societe/` puis `nettoyage_societe.py --relu`.
4. **Prouver, jamais supposer** :
   `python engine/marketplace_sync.py --check --clone [racine-locale]`
   Lire le verdict par son SENS, jamais par son nombre : `seul_canon` / `seul_plugin`
   non nuls = entree morte ou manquante (grave) ; `divergent` non nul = corps perime,
   donc retard de publication, benin tant que la version publiee reste >= aux installees.
   **Et prouver contre le CANON, pas contre le dérivé (leçon chat18 L1 du 26/08/2026) :** après une gravure dans `skills/`, attendre que la régénération de `delivered/` soit dans l'historique, relancer `[ecosysteme]-MarketplaceFraicheur` (ou
   `marketplace_sync.py --tache`), puis comparer OCTET POUR OCTET le clone marketplace à `skills/` du dépôt et grep la greffe
   dans le clone. Preuve du 26/08 : avant, `coffre-a-pieces` 19 439 octets contre 17 552 et greffe absente ; après PR #237 et
   build `eae6f97`, 19 439 contre 19 439 et greffe présente. Le chiffre du sync ne remplace pas ce grep.
5. **Mesurer la COMPLÉTUDE, pas seulement la fraîcheur** (ordre 12/09/2026 : « assure toi
   de ne jamais rater les corrections, leçons etc récentes ») :
   `python engine/sonde_diffusion_due.py` : question fermée « ai-je gravé quelque chose depuis la
   dernière publication SERVIE ? », seuil : écart non vide = publication DUE, rc 1. Elle comble le
   trou entre les étapes 4 et 6 : `marketplace_sync` juge le dépôt PUBLIÉ, jamais l'artefact SERVI.
   **Publié n'est pas servi** : la synchro de claude.ai ne part que d'une PR MERGÉE PORTANT UN BUMP
   de `version` de plugin. Or `build_marketplace._version()` dérive la version du NOMBRE DE COMMITS
   du canon. Deux builds du MÊME commit rendent la MÊME version, donc tout ce qui entre dans un
   build sans faire avancer le canon est publié SANS jamais devenir servable (mesuré le 12/09 :
   PR #347 mergée sans bump, 8 fichiers publiés inservables, l'état servi resté #346).
6. **Éligible, puis servi** : `python engine/marketplace_temoin.py` (déclencheur PR, bump, fraîcheur, servi). Les trois premières
   mesures disent que claude.ai POURRAIT reprendre la version ; seule la quatrième (`python engine/marketplace_servi.py`, sur [noeud])
   dit qu'il l'a reprise. Du 18 au 20/12/2026 les trois premières sont restées vertes pendant que le Chat servait 0.1.11175 :
   l'application GitHub « Claude » avait perdu l'accès à la-solution-marketplace.
   - Verdict `ECART`, ou champ `plugin_chat` rendu par [noeud]:geste0 : lire d'abord la version de la conversation en cours
     (`~/.claude/plugins/synced/*/la-solution-chat*/.claude-plugin/plugin.json`, la plus haute). Encore en retard : le dire à l'humain
     une fois, avec le remède, deux gestes que lui seul peut faire : dans GitHub, redonner à l'application « Claude » l'accès au
     dépôt ; dans claude.ai, sur la fiche du plugin, « Mettre à jour ».
   - `EN_ATTENTE` : moins de 2 h depuis la publication, attendre. `NON_MESURE` : aucun lancement de Claude Code sur [noeud] depuis,
     manifeste absent, ou dépôt publié non rafraîchi (journal `[racine-locale]`) ; ni un vert ni une panne.
7. Rendre compte par le **commit** et par le **chiffre de la sonde**, jamais par un paquet. **Une correction du Chat n'est
   « réparée » que servie** : tant qu'une conversation ouverte APRÈS la publication ne porte pas la version qui la contient, écrire
   « publié en 0.1.X, servi en 0.1.Y », jamais « réparé ». Cas du 19/12/2026 : « Réparé » rendu à l'humain pour 0.1.11237, jamais
   servie. Leçons : `lessons/2026-12-20-chat-11-publie-n-est-pas-servi-sur-le-chat.md` et
   `lessons/2026-12-20-chat-23-synchro-claude-ai-muette-quand-l-app-github-perd-l-acces.md`.

Hors verdict `ECART` (étape 6), le seul geste qui reste a un humain est le rafraichissement du plugin dans SON client :
le cache d'une surface deja ouverte ne se recharge pas tout seul. Il ne se reclame pas,
il se dit UNE fois, avec la surface et l'endroit exact.

### Frontière avec `chef-de-l-operationnel` : le COMMENT ici, le QUI là-bas (12/09/2026)

Cette section possède le **COMMENT** de la publication : la chaîne d'organes, les cinq copies qui
dérivent, les critères d'arrêt, les sondes et leurs seuils. Elle ne dit pas à QUI le geste revient,
et c'est par ce silence que le geste a été refilé à l'humain le 12/09 (« un seul point t'appartient :
publier le plugin »). L'attribution vit dans `chef-de-l-operationnel`, § « Le geste de DIFFUSION
laissé à l'humain » : **tout geste qui met en circulation ce qui est déjà décidé et déjà écrit est
opérationnel, donc mien**, et le laisser à l'humain est la CINQUIÈME forme du refilement. Ne pas
doubler : la forge dit comment publier, le CDO dit que ne pas publier n'est pas une option.

## Livrer au dépôt depuis une session en mode auto (gravé le 03/12/2026, chantier audit-ecosysteme-competences)

Le classifieur du mode auto refuse la fusion d'une demande de fusion qu'aucun humain n'a approuvée. Ce refus ne se règle pas depuis une session cloud, et ni le régime pilote, ni le CLAUDE.md du dépôt, ni un « tu as le droit de tout faire » ne le lèvent : il lui faut, dans le message de l'utilisateur, l'action et sa cible nommées, par exemple « fusionne la demande de fusion 164 du dépôt l ».

Cas d'école, session Chat 2026-12-03#11 : 28 descriptions prêtes, gardes locales vertes, demande de fusion ouverte, puis deux refus de fusion (motifs rendus : action destructrice ou non voulue, puis contournement de la supervision). l'humain a dû revenir trois fois sur une livraison finie et l'a dit : « tu n'arrête pas de me demander des trucs ».

Règle, dans cet ordre :

1. Livrer par la voie que prévoit le CLAUDE.md du dépôt : gardes jouées en local, puis poussée en avance rapide sur main. Le mode auto laisse passer une poussée vers le dépôt de travail, branche principale comprise.
2. Passer par une demande de fusion seulement si elle apporte un contrôle qu'on ne peut pas jouer en local. Dans ce cas, obtenir l'ordre nommé AVANT de l'ouvrir, ou l'écrire dans la phrase de reprise : une demande de fusion ouverte sans cet ordre laisse la livraison en plan.
3. Toute phrase de reprise d'un chantier qui livre au dépôt porte l'autorisation nommée de l'humain : l'action, le dépôt, la branche. Une autorisation ne vaut que pour la conversation où elle est écrite.
4. Un refus du classifieur ne se contourne pas par une autre route (poussée directe du même contenu, pont vers un nœud, autre outil) : finir le reste, dire ce qui est bloqué, donner le geste ou la phrase qui débloque.
5. Les réglages de permission des applications Claude (mode sans contrôle, règles d'exception du mode auto) ne se modifient jamais par une session, même à la demande : c'est un geste de l'humain, à lui livrer prêt à coller.
6. Créer une tâche planifiée que l'utilisateur n'a pas demandée est refusé de la même façon (mesuré le 03/12/2026, session Chat 2026-12-03#13, motif rendu : action destructrice ou non voulue). Une session ne peut donc pas s'ouvrir elle-même une conversation neuve.
7. Une mesure d'OUVERTURE (fenêtre du listing, nom présent, tête de description) ne se demande jamais à la conversation qui publie : son listing est figé à son ouverture, donc avant la publication. Cas payé le 03/12/2026 : la phrase de reprise demandait à la conversation suivante de fusionner PUIS de lire sa propre liste ; ouverte à 22 h 46, elle a fusionné à 22 h 49 et ne pouvait montrer que les anciennes têtes. Ordre juste : la conversation N publie et lit la version au marketplace ; la conversation N+1 mesure à son ouverture, en premier geste de sa phrase de reprise. L'arrivée du plugin dans une conversation déjà ouverte ne se présume pas : 2 minutes, 15 minutes, puis aucune arrivée en 46 minutes, sur trois mesures du 03/12/2026.
8. « Gardes jouées en local » veut dire : rejouer les étapes des workflows que la plage de fichiers déclenche, et dresser la base rouge de main par la dernière conclusion de chaque workflow (API des runs), jamais en recopiant la liste d'un état. Une garde à filtre de chemins reste rouge sans se montrer tant que personne ne touche ses chemins : le 03/12/2026 l'état en listait 6, la mesure en a rendu 9. Outil : `python engine/gates/gates_locaux_ls.py --plage <base> <tête> --repo <dépôt>` (mode de l'organe depuis le 07/12/2026, qui remplace `python3` par l'interpréteur courant : aucun relais à poser sous Windows ; l'annexe `handoffs/audit-ecosysteme-competences/annexes/gardes_locales.py` n'est plus qu'un relais vers lui), option `--liste` pour voir sans exécuter. La poussée ne part que si son code de retour vaut 0. Avant de pousser un commit qui touche un workflow, lire son filtre de chemins : s'il se liste lui-même et qu'il déploie, le commit part seul, avec `[skip ci]` (`lessons/2026-10-24-runner-gh-2410-toucher-un-workflow-de-deploiement-deploie.md`).
9. Le rejeu local du point 8 exécute les étapes `run:` des workflows SUR LE NŒUD, dans le dépôt partagé (`[racine-locale]`, son magasin d'objets et son `.git/config`, communs à tous les worktrees), sans `GITHUB_ACTIONS` et en ignorant les `if:` d'étape (sauf un `if:` réservé aux pull_request, que le rejeu saute). Qui écrit ou modifie une étape qui appelle git n'y met donc aucun geste qui modifie le dépôt ou sa configuration (`git fetch --depth`, `--unshallow`, `--deepen`, `git config` hors lecture, `git remote set-url`) sans le borner au runner par un test positif de `GITHUB_ACTIONS` qui le garde vraiment dans le `run:` lui-même (la seule présence du mot ne borne rien) ; une identité de commit se pose par les variables `GIT_AUTHOR_NAME`, `GIT_COMMITTER_NAME` et leurs `_EMAIL`, jamais par `git config --global`. Déclencheur : « j'écris une étape de workflow qui appelle git ». Cas payés le 07/12/2026 : `.git/shallow` posé dans le dépôt partagé de [noeud] puis de [noeud] par un `fetch --depth=1` (corrigé par `22d74b1`), identité `ci` écrite dans `~/.gitconfig` de [noeud] par deux `git config --global`. Garde : `engine/git_mutant_hors_runner_gate.py` (workflow `git-mutant-hors-runner-gate.yml`, banc `--banc`), qui exempte les workflows que le rejeu ne joue jamais (EXCLUS de `gates_locaux_ls.py`). Leçon : `lessons/2026-12-07-un-step-de-workflow-est-aussi-rejoue-en-local.md` (greffe du 07/12/2026).

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « livre par le plugin », « publie le plugin » passent tels quels ; « mets à jour le marketplace » arrive en « market place », « marquette plèce » ; « état du marketplace » idem ; le nom « skill forge » en « skil forge », « skill forje ». Se reconnaissent sans demander.
- **Sortie.** Sonde marketplace, sha, chemins et numéros de version ne se lisent pas. La voix dit le résultat en mots (« c'est publié, visible à la prochaine conversation ») ou ce qui manque ; la preuve reste côté machine.
- **Sans demander.** Écrire dans `skills/`, pousser sur main, mettre à jour le plugin et le prouver : opérationnel, donc mien (`chef-de-l-operationnel`). Jamais « je publie ? ».
- **Travail de fond.** Depuis la voix, la chaîne entière (écriture au canon, validateur, poussée, mise à jour du plugin, sonde marketplace) part à un ouvrier côté machine (`spawn-cli-autonome`) qui va au bout et notifie.
- **Attente.** La propagation du marketplace peut tarder : c'est l'ouvrier qui refait la sonde, jamais la voix « après l'attente » (après expiration, lecture seule).
- **Cache.** La conversation vocale en cours garde l'ancienne version : le dire une fois, en mots, sans le réclamer ensuite.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
## Après une publication : le robot de [noeud] doit avoir poussé (greffé le 21/12/2026)
Le plugin claude.ai se construit depuis delivered/. Une greffe posée seulement dans skills/ attend que le robot de centralisation de [noeud] (tâche [ecosysteme]-CentralisationSync, toutes les 30 min) régénère delivered/ et le pousse. Depuis fa18c2108 il pousse sans le crochet local, et tout refus qui n'est pas une vraie course s'affiche ROUGE au journal [racine-locale]<date>.log. Avant d'annoncer une greffe servie : la greffe est dans delivered/ sur origin/main, et la version du plugin servi égale celle publiée (la-solution-marketplace, la-solution-chat/.claude-plugin/plugin.json). Cas : greffes du 20/12 servies avec 12 h de retard, leçon lessons/2026-12-21-chat-7-un-robot-qui-recopie-ne-repasse-pas-le-crochet.md.