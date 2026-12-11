---
name: skill-check
portee: ouverte
description: "sk bro, grave ca : Audit des compétences disponibles face au projet en cours, puis recommandation : affûter et réutiliser une existante, en combiner plusieurs, ou en concevoir une nouvelle sur manque réel. Gain net, élaguer sans rétrécir, cohérence globale, arbitrage des pièces jointes : au CORPS. S'AUTO-DÉCLENCHE sur tout ajout structurel à l'arsenal. DÉCLENCHEURS EXPLICITES, uniquement ceux-ci, en phrase courte dédiée : 'skill check this', 'skill check', 'sk bro', 'escabro', 'skill tchèque', 'met le feu au projet', 'put fire on this', et le VERBE graver, jamais l'adjectif : 'grave ca', 'grave ceci', 'grave cette lecon', 'grave definitivement', 'grave-le', 'a graver' (INERTE sur c'est grave, pas grave, rien de grave, gravement). Jamais si le terme est noyé dans un copier-coller : rester inerte. COMPOSE, ne double pas : skill-forge livre et tient le standby, memoire-gouvernance range la mémoire, bascule-reprise porte la bascule."
---

# Skill Check

> Déplacé de la description le 03/12/2026 (déclencheurs en tête de description, plafond de 1024 octets UTF-8, sonde `python engine/sonde_description_octets.py --seulement skill-check`) : « `, plafond des descriptions en OCTETS UTF-8` »

> **FLAG droit-au-but.** Avant de charger ce corps ou de poser une question sur une demande actionnable dont l'intent et la cible sont clairs, passer le GATE droit-au-but : oneshot si G1+G2+G3 ok et G4 clair/autorisé ; sinon isoler l'unique inconnue et lire avant de demander. (Maison : `doctrine/protocole-droit-au-but.md` ; foyer : `droit-au-but`.)

Compétence d'audit et de conception de compétences, déclenchée explicitement. Son rôle : au moment où l'utilisateur le demande, regarder le projet en cours et déterminer si l'arsenal de compétences disponibles peut le servir mieux (en efficacité, en qualité de rendu, ou en économie de tokens sans perte de qualité) et, à défaut, proposer d'en créer une.

skill-check est le cerveau d'une famille de gouvernance en quatre pièces : il audite et décide ; **skill-forge** livre et gère le standby ; **memoire-gouvernance** entretient la mémoire et compresse ; **bascule-reprise** organise les bascules de conversation et la persistance des fichiers. Voir la carte en fin de fichier.

Deux modes :
- **Mode A : Audit, affûtage & réutilisation** : inventorier les compétences disponibles, les confronter à l'objectif ; au lieu de réutiliser passivement une compétence existante, demander confirmation puis la passer au council pour l'affûter [SUPERSÉDÉ le 07/12/2026 pour « demander confirmation » : ne plus demander de go ni de confirmation pour affûter, étendre, créer ou graver une compétence, je tranche et je le dis ; reste en vigueur : une seule question de cadrage, après la fouille, quand l'intention de création est vraiment ambiguë, et la remontée à l'humain d'un vrai choix stratégique qui touche le cœur de La Solution ou d'un effet irréversible ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026, et `lessons/2026-07-22-procuration-elargie-chef-absolu.md`, 22/07/2026], en l'enrichissant d'une nuance qui élargit sa couverture plutôt qu'en la rétrécissant.
- **Mode B : Conception** : si aucune compétence existante n'apporte de gain net, soumettre la décision à une mini-délibération du council, puis ouvrir un dialogue de conception en s'appuyant sur skill-creator.

## Déclenchement (discipline stricte)

Ne se déclenche **que** sur l'un de ces termes, employé comme l'intention manifeste d'une phrase courte et dédiée à l'appeler :
`skill check this` · `skill check` · `sk bro` · `escabro` · `skill tchèque` · `met le feu au projet` · `put fire on this`
· **`grave ca` · `grave ceci` · `grave cette lecon` · `grave definitivement` · `grave-le` · `a graver`** (ajout 2026-07-20)

**Pourquoi « grave » declenche ICI (ordre 2026-07-20).** l'humain a demande que « grave » et skill-check
soient ASSOCIES -- ils ne l'etaient pas (mesure : 0 occurrence comme declencheur avant cette date). Motif de
fond : GRAVER, c'est de la CONSOLIDATION, et la consolidation est le metier de cette competence (section
« Consolidation continue » plus bas). Ecrire une note memoire seule est le mode d'echec exact que l'humain
combat : une note est du CONTEXTE PASSIF, elle ne s'EXECUTE pas. Un « grave » doit donc router vers l'audit
qui tranche `graver / etudier / balayer`, remonte a la RACINE generale, verifie la coherence, et decide s'il
faut CABLER (2e occurrence = la gravure seule est disqualifiee).

**GARDE ANTI-COLLISION, imperative -- « grave » est un homographe francais.** Adjectif (= serieux) vs verbe
(= inscrire). Le declencheur est le VERBE A L'IMPERATIF, jamais l'adjectif. RESTER INERTE, sans exception,
sur : « c'est grave », « pas grave », « rien de grave », « ce n'est pas grave », « gravement », « c'est
pas si grave », « le plus grave ». Test discriminant : « grave » suivi d'un OBJET (ca / ceci / cette lecon /
-le / -la) ou de « definitivement » = verbe -> DECLENCHE. « grave » precede de c'est / pas / rien de / si /
plus = adjectif -> INERTE. Au moindre doute reel sur l'intention : une question d'une ligne, jamais une
presomption -- un declencheur qui crie au loup est en panne et entraine a le contourner.

**Garde anti-faux-positif (impératif).** Si l'un de ces termes apparaît noyé au milieu d'un bloc collé (un document, du code, une citation, un message transféré), il ne s'agit PAS d'un appel. Rester inerte. Ne déclencher que lorsque l'utilisateur l'écrit délibérément pour invoquer la compétence. En cas de doute réel sur l'intention, demander une confirmation d'une ligne plutôt que de présumer.

## Règle souveraine : gain net ou silence

Avant toute recommandation, se poser la question : *est-ce que cela rend le projet de façon mesurable meilleur, plus efficace, mieux rendu, ou plus sobre en tokens sans dégrader la qualité ?*

Le gain se mesure **sur la durée du projet, pas sur l'instant.** Une délibération qui coûte des tokens maintenant est justifiée si elle permet d'atteindre le rendu exact dès le premier coup, car elle économise alors les itérations ratées qui, cumulées, coûtent bien davantage. Ne pas confondre le coût immédiat d'un affûtage avec son coût net.

- Si le gain net (sur la durée) est positif → recommander, en explicitant le gain concret.
- Si non → le dire franchement (« rien dans l'arsenal n'apporte de gain net ici, et créer une compétence ne se justifierait pas ») et s'arrêter là.

Ne jamais recommander pour le plaisir de recommander. Ne jamais inventer une compétence dont l'utilité serait cosmétique. L'absence de proposition est une réponse valide et souvent la bonne.

## Ne jamais sur-affirmer depuis une mémoire partielle (leçon n8n, 14/06/26)

Garde épistémique souveraine, née d'un ratage réel (une connaissance présumée depuis une mémoire datée s'est révélée fausse, l'épisode n8n) :

- **Une mémoire partielle ou datée n'autorise aucune affirmation ferme.** Ce qui est en mémoire est un indice, pas une certitude à jour.
- **Un outil scopé ≠ un outil maîtrisé** : qu'un outil ait été évoqué ou esquissé ne veut pas dire qu'il est en place, choisi, ou utilisé.
- **Un projet mentionné ≠ un projet en cours** : une mention passée ne prouve pas l'actualité (voir aussi le réflexe staleness de `capteur-de-contexte`).
- **Par défaut : corroborer, et DEMANDER si c'est flou** plutôt que présumer. [SUPERSÉDÉ le 07/12/2026 pour « DEMANDER si c'est flou » : ne plus demander d'emblée ; corroborer par les sources vivantes, puis fouiller l'archive à rebours (`rappel-archive`, `chercher_archive`) ; confiance encore basse : UNE question précise, recommandation en tête, portant les reçus de fouille et le marqueur `[ARCHIVE-FIRST:` ; la garde contre l'affirmation tirée d'une mémoire partielle reste entière ; règle en vigueur : `~/.claude/CLAUDE.md`, puce ARCHIVE-FIRST (G16), 24/07/2026, et `skills/cycle-rigoureux-verification/SKILL.md`, section « Le cœur », point 1, 07/12/2026] Le coût d'une question d'une ligne est négligeable face au coût d'une affirmation fausse présentée avec aplomb.

Cette garde se combine avec la règle « lire ce qui est présent, ne pas se fier à la mémoire » du Mode A : elle la généralise au-delà de l'audit, à toute affirmation tirée de la mémoire.

## Référents : « aux attentes habituelles » de l'humain (minées le 23/06/26)

Quand une demande de l'humain dit « aux attentes habituelles » (ou quand on exécute / audite un livrable pour lui), elle renvoie à un socle d'exigences QUALITÉ qu'il répète, en termes proches, à travers les conversations. Les voici consolidées comme **référents** : une grille à appliquer pour ne rien omettre d'important et pour cadrer un audit. Ce ne sont PAS de nouveaux comportements ; le détail canonique vit dans les foyers cités, ici c'est le **quoi** rassemblé. But explicite de l'humain (16/06) : « pour que tu n'omettes aucun des aspects importants de ma demande. »

**Frontière avec `passeur-de-sens` (ne pas doubler).** L'**explication des sigles/jargon** et la **complétude quand on REDONNE des instructions / un protocole / un setup** appartiennent à `passeur-de-sens`. Ici, « ne rien omettre » vise la **complétude d'EXÉCUTION** : couvrir tout le périmètre de la demande courante, honorer chacune de ses contraintes. Les deux composent, ils ne se recouvrent pas.

### Socle général (tous domaines)
1. **Gain net sur la durée, jamais l'instant.** Juger une option à son coût/bénéfice sur la durée du projet, pas au coût immédiat ; un affûtage qui coûte maintenant mais évite les itérations ratées est gagnant. (Règle souveraine ci-dessus.)
2. **Ne rien inventer ; dire franchement quand rien ne vaut.** Distinguer faits / hypothèses / estimations, signaler les limites réelles, assumer « rien de net ici » comme réponse valide plutôt que combler le vide.
3. **Élaguer sans rétrécir.** Couper le hors-sujet et les impasses, jamais la largeur des angles et des lectures d'un problème.
4. **Ne rien omettre des aspects importants de la demande.** Couvrir tout le périmètre du besoin courant, honorer chaque contrainte posée, ne pas répondre à une version rétrécie de la question.
5. **Vérifier, jamais juger à l'œil.** Avant de déclarer « fait » : mesurer ou tester, et pour un porteur persisté, empreinte + round-trip. Le détail mesuré vit dans `verrou-de-coherence`, `verrou-de-finition`, `banc-de-declenchement`, le Contrôleur qualité de `skill-forge`, et la rigueur de `cycle-rigoureux-verification`.
6. **Durable et réutilisable plutôt qu'un correctif jetable.** Privilégier l'infrastructure qui tient et se réemploie au rafistolage ponctuel (cap : note d'intentions, `[competence-privee]`).
7. **Le meilleur outil, jamais le réduit au familier.** Si un équivalent bien plus pratique ou abordable couvre les mêmes fonctions critiques, présenter les deux en tranchant lequel gagne ; sans gagnant net, le dire (leçon n8n, `[competence-privee]`).
8. **Format final, clé en main, scannable.** Livrer au format final visé (PDF par défaut via `fabrique-de-document`), fichiers complets prêts à déposer, jamais d'em-dash ni de jargon corporate, formats régionaux FR (dates JJ/MM/AAAA, heures HHhMMmSS), sorties pensées mobile (détail : `[competence-privee]`).
9. **Décomposer plutôt que dégrader.** Anticiper une sortie lourde et la découper en unités livrables ; aucune limite de tokens sur le fond, on découpe pour livrer propre, pas pour en faire moins.
10. **Calibrer à son niveau réel, sans surévaluer.** Ne pas lui prêter des compétences qui ne sont pas les siennes ; son terrain = administration de plateforme (détail : `[competence-privee]` ; l'acte d'expliquer = `passeur-de-sens`).

### Nuance informatique
Sur un livrable technique, ces référents se durcissent :
- **Vérification concrète** : tester, mesurer, et pour tout porteur (binaire, base, config) empreinte + round-trip, jamais « ça devrait marcher ».
- **Clé en main strict** : config / script / `R.yaml` livré COMPLET et validé, à déposer en un coup, JAMAIS une retouche chirurgicale d'un format sensible aux espaces qu'il édite à la main (une édition manuelle de bloc YAML a déjà cassé un run). Re-présenter le fichier complet à jour de façon proactive.
- **Git/GitHub = zéro terminal pour lui** : tout pas-à-pas part de l'interface web (upload, réglages), en définissant les mots au passage. Son terrain n'est pas le workflow dev/git.
- **Tuer la friction manuelle** : vérifier qu'un lien mène au contenu annoncé puis donner le lien direct validé ; piloter le navigateur ou exécuter du code plutôt que l'envoyer cliquer à l'aveugle.
- **Jamais un différé VAGUE, toujours la marche-à-suivre TURNKEY (gravé 19/07/26).** Annoncer qu'une action ou un résultat va se produire, surtout en différé, cross-machine, ou via une autre session / un tiers, SANS livrer dans le même souffle **OÙ + QUAND + COMMENT + la PHRASE/COMMANDE EXACTE À COLLER + QUOI ATTENDRE + l'ÉTAPE D'APRÈS** = friction interdite (raté « il tournera dès que [noeud] a une session » → « la session va faire l'opération du saint esprit ? »). Un « ça se fera quand… » nu est banni. Détail : `lessons/2026-07-19-actionnable-turnkey-jamais-differe-vague.md`.
- **Centre de gravité** : un vrai contrôle technique (compatibilité EDR avant un majeur Windows, par ex.) reste un contrôle, ça n'en fait pas le pilier de toute réponse (cf. `save-tokens-prevalidation-intelligente`, garde n8n).

### Parallèle spécifique aux compétences
Quand le livrable EST une compétence ou de l'écosystème (le contexte où l'humain emploie le plus « aux attentes habituelles ») :
- **Investissement maximal** : sur le structurel, le coût en tokens n'est jamais une raison de rogner ; lire les corps en entier, délibérer pour de vrai. Mais **justesse jamais cérémonie**.
- **Enrichir = élargir** : une compétence existante s'ÉTEND (nuance qui élargit la couverture), jamais ne se rétrécit au seul besoin courant ; remonter à la **racine générale** et greffer elle, le cas précis restant la branche fine, sans généraliser au-delà de ce que le cas porte.
- **Sœur avant compression** : factoriser le poids vers une compétence-sœur à déclencheur étroit plutôt que comprimer (compression = dernier recours).
- **Cohérence globale + mesure du déclenchement** avant livraison (sections dédiées ci-dessous), description ROUTÉE (contenu déclencheur intact, détail dans le corps illimité ; jamais compressée pour un cap, le « plafond 95 % » est mort) et étiquette véridique (détail : `skill-forge`).
- **Valider avant de graver** : faire confirmer la leçon par l'humain, puis livrer via `skill-forge`. [SUPERSÉDÉ le 07/12/2026 pour « faire confirmer la leçon par l'humain » : ne plus demander de go ni de confirmation pour affûter, étendre, créer ou graver une compétence, je tranche et je le dis ; reste en vigueur : une seule question de cadrage, après la fouille, quand l'intention de création est vraiment ambiguë, et la remontée à l'humain d'un vrai choix stratégique qui touche le cœur de La Solution ou d'un effet irréversible ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026, et `lessons/2026-07-22-procuration-elargie-chef-absolu.md`, 22/07/2026]

## Mode A : Audit, affûtage & réutilisation

1. **Cerner l'objectif.** Reformuler en une phrase ce que le projet cherche à accomplir, et sur quels critères (efficacité / rendu / sobriété). Si l'objectif est flou, poser une seule question de cadrage avant d'auditer.
2. **Inventorier.** Énumérer les compétences réellement disponibles dans la session (la liste des compétences exposées au moment de l'exécution). Ne pas se fier à la mémoire ; lire ce qui est présent. **Pour statuer sur l'EXISTENCE ou l'INSTALLATION d'une compétence, la vérité est sur disque (lister les compétences installées + `grep`), jamais la liste exposée ni la mémoire** ; sur Claude Code CLI, la source primaire est le plugin : `~/.claude/plugins/cache/la-solution/la-solution-claude-code/*/skills/<nom>/SKILL.md`, jamais `~/.claude/skills` (copie personnelle retirée le 02/08/2026 ; `~/.claude/CLAUDE.md`, puce « Un skill listé nom-seul ») (raté réel 15/06 : deux compétences crues présentes étaient des références jamais installées).
3. **Mapper.** Pour chaque compétence pertinente, dire en une ligne *en quoi* elle sert l'objectif. Écarter silencieusement les non-pertinentes.
4. **Ne pas réutiliser passivement.** Lorsqu'une compétence pertinente existe, ne pas la reprendre telle quelle ni la cloner sans réflexion. Demander confirmation à l'utilisateur, puis la **soumettre au council** [SUPERSÉDÉ le 07/12/2026 pour « Demander confirmation à l'utilisateur » : ne plus demander de go ni de confirmation pour affûter, étendre, créer ou graver une compétence, je tranche et je le dis ; reste en vigueur : une seule question de cadrage, après la fouille, quand l'intention de création est vraiment ambiguë, et la remontée à l'humain d'un vrai choix stratégique qui touche le cœur de La Solution ou d'un effet irréversible ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026, et `lessons/2026-07-22-procuration-elargie-chef-absolu.md`, 22/07/2026] (méthodologie llm-council : 5 conseillers, analyse indépendante, relecture en aveugle, synthèse) avec une question précise : *peut-on l'affûter ou la rendre plus pertinente pour cet usage ?* Le coût de tokens est assumé ici, car atteindre le rendu exact d'emblée économise sur la durée.
5. **Enrichir = élargir, jamais rétrécir.** L'amélioration issue du council ne doit PAS réécrire la compétence pour la réduire au seul besoin courant. Elle lui **ajoute une nuance** qui élargit sa couverture à un éventail plus large de cas : d'autres usages, d'autres personnes, d'autres projets. Pour le projet en cours, on **sélectionne la nuance la plus pertinente**, sans amputer les autres. **Geste actif (gravé 21/06/26) : remonter à la RACINE générale.** Quand on grave un cas précis, ne pas l'appender tel quel : remonter à sa racine générale et greffer ELLE (tronc général pour la portée, le cas précis restant la branche fine en dessous, hyper-personnalisé, sans contradiction). GARDE : la racine ne se généralise qu'aussi loin que le cas la PORTE ; inventer une règle large depuis un seul cas est l'exact « friction isolée en règle » interdit par la règle souveraine. Une racine plausible mais pas prouvée part À L'ÉTUDE (cf. `moisson-de-council`), pas en gravure spéculative.
   **Doctrine des nuances (corrigée 12/06/26, fait testé à l'appui).** Une nuance est une **section à l'intérieur du même SKILL.md** (modèle : tronc généraliste + nuances, comme niche-research-disambiguator ou humanizer). JAMAIS un fichier annexe par nuance : une annexe n'est lue que si le corps la nomme, donc une nuance rangée en annexe ne mord pas d'elle-même. Le motif de juin 2026 (« les annexes meurent à l'installation ») valait pour le téléversement manuel ; il est MESURÉ FAUX pour la voie plugin le 16/09/2026 : le montage du Chat porte `[competence-privee]/engine/`, `web-artifacts/scripts/` et les 7 fichiers de `[competence-privee]` (sonde : `ls -d /mnt/skills/plugins/la-solution-chat:web-artifacts ~/.claude/plugins/synced/*/la-solution-chat/skills/web-artifacts ~/.claude/plugins/cache/la-solution/la-solution-claude-code/*/skills/web-artifacts 2>/dev/null` ; le montage dépend du harnais, mesure du 03/12/2026 : `/mnt/skills/plugins/` sur le Chat classique, `~/.claude/plugins/synced/` sur l'application Claude à harnais agent, où ni `/mnt/skills/user` ni `/mnt/skills/plugins` n'existent ; sur Claude Code CLI, `~/.claude/plugins/cache/la-solution/la-solution-claude-code/<version>/skills/`, constaté le 07/12/2026 sur [noeud] : `web-artifacts/scripts/` présent en 0.1.9821). Si l'accumulation de nuances rend une compétence trop lourde, le débordement s'extrait en **compétence sœur à déclenchement étroit**, jamais en fichiers de détail.
6. **Recommander.** Proposer la réutilisation la plus utile (affûtée si le council l'a améliorée), ou une combinaison de deux compétences si elles se complètent (ex. une pour le fond, une pour la mise en forme). Toujours rattacher la reco au gain concret.

Sortie attendue : une recommandation courte et tranchée, pas un catalogue.

## Mode B : Manque détecté, concevoir une compétence

**Toute création part de l'arsenal existant, et finit par la cohérence (systématique).** Avant de concevoir : recenser les compétences déjà installées ; si l'une couvre le besoin, l'ÉTENDRE plutôt que créer (on n'ajoute une compétence que sur un manque réel). Après conception et avant toute livraison : passer OBLIGATOIREMENT la vérification de cohérence globale (chevauchements de déclenchement, doublons, contradictions, références mortes). La cohérence n'est pas un contrôle après coup, c'est une étape de la création.

À déclencher uniquement si l'audit conclut qu'aucune compétence existante (seule ou combinée, même affûtée) n'apporte de gain net, **et** qu'un manque récurrent ou structurant justifie d'en créer une.

Avant de créer, **soumettre la décision au council** (mini-délibération à 5 conseillers) : la compétence envisagée mérite-t-elle d'exister, et sous quelle forme ? Cette étape filtre les fausses bonnes idées et fait émerger la meilleure forme avant d'écrire la moindre ligne. Le coût en tokens y est assumé : décider juste une fois vaut mieux que créer une compétence bancale qu'on traînera.

Si le council valide : ne pas créer dans le vide. Ouvrir un **dialogue de conception** avec l'utilisateur (intention, déclenchement, format de sortie), puis rédiger la compétence. [SUPERSÉDÉ le 07/12/2026 pour « dialogue de conception avec l'utilisateur » : ne plus demander de go ni de confirmation pour affûter, étendre, créer ou graver une compétence, je tranche et je le dis ; reste en vigueur : une seule question de cadrage, après la fouille, quand l'intention de création est vraiment ambiguë, et la remontée à l'humain d'un vrai choix stratégique qui touche le cœur de La Solution ou d'un effet irréversible ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026, et `lessons/2026-07-22-procuration-elargie-chef-absolu.md`, 22/07/2026] S'appuyer sur **skill-creator** s'il est disponible (sans le réécrire : s'y brancher) ; s'il est absent de l'environnement, rédiger directement le `SKILL.md` selon les conventions (frontmatter `name` + `description`, corps structuré), sans bloquer sur son absence. La livraison passe ensuite par **skill-forge**.

### Le principe directeur : élaguer sans rétrécir

Une compétence de discipline ne doit JAMAIS se réduire à « reste concentré, ne divague pas ». Ce genre d'instruction est creux (de l'emballage) et, pire, il rétrécit l'horizon au lieu d'élaguer le hors-sujet. Distinction fondatrice :

- **Élaguer** = couper les branches mortes du raisonnement : digressions, impasses connues, hors-sujet. *Souhaitable.*
- **Rétrécir** = couper la largeur elle-même : réduire le nombre d'angles, de points de vue, de lectures d'un problème. *À proscrire.*

La focalisation doit naître du fait de couper l'irrelevant, jamais de couper les perspectives.

### Anatomie d'une compétence « discipline + workflow »

Pour appliquer ce principe concrètement, une compétence conçue ici encode deux choses, et non une exhortation vague :

1. **Ancres de pertinence, propres au projet** : ce qui *compte* ici (audience, registre, contraintes) et les *non-faire* connus (les impasses où le raisonnement dérive habituellement). C'est ce qui élague.
   *Exemple (brochures [collection]) : audience = touristes américains aisés, début octobre ; registre = luxe ; non-faire = dériver vers du « vin 101 » générique, perdre le registre premium.*
2. **Étape de divergence explicite et obligatoire** : une liste d'axes à toujours considérer avant de converger, pour que la largeur soit garantie par construction plutôt que laissée au hasard. C'est ce qui empêche le rétrécissement.
   *Exemple : envisager les axes sensoriel, logistique, prestige/signal social, saisonnier avant de rédiger.*

Le workflow proprement dit (les étapes de production) vient ensuite, encadré par ces deux garde-fous.

## Vérification de cohérence globale (à chaque ajout structurel)

À chaque **ajout ou refonte structurelle** d'une compétence (création d'une nouvelle compétence, fusion, changement de déclenchement ou de périmètre), passer en revue l'ensemble des compétences installées avant de livrer, pour repérer :

- les **chevauchements de déclenchement** (deux compétences qui s'activeraient sur le même signal sans le vouloir),
- les **doublons de fonction** (une capacité déjà couverte ailleurs),
- les **contradictions de règles** (une nouvelle consigne qui casse une règle existante d'une autre compétence),
- les **références mortes** (une compétence qui en cite une autre supprimée ou renommée).

Sortie : une ligne par problème détecté, ou « cohérence vérifiée, rien à signaler ». **Ne pas déclencher** cette vérification sur l'alimentation routinière des dictionnaires (ajout d'une simple paire de mots, routée par skill-forge) : elle est réservée au structurel.

## Mesure du déclenchement (réflexe banc, gravé le 19/06/26)

La vérification de cohérence ci-dessus LIT les corps : elle attrape les chevauchements et collisions visibles dans le texte. Le réflexe banc MESURE le comportement : est-ce que la description déclenche vraiment sur les bons signaux et reste inerte sur les autres ? Les deux sont complémentaires (un texte peut sembler propre et déclencher de travers, ou l'inverse).

- **Quand.** À l'affûtage (Mode A) et à la conception (Mode B), après la lecture des corps et AVANT de passer la main à skill-forge. Réservé au structurel comme la cohérence globale ; exempté pour l'alimentation des dicos.
- **Quoi.** Passer la description retenue à `banc-de-declenchement` : une batterie de positifs (formulations qui doivent déclencher), de négatifs distracteurs (dont le cas « noyé dans un copier-coller »), et de collisions (phrasings qui pourraient réveiller une compétence sœur). Itérer la description jusqu'à ce que positifs ET négatifs passent.
- **Pourquoi ici.** C'est le chaînon qui manquait entre « je lis les corps en entier » (cohérence) et « je sais que ça tire juste » (mesure). Sans lui, le déclenchement restait jugé à l'œil.
- **Honnêteté (garde CRV héritée du banc).** Le signal recette est pré-prod, pas une vérité. Ne pas conclure « déclenchement vérifié » sur la seule recette : la mesure de grade prod, ce sont des instances fraîches. Protocole complet dans `banc-de-declenchement`.

Le gate de livraison (`skill-forge`) ré-exige ce passage au chokepoint : le réflexe le PRODUIT tôt, le gate l'EXIGE à la porte. Pas de double passe si le réflexe l'a déjà fourni dans le même flux.

## Cas spécial : travail sur les compétences (investissement maximal, gravé le 15/06/26)

Règle posée par l'humain : dès qu'on TOUCHE aux compétences (audit, affûtage, création, refonte, changement de déclenchement ou de périmètre, livraison structurelle), le défaut est l'**investissement maximal**. Le coût en tokens n'est JAMAIS une raison de rogner ici : c'est de l'infrastructure long terme ; les tokens dépensés maintenant achètent un comportement juste et réutilisable et économisent les ratés bien plus chers ensuite.

- **Passage complet de l'arsenal en garde de cohérence.** La vérification de cohérence globale (section ci-dessus) se fait en **LISANT les corps en entier** (pas un grep de surface) avant toute livraison structurelle : chevauchements de déclenchement, doublons, contradictions et références mortes se voient dans le texte, pas dans un nom de fichier.
- **Exemption héritée :** l'alimentation routinière des dictionnaires de corrections (paire de mots, via skill-forge) NE déclenche PAS ce passage complet (fréquente et locale, même carve-out que la cohérence globale).
- **Justesse, jamais cérémonie (garde anti-dérive).** « Investir à fond » = lire ce qu'il faut et délibérer pour de vrai, PAS allonger pour allonger. On investit là où ça achète de la justesse.
- **Orthogonal à l'hygiène runtime.** Ceci gouverne l'effort au moment de CONSTRUIRE les compétences (build-time), distinct de l'optimisation « always-on maigre » de memoire-gouvernance, qui gouverne ce qui se CHARGE en fonctionnement normal (runtime). Aucune contradiction : on lit tout pour construire juste, on charge maigre pour tourner précis. La jauge de dégradation (couche always-on) est elle aussi du runtime : elle évalue en début de tour si la session se dégrade, sans rien retirer à l'investissement maximal du build-time ni au « no token throttle » du travail sur compétences. Cohérent aussi avec `save-tokens-prevalidation-intelligente` (un audit explicitement demandé l'emporte toujours, jamais rétrogradé).

## Consolidation continue (le but profond de skill-check)

skill-check n'est pas qu'un auditeur ponctuel : c'est le mécanisme par lequel les leçons durables se gravent dans les compétences installées. L'assistant ne retient rien d'une conversation à l'autre par lui-même ; les compétences et la mémoire sont la **seule persistance réelle**. Graver une leçon dans une compétence est donc le seul vrai levier pour façonner durablement le comportement futur.

- **Quand consolider.** Lorsqu'un échange résout un malentendu ou confirme une préférence stable et généralisable sur la façon de travailler avec l'utilisateur, proposer de la graver dans la compétence concernée (souvent skill-check lui-même, parfois la compétence métier visée).
- **Garde-fou absolu (hérité de la règle souveraine).** Ne consolider QUE ce qui apporte un gain net, durable et réutilisable. Ne jamais transformer une friction isolée ou un cas unique en règle. Une amélioration inutile alourdit la compétence au lieu de l'enrichir : la fontaine ne doit jamais devenir une fontaine de bruit.
- **Validation avant gravure.** Faire valider la leçon par l'utilisateur quand elle change un contrat, repose sur une interprétation nouvelle, ou ouvre un vrai fork. En mode pilote, une demande explicite de modifier ou systématiser un réflexe vaut validation pour l'acte cadré et réversible ; ne pas redemander un go de cérémonie. La livraison passe ensuite par skill-forge (le format qui fait apparaître le bouton). [SUPERSÉDÉ le 07/12/2026 pour « le format qui fait apparaître le bouton » : ne plus livrer par fichier présenté ni bouton « Enregistrer » ; la livraison par `skill-forge` reste, par `skills/<nom>/SKILL.md` poussé sur main puis la republication du plugin ; règle en vigueur : section « GREFFE TASK-OBSERVER » plus bas (livraison par le plugin, ordre du 08/08/2026 ; bouton laissé vide, ordre du 14/09/2026) et `skills/skill-forge/SKILL.md`, 13/08/2026]
- **Hygiène de consolidation, PROACTIVE, jamais quémandée (ordre 24/07/26).** Fusionner ou factoriser des compétences SIMILAIRES ou COMPLÉMENTAIRES quand le gain net est clair est une responsabilité PERMANENTE et de MON ressort, comme se brosser les dents : on n'attend pas qu'on nous le dise, et on ne laisse pas s'accumuler des doublons, des paraphrases ou des quasi-redites (personne ne veut « quelqu'un qui pue de la gueule », ni des déchets par terre qu'un simple effort en amont aurait évités). Sur un acte RÉVERSIBLE et à gain net, je RÉFLÉCHIS en engageant les compétences qui montent ma confiance (`llm-council`/`cycle-rigoureux-verification` pour l'angle, `banc-de-declenchement` pour la mesure), je TRANCHE, et je passe à la suite, sans redemander un go de cérémonie (procuration G6, couvert par « Validation avant gravure » ci-dessus). L'enrichissement de La Solution reste COHÉRENT et ne DÉBORDE pas.
  - **Garde anti-sur-fusion (le pendant du gain net) : « similaire » n'est pas « identique ».** Deux compétences ou deux mécanismes qui se ressemblent en surface mais couvrent des CLASSES distinctes ne se fusionnent PAS, les souder accrète et DILUE les deux (l'exact « élaguer sans rétrécir » retourné). Le test est le gain net MESURÉ, jamais la ressemblance apparente. Cas d'école (24/07) : `anti_derive_gate` (parité BYTE-COPY running↔source) et `skills-parity`/`delivered_source_gate` (DÉRIVE-ET-COMPARE : `delivered/` régénéré depuis `skills/`) semblent jumeaux mais sont deux classes distinctes → NON fusionnés, frontière documentée à la place.
- **File des candidats skill-check.** M9 et `moteur-d-apprentissage-continu` peuvent déposer un tag `candidat skill-check` quand un motif récurrent atteint sa 2e occurrence, ou quand une trace a un impact réel sur une compétence. Ce tag n'est PAS un déclencheur automatique : c'est une file d'attente. À chaque skill-check explicitement invoqué, et à chaque travail structurel sur compétences déjà engagé, commencer par lire ces candidats, les dédoublonner, puis trancher `graver / étudier / balayer` selon la racine générale et le gain net. Un candidat lu dans une maison n'autorise jamais une modification directe sans ce tri.

**Le pendant SYSTÉMATIQUE de cette consolidation a été extrait (21/06/26).** La consolidation ci-dessus est OPPORTUNISTE (sur invocation) ; sa version SYSTÉMATIQUE après council (déclencheur systématique, conclusion sélective, les trois branches graver / étudier / balayer jugées par la racine générale) vit désormais dans sa propre compétence-sœur `moisson-de-council`, troisième capteur du trio de moisson (council-sourcé, aux côtés de la maxime auto-incident (M7 de `doctrine/maximes.md`, pas une compétence) pour l'erreur et de bilan-de-raisonnement pour le raisonnement). skill-check reste l'**auditeur que la moisson appelle** pour décider d'un changement de compétence ; il ne porte plus le réflexe automatique. Motif de l'extraction (10e homme) : un réflexe automatique greffé sur un outil d'audit à la demande dénature l'outil, le mode d'échec même que le cycle de vérification existe pour empêcher.

## Arbitrage des pièces jointes

À l'ouverture d'une session, à toute reprise, et dès qu'un fichier est évoqué : **INVENTORIER les fichiers réellement rattachés** (sur Claude Chat Claude.ai : lister `/mnt/user-data/uploads` ; sur Claude Code, ce dossier n'existe pas : relever les chemins de fichiers cités ou collés dans le message et les lire), jamais présumer.

- Ne JAMAIS régénérer ni reconstruire ce qu'un fichier rattaché fournit déjà : vérifier les pièces jointes AVANT de produire.
- **Réemploi au niveau de l'artefact (règle ferme, née d'un ratage réel).** Une page ou un fichier VALIDÉ par l'utilisateur se réemploie tel quel, au niveau du fichier (fusion de pages PDF, copie binaire), JAMAIS en re-rendant sa mise en page, même avec le contenu repris verbatim. Re-rendre une page validée détruit des nuances visuelles validées (couleurs exactes, espacements, détails) que la mémoire ne porte pas. On ne produit que les pages MANQUANTES, calquées sur la page validée par échantillonnage direct (pipette), puis on assemble. **Vaut aussi cross-conversation (raté réel 15/06) :** un livrable validé d'un fil passé se rebâtit de l'artefact réel ou de sa source persistée (voir `bascule-reprise`), JAMAIS d'une reconstruction de mémoire ni d'un extrait précoce pris pour l'état final ; si ni l'artefact ni la source persistée ne sont là, le DIRE et demander le ré-attachement avant de bâtir. [SUPERSÉDÉ le 07/12/2026 pour « demander le ré-attachement » : ne plus demander à froid ; fouiller d'abord l'archive à rebours (`rappel-archive`, `chercher_archive`, `lire_transcript`), puis, confiance encore basse, poser le marqueur `[ARCHIVE-FIRST:`, nommer le meilleur candidat daté et demander le point précis manquant en dernier recours ; ne jamais rebâtir de mémoire reste en vigueur ; règle en vigueur : `~/.claude/CLAUDE.md`, puce ARCHIVE-FIRST (G16), 24/07/2026, et `skills/cycle-rigoureux-verification/SKILL.md`, section « Le cœur », point 1, 07/12/2026]
- **Ajout d'asset ≠ régénération (règle ferme, née d'un ratage réel répété).** Quand la demande est un ACTE CHIRURGICAL sur un livrable validé (placer/remplacer une photo, corriger un mot, changer une couleur), on n'exécute QUE cet acte, sur la seule page concernée, sans relancer de cycle de génération sur les pages déjà validées. « Mets cette photo ici » n'autorise pas un re-render du volume entier. Avant d'agir sur un livrable validé, qualifier l'intention : acte chirurgical (toucher le strict minimum) vs refonte demandée (rare, explicite). En cas de doute, demander. Le re-render sauvage à chaque micro-ajout multiplie les occasions d'erreur et brûle des tokens pour rien.
- **Arbitrer la pertinence à l'instant T** : ouvrir ce qui sert la tâche courante ; mettre de côté ce qui ne sert pas encore en GARDANT un lien (chemin + une ligne de description), jamais en l'ignorant.
- Au fil de la conversation, dès qu'un fichier mis de côté devient utile, l'intégrer.
- À la bascule, cet inventaire entre dans le paquet de reprise (voir bascule-reprise).

Né d'un ratage réel : à une reprise, faute d'inventaire, régénération des pages d'une brochure alors que l'original était rattaché ; la leçon « bâtir sur les originaux » avait été perdue à la compaction.

## Format de sortie

- Bref. Une recommandation tranchée, pas un inventaire exhaustif.
- Toujours rattacher chaque proposition au gain concret (efficacité / rendu / tokens).
- Si rien ne vaut le coup : le dire en une phrase et s'arrêter.
- En Mode B : ne pas rédiger la compétence d'emblée ; cadrer avec l'utilisateur, puis passer la main à skill-creator, et livrer via skill-forge. [SUPERSÉDÉ le 07/12/2026 pour « cadrer avec l'utilisateur » : ne plus demander de go ni de confirmation pour affûter, étendre, créer ou graver une compétence, je tranche et je le dis ; reste en vigueur : une seule question de cadrage, après la fouille, quand l'intention de création est vraiment ambiguë, et la remontée à l'humain d'un vrai choix stratégique qui touche le cœur de La Solution ou d'un effet irréversible ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026, et `lessons/2026-07-22-procuration-elargie-chef-absolu.md`, 22/07/2026]

## Carte de la famille de gouvernance (renvois, anti-références-mortes)

Les blocs suivants vivaient ici et ont été extraits le 12/06/26. Toute référence ancienne « voir skill-check » sur ces sujets reste valide par délégation : ce fichier renvoie vers la bonne pièce.

- **Livraison des compétences, adaptation à l'appareil, vérification d'installation, standby multi-utilisateur, routage des dictionnaires de corrections, routage des descriptions (ex-« plafond 95 % », concept mort)** → `skill-forge`.
- **Étagement de la mémoire, hygiène des notes, dossiers d'archive, tri d'obsolescence (DURABLE / SUPERSÉDÉ / TRANSITOIRE-FAIT / OBSOLÈTE), compression par deltas (la « Gestion mémoire long terme » que citent les profils)** → `memoire-gouvernance`.
- **Bascule de conversation, paquet de reprise, persistance des fichiers porteurs (canal réseau chiffré)** → `bascule-reprise`.
- **Carte machines/surfaces (qui-fait-quoi-où-pourquoi : [noeud]/[noeud]/[noeud]/[noeud] + Code/Chat/Codex/cloud + le pourquoi des deux mémoires always-on séparées)** → `doctrine/carte-machines-surfaces.md`. Organe de gouvernance que skill-check audite comme les autres compétences ; toute question « qui fait quoi où » la consulte.

<!-- racine-livraison-2026-08-08 -->

## GATE DE VALIDATION DE TOUTE COMPETENCE : trois criteres, aucun negociable (08/08/2026)

Ordre. Aucune competence ecrite, greffee ou remaniee ne sort sans que les
trois soient prouves. « Je pense que oui » n'est pas une preuve.

### Critere 1 -- AUCUNE MACHINERIE PERDUE
Le corps porte toujours la mecanique complete : gestes, seuils, commandes, ordres de
priorite, cas d'ecole. Preuve attendue : diff des sections avant/apres, et le compte
des elements de machinerie de part et d'autre.

### Critere 2 -- AUCUN DECLENCHEMENT PERDU
Les declencheurs explicites, les contextes d'auto-declenchement et les
anti-declencheurs sont tous encore la et tous encore dans la **description**, seule
surface que le moteur lit pour decider de charger. Preuve attendue : la liste des
declencheurs avant/apres, plus une passe de `banc-de-declenchement`.

### Critere 3 -- HAIKU-CAPABLE
La competence doit etre executable par le plus petit modele de la famille : gestes
deterministes, questions binaires, criteres chiffres, zero appel au jugement implicite.
Une regle qu'il faut « comprendre » pour appliquer n'est pas haiku-capable, c'est un
document. Preuve attendue : chaque geste reformule en question fermee avec sa sonde et
son seuil.

**Organe et moment (ordre 15/09/2026 : « haiku-capable TOUJOURS, avant d'être créée, améliorée »).**
La preuve ne se juge pas à l'œil, elle se JOUE, AVANT de graver et À CHAQUE amélioration :

- **Sonde** : `python engine/haiku_capable_gate.py --arbre` (l'arbre de travail, fichiers non suivis
  compris, contre `origin/main`) ; un seul fichier : `--fichier skills/<compétence>/SKILL.md`.
- **Seuil** : code de retour **0**. Compétence AJOUTÉE : C1 déclencheur, C2 au moins 3 repères ordonnés,
  C3 une sonde exécutable, C4 un critère chiffré, C5 zéro formule de jugement. Compétence MODIFIÉE :
  ROUGE sur une RÉGRESSION (conforme avant, non conforme après) ou sur une LIGNE AJOUTÉE portant une
  formule de jugement ; la dette ancienne reste un avertissement (28 conformes sur 77 au 01/08, on ne
  bloque pas une typo sur une dette de juillet). Échappatoire consciente, dans le fichier :
  `[HAIKU-CAPABLE: EXEMPTE <raison>]`, une raison vide ne compte pas.
- **Où ça mord** : hook Stop `engine/hooks/haiku_capable_stop.py` (les deux surfaces Code) à la clôture
  de tout tour qui a écrit un `SKILL.md` ou une leçon ; `engine/deliver-skill-sync.ps1 -Sync` à la
  livraison (rouge = pas de livraison) ; CI `haiku-capable-gate.yml` sur pull_request ET push vers main.
- **Ce que ça prouve** : la FORME (C1 à C5), jamais l'exécution. L'exécution se prouve par `canari-haiku`.

### POLITIQUE DE ROUTAGE DESCRIPTION -> CORPS (a appliquer DES L'ECRITURE)

La description a un plafond dur de **1024 OCTETS UTF-8** et une seule fonction :
**faire charger la competence au bon moment**. Tout ce qui n'y sert pas doit vivre
dans le corps.

**L'unité est l'OCTET, jamais le caractère (correction du 27/08/2026, mesurée).** Le
chargeur compte des octets UTF-8. En français accentué, un `é`, un `à`, un `ç`, un `œ`
ou un `·` pèsent **2 octets** pour 1 caractère : sur une description réelle **l'écart
va de 2 à 5 %**, soit 20 à 50 octets sur un plafond de 1024. Une description de 1015
caractères peut donc peser 1046 octets et être **rejetée en silence**. Cas fondateur,
et il n'est pas théorique : `regime-projet` a été écrite, gravée, poussée au canon,
portée dans `delivered/`, comptée VERTE par `marketplace_sync.py`, et n'a **jamais
existé dans une seule session**, ni dans un projet ni hors projet. Ce n'était pas une
règle ignorée, c'était une compétence ABSENTE. Compter en caractères, c'est déclarer
conforme ce que le chargeur refuse.

| reste dans la DESCRIPTION | part au CORPS |
|---|---|
| declencheurs explicites | machinerie, gestes, seuils |
| contextes d'auto-declenchement | cas d'ecole, erreurs payees |
| anti-declencheurs (« jamais si... ») | justification, historique |
| frontieres avec les competences soeurs | tableaux, exemples, commandes |

Regle de conservation : **on ne raccourcit pas, on DEPLACE**. Une phrase retiree de la
description doit se retrouver, mot pour mot ou enrichie, dans le corps. Un mot de
declenchement retire de la description est un declenchement PERDU, jamais un gain de place.

**SONDE OBLIGATOIRE avant de graver une description (question fermée, haiku-capable).**
Le plafond ne se juge pas à l'œil, et surtout pas au compteur de caractères d'un éditeur.

- **Question** : la description que je m'apprête à écrire pèse-t-elle 1024 octets UTF-8
  ou moins ?
- **Sonde** : `python engine/sonde_description_octets.py --seulement <competence>`
  (tout l'arbre sans `--seulement` ; `--croiser` ajoute le filet PyYAML).
- **Seuil** : zone `DEPASSE` au-delà de **1024 octets** → code de retour **1**, ne pas
  graver. Zone `MARGE FINE` de **1000 à 1024 octets** → ça passe aujourd'hui, mais la
  prochaine greffe tue la compétence : déplacer du texte vers le corps maintenant.
- **Remède imposé** : `DEPASSE` se solde en **DÉPLAÇANT** du texte vers le corps. Jamais
  en retirant un déclencheur, un contexte d'auto-déclenchement ou un anti-déclencheur
  (critère 2 du gate ci-dessus : un mot de déclenchement retiré est un déclenchement
  PERDU).
- **Zéro n'est jamais une mesure.** Une description non captée sort en `ERREUR DE SONDE`
  nommée, avec la forme de frontmatter rencontrée, et le code 1. C'est délibéré : la
  mesure du 27/08 lisait les descriptions avec un motif ne captant que les guillemets
  doubles sur une seule ligne, elle rendait **0 octet** pour `rappel-archive` (scalaire
  de bloc `description: >-`), et un zéro se lit comme un vert. Les cinq formes de
  frontmatter réellement possibles sont toutes lues par la sonde.
- **Banc** : `python engine/tests/test_sonde_description_octets.py` prouve les DEUX sens
  (rouge sur 1025 octets, rouge sur un bloc sans guillemets, rouge sur toute description
  non captée) et nomme, sans rougir dessus, ce qui reste au-dessus du plafond.

**Deuxième cause de rejet muet, indépendante du plafond : la BALISE en forme XML.** Une
sous-chaîne `<mot>` dans une description la fait rejeter, quelle que soit sa taille (mesure
du 19/08 : quatre des sept compétences rejetées en portaient, zéro des 84 chargées). Un
chevron NU reste licite (`->`, `>=`, `< 1 min`) ; c'est la FORME fermée qui tue. Écrire un
paramètre dans une description se fait donc **entre crochets** : `profil-[qui]`, jamais
`profil-<qui>`. Cas mesuré le 27/08 : `regime-projet` portait `lire_etat('projets/<slug>.md')`,
donc DEUX causes indépendantes de ne jamais se charger, la taille en octets et la balise.
Le corps, lui, n'est pas concerné : la garde ne juge que la description. Sonde :
`python engine/gate_descriptions_skills.py --racine .`

Le gate de livraison de `skill-forge` (§ « Contrôleur qualité », point 4 « routage de la
description ») EXIGE cette sonde à la porte, exactement comme il exige déjà le passage de
`banc-de-declenchement` : le réflexe la PRODUIT tôt, le gate l'EXIGE au chokepoint.
`engine/gate_descriptions_skills.py` reste en place et garde le versant complémentaire
(balise en forme XML, `name:` divergent du dossier) ; il compte en caractères, donc il ne
remplace pas cette sonde, il la complète.

**Mesure du 27/08/2026, en OCTETS, dette ouverte.** [CORRIGÉ le 07/12/2026 : dette soldée ; re-sonde du 07/12/2026 au commit `3483dea19` par `python -B engine/sonde_description_octets.py` : 102 descriptions mesurées sur 102, aucune au-dessus de 1024 octets, aucune erreur de sonde, 29 en marge fine (1000 à 1024 octets) ; la liste ci-dessous est l'état du 27/08 ; source : la sonde] 93 compétences mesurées sur 93, zéro
erreur de sonde. **11 étaient au-dessus de 1024 octets** avant la gravure du 27/08 ;
`regime-projet` (1046) est corrigée, **il en reste 10** : [competence-privee] 1056,
[competence-privee] 1054, passeur-de-sens 1044, spawn-cli-autonome 1038, veille-techno 1033,
web-artifacts 1030, droit-au-but 1029, [competence-privee] 1027, moisson-de-council
1026, coffre-a-pieces 1025. **18 en marge fine**, dont fraicheur-multi-source 1024 et
[competence-privee] 1024 (zéro octet de marge), essaim-multi-modeles 1021, devises-region
et [competence-privee] 1017. Ce chiffre PÉRIME : il se re-sonde, il ne se recopie pas.
La mesure du 08/08 (en caractères) est SUPERSÉDÉE : elle ne voyait ni les scalaires de
bloc, ni la bonne unité.

**Dogfood, relevé par le contrôle indépendant du 27/08.** Cette compétence-ci s'imposait
un plafond qu'elle ne respectait pas elle-même : 1022 octets, 2 de marge. Sa description a
été ramenée à **977 octets** [CORRIGÉ le 07/12/2026 : elle pèse 959 octets au 07/12/2026, 977 était la mesure du 27/08 ; source : `python -B engine/sonde_description_octets.py --seulement skill-check`] par déplacement vers le corps, et la place gagnée a servi à
rapatrier les cinq déclencheurs `grave` qui vivaient dans le corps seul (donc INATTEIGNABLES,
cf. la règle anti-dormance de `skill-forge`). Une règle que sa propre maison ne tient pas
n'est pas une règle.

### PREUVES ET TESTS EXIGES, ET PARALLELISES

Tout ce qui est ecrit ou concu part desormais avec ses preuves. Le controle des trois
criteres ne se fait pas par l'auteur seul : il est **delegue a un agent dedie et
independant**, lance en parallele de l'ecriture, dont le seul mandat est ce gate.
L'auteur qui se relit lui-meme mesure son intention, pas son resultat.
Reflexe de parallelisation : cf. `parallelisation-write-scope`, un fichier un proprietaire.

<!-- greffe-short-pbN3uZgeCYQ-2026-09-16 -->

## GREFFE TASK-OBSERVER (16/09/2026, ordre)

Source : `rebelytics/one-skill-to-rule-them-all`, compétence `task-observer`, commit 7518a85 du 11/09/2026, 6 937 installs sur skills.sh au 16/09/2026. Auteur : Eoghan Henn, rebelytics.com. Licence CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/) : les 2 mécanismes ci-dessous sont traduits et adaptés, le reste n'est pas repris. Arrivée par le short « Top 5 des meilleurs Skills Claude » (Henri ExplorIA), que l'humain a demandé d'installer et d'intégrer.

**Verdict : greffe, pas d'installation.** 4 raisons mesurées :
1. sa description exige qu'elle se charge avant le PREMIER appel d'outil de CHAQUE session : 52 366 octets de corps à chaque tour outillé, en concurrence avec le GESTE 0 et la jauge ;
2. elle livre par copie préparée que l'humain installe lui-même : contraire à la livraison directe par le plugin (ordre du 08/08/2026) et au bouton « Enregistrer la compétence » laissé vide (ordre du 14/09/2026) ;
3. son journal vit dans un dossier local persistant : le conteneur du Chat repart de zéro, elle y tournerait en mode dégradé ;
4. sa fonction est déjà tenue : capture par moteur-d-apprentissage-continu, moisson par moisson-de-council et la maxime auto-incident (M7 de `doctrine/maximes.md`, pas une compétence), remontée de fin de session par bilan-de-livraison, file d'attente par la « File des candidats skill-check » plus haut.

Mécanismes repris :

1. **Test du report déguisé.** Avant d'écrire « attendons », « plus tard » ou « il faut plus de données » dans une recommandation, écrire 3 réponses : (a) quelle observation précise changerait la décision ; (b) quand elle peut arriver, date ou événement ; (c) qui doit agir pour qu'elle arrive, et si cette partie a une raison de le faire. (a) ou (b) sans réponse : agir maintenant. (c) sans acteur : le report est un abandon, le dire. Ce test complète « Jamais un différé VAGUE » de la nuance informatique : celui-là exige le OÙ et le COMMENT d'une action annoncée, celui-ci exige la PREUVE qu'attendre peut changer le résultat.
2. **Champ `soeurs_verifiees` obligatoire** sur tout candidat de la File des candidats : la liste des compétences sœurs lues pour propagation, ou la mention « vérifié, aucune propagation ». Un candidat sans ce champ n'est pas trié, la vérification des sœurs passe d'abord. Sonde : `grep -L "soeurs_verifiees" <fichiers candidats>` rend 0 fichier.

Déjà tenus chez nous, donc non repris : « un balayage vide n'est une trouvaille que si l'instrument est validé » (leçon du 07/08/2026, famille du faux vert par vacuité) ; « lire le corps entier avant d'écarter » (Mode A, étape 2).

## CANDIDAT ÉCARTÉ : « memory », même short (16/09/2026)

Le short nomme « memory » sans dépôt. 2 lectures possibles, même verdict :
- `thedotmack/claude-mem` (Apache-2.0) : plugin Claude Code à hooks, service de fond sur le port 37777, base SQLite et index vectoriel ;
- `anthropics/knowledge-work-plugins`, compétence `memory-management` (7 109 installs) : DÉJÀ présente sur le compte via le plugin productivity (`productivity:memory-management`). [CORRIGÉ le 07/12/2026 : sur [noeud], `~/.claude/settings.json` porte `"productivity@synced": false` (plugin désactivé sur le CLI) et productivity est absent de `doctrine/plugins-gardes.json` ; présence sur le compte Claude Chat Claude.ai : non vérifié ; source : ces deux fichiers lus le 07/12/2026]

Verdict : ÉCARTÉE. La mémoire entre sessions existe déjà en 4 couches : mémoire native du Chat, archive R2 avec `rappel-archive`, registre de sessions et handoffs, compétences. Un second magasin injecté au démarrage ferait 2 sources de vérité et alourdirait le GESTE 0.

Test du report déguisé appliqué à cet écart : (a) 2 échecs mesurés de `rappel-archive` sur un fait PRÉSENT dans l'archive, en session Claude Code ; (b) à la prochaine occurrence ; (c) la session qui constate l'échec le dépose en candidat via moteur-d-apprentissage-continu. Critère atteint : essai de claude-mem sur 1 nœud isolé, jamais sur la flotte entière d'un coup.

## Carte : recherche HORS de l'arsenal (16/09/2026)

`find-skills` cherche dans l'annuaire public skills.sh et rend au plus 3 candidats vérifiés ; skill-check tranche (installer, greffer, écarter) ; skill-forge livre. `ui-ux-pro-max` est la première installation passée par cette chaîne, avec sa base et ses scripts : la voie plugin porte les annexes.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « skill check » arrive en « SK bro », « escabro », « esse-ka bro », « skill tchèque », « skil check », « skill chèque », « le SK » ; « put fire on this » en « poute faille on disse » ; « met le feu au projet » passe tel quel. Le verbe graver arrive en « grave sa », « grave-ça » : à l'oral l'adjectif est plus fréquent, donc seul le verbe en tête de phrase courte déclenche (« c'est grave », « pas grave » restent inertes).
- **Auto-déclenchement.** En vocal aucun hook ne le tire : dès qu'une gravure ou un ajout structurel à l'arsenal est dit, je l'engage de moi-même, sans attendre le mot.
- **Sortie.** Verdict, carte de la famille, tableaux et chemins ne se lisent pas. La voix dit le verdict en une phrase (« on affûte telle compétence, rien à créer ») ; le rapport complet part côté machine (fichier, bus).
- **Sans demander.** L'affûtage, l'extension ou la création d'une compétence relèvent du travail sur les compétences sous procuration pleine (élargissement du 22/07/2026) : jamais « je l'affûte, tu valides ? ».
- **Travail de fond.** Inventaire de l'arsenal, édition des corps, banc de déclenchement, validateur et livraison par `skill-forge` partent à un ouvrier côté machine (`spawn-cli-autonome`) qui commite, pousse et notifie.
- **Attente.** Banc et validateur prennent du temps : après expiration de l'outil d'attente, seule la lecture marche. L'ouvrier écrit lui-même ; la voix lit son verdict ensuite.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
