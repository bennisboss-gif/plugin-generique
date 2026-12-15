---
name: fraicheur-multi-source
portee: ouverte
description: "Fraîcheur multi-source : foyer mince et souverain de la doctrine anti-péremption. Principe : jamais travailler sur ni livrer depuis une info périmée qu'un fil parallèle a pu rafraîchir. QUATRE sources à enforcement distribué : (i) info/état live → cascade M1+M2 ; (ii) porteurs persistés → redondance-multi-canal exigence Fraîcheur ; (iii) dérivé/inventaire → Contrôleur de skill-forge ; (iv) fait externe mesuré une fois → re-mesure à l'usage. CŒUR = critère de proportionnalité : ne BLOQUE que si un dérivé périmé va nourrir une ACTION, sinon SIGNALE et avance. S'AUTO-DÉCLENCHE quand on s'appuie sur une info qu'un fil parallèle a pu mettre à jour (versions, états, pointeurs, docs/playbooks datés), ou à toute persistance/livraison touchant un dérivé. DÉCLENCHEURS EXPLICITES : 'fraîcheur multi-source', 'vérifie la fraîcheur', 'réflexe anti-péremption'. Compose, ne double pas : redondance-multi-canal, memoire-gouvernance, skill-check. Jamais noyé dans un copier-coller."
---

# Fraîcheur multi-source

Texte retiré : `historique.md` (bloc 1, ancienne description qui comptait TROIS sources), à ouvrir seulement pour retracer l'histoire de la compétence, jamais pour l'appliquer.

Foyer mince et souverain de la doctrine anti-péremption. Factorisé le 21/06/26 pour que le réflexe staleness ait enfin une maison qui l'IMPOSE, au lieu de vivre éclaté en mentions (cascade M1, redondance, audits). Né du lot F (l'humain 20/06 : « ne pas travailler sur une info périmée qu'un fil parallèle a mise à jour », cas vécu = version courante de la Lignée).

Ce foyer ne DÉTECTE rien tout seul et ne RÉIMPLÉMENTE aucun enforcement : il pose la racine de doctrine + le critère de proportionnalité que les trois points d'enforcement distribués tiennent. Verdict du council (10 conseillers, 21/06) : **maison mince + enforcement distribué**, jamais un moteur central de plus.

## Principe souverain

Jamais travailler SUR, ni livrer DEPUIS, une information périmée qu'un fil parallèle a pu rafraîchir. Sur un compte partagé où plusieurs fils tournent en parallèle, l'info la plus récente fait autorité et le flag mémoire RETARDE toujours (filet, jamais primaire).

## Les quatre sources de péremption

Quatre sources orthogonales, qui mordent à des MOMENTS différents et dans des FOYERS différents. Le foyer ne fait que les cartographier ; chaque enforcement vit dans sa maison.

**Lire les classes (i) à (iii) en gardant leur point commun en tête : toutes supposent un ÉCRIVAIN** (un fil concurrent, un porteur qui expire, une source dont un dérivé s'écarte). La classe (iv) est là précisément parce que ce présupposé, jamais énoncé, rendait une famille entière de faits invisible à ce foyer.

1. **Info / état live (classe i)**, un fait vivant ou une note de suivi sur lesquels je m'appuie sont dépassés. Mord à la REPRISE. Enforcement : la **cascade M1+M2** (conv la plus récente = autorité). [SUPERSÉDÉ le 10/08/2026 pour l'outil : cette conv se lit par La Solution d'abord (GARDE ANTI-RÉCURSION, plus bas ; `bascule-reprise`, « Ordre des sources ») ; le principe « le plus récent fait autorité » RESTE] Deux gardes concrètes héritées de cas réels :
   - (a) CROISER `recent_chats` (par date) ET `conversation_search` (par sujet) : le listing par date attrape ce que le topic-search rate (finding 20/06 : `conversation_search` a renvoyé du ≤ v0.7 là où `recent_chats` surfaçait la v0.10). [SUPERSÉDÉ le 10/08/2026 pour l'ordre : archives La Solution d'abord, TOUJOURS (`chercher_archive`, `rappel-archive`) ; ces deux outils de la plateforme en tout dernier recours (GARDE ANTI-RÉCURSION, plus bas). Ce qui RESTE du finding : quand on en arrive à eux, croiser le listing par date ET la recherche par sujet]
   - (b) RÉCONCILIER les notes de suivi contre la réalité DISQUE à la reprise (miss 21/06 : `image-fidele` flaggé « absent » alors qu'il était sur disque depuis 24 h).
   - (c) INTÉGRITÉ d'une note (garde de taille, 22/06) : une note GROSSE peut être SILENCIEUSEMENT TRONQUÉE par un replace monobloc (détail et règle : `memoire-gouvernance` § Éditer la mémoire et les compétences sans casse). Le contenu d'une note surdimensionnée n'est donc pas fiable tant qu'il n'a pas été RELU après écriture : ne pas s'appuyer dessus pour une ACTION sans cette vérif (critère de proportionnalité ci-dessous).
   - (d) DOC / PLAYBOOK / DÉCISION daté et ACTIONNABLE (garde née d'un cas réel, 12/07/26) : avant d'AGIR sur, et surtout de DÉLÉGUER (lancer un agent/worker à partir de), un document PRESCRIPTIF daté (playbook, procédure, décision consignée, bootstrap), CROISER sa prémisse contre l'ÉTAT COURANT : la tâche qu'il prescrit n'a-t-elle pas DÉJÀ été faite (par l'humain, par un fil parallèle) ou rendue CADUQUE (le problème qu'il traite est-il encore ouvert) ? Un doc n'a pas besoin d'être FAUX pour être périmé : il suffit que la réalité l'ait dépassé. Cas fondateur : re-lancement d'un agent Opus sur le playbook de de-strike « FABLE » (`bootstrap-code/FABLE-destrike-securite-memoire.md`, daté 03/07/26) alors que la rotation des clés avait été faite entretemps ET que l'humain avait déjà tout blanchi lui-même, boucle stale, travail redondant, agent lancé pour rien (stoppé). Frontière (zéro doublon) : `memoire-gouvernance` MARQUE le doc SUPERSÉDÉ (cycle de vie, tri d'obsolescence) ; ce foyer ARBITRE au point d'action « sa prémisse tient-elle encore ? ». Réflexe couplé : un playbook dépassé qu'on vient de repérer se fait ESTAMPILLER SUPERSÉDÉ en tête (le signal le plus rapide pour qu'aucune future session n'y retombe).
   - (e) **UNE PRESCRIPTION A UN ÉMETTEUR, ET IL EST PEUT-ÊTRE ENCORE VIVANT** (greffe du 26/08/2026, mesurée). Le (d) traite le doc daté comme un objet MORT qu'il suffit d'estampiller. Cas réel : une mission routée par le bus le 02/08 récitait, mot pour mot, le message d'aide affiché à CHAQUE `SessionStart` par `engine/fetch_override.py` ; ce message prescrivait « reconstruire le marketplace à la main puis pousser », geste devenu NUISIBLE le 03/08 au soir (un push direct ne déclenche aucune synchronisation vers claude.ai ET consomme le diff, donc plus aucune pull request ne pourra porter ce contenu). La consigne exécutée 24 jours plus tard n'était pas l'opinion d'un tiers, c'était l'ÉCHO d'un organe qui la refabriquait à chaque démarrage, sur chaque nœud. **TELL, gratuit : la consigne reçue ressemble à un message d'aide, une sortie de sonde ou un encadré d'état. Geste : `grep` son verbatim dans le dépôt pour trouver l'ÉMETTEUR, et le réparer DANS LE MÊME TOUR.** Refuser la mission, même en la motivant, ne coupe pas la source : le prochain exécutant la recevra identique. Réparer aussi les porteurs qui CITENT la prescription en la créditant (états, mémoires, handoffs) : une prescription périmée survit dans ce qui raconte sa réparation.
   - (f) **UN CRITÈRE DE RÉPARATION NE COUVRE QUE LE MODE DE PANNE QUI L'A MOTIVÉE** (même cas). Ce bloc avait DÉJÀ été réparé le 01/08, sous le critère « un organe qui suggère un geste doit suggérer un geste QUI EXISTE ». Il a re-pourri d'une AUTRE façon, et la seconde forme était PIRE : elle prescrivait un geste qui existe mais qui empoisonne. Une ligne réparée n'est pas une ligne immunisée. En réparant, écrire à côté le CRITÈRE utilisé, pour que le suivant sache sur quel mode de panne le contrôle est aveugle.

2. **Porteurs persistés (classe ii)**, un binaire, une clé, un pointeur, une base R, un état de travail sont périmés ou expirés. Mord à la PERSISTANCE. Enforcement : `redondance-multi-canal`, **exigence « Fraîcheur »** (rafraîchir les porteurs chauds à chaque bascule, tenir le compte de ce qui retarde, détecter un lien mort et le remplacer). Le foyer ne fait que pointer : la survie des porteurs vit là-bas, pas ici.

3. **Dérivé / inventaire (classe iii)**, un artefact dérivé dérive de sa source : son inventaire interne ne s'accorde plus avec lui-même. Cas réel : l'inventaire de synthèse de `data.py` désync des fiches (bascule-reprise affiché v0.12 vs fiche v0.13). Mord à la LIVRAISON. Enforcement : le **Contrôleur qualité de `skill-forge`** (point dédié classe iii).

4. **Fait mesuré UNE FOIS sur un système EXTERNE (classe iv)** : un canal, un service, un port, un point d'accès, un jeton, une machine distante, un endpoint tiers. Mord à l'USAGE (au moment où je m'appuie dessus, ou où je le DIS à quelqu'un). **Cette classe n'a NI écrivain, NI porteur, NI source dont elle dérive : elle périme toute seule, parce que le monde bouge sans prévenir personne.** C'est exactement ce qui la rendait invisible aux trois autres, toutes bâties sur l'idée qu'un défaut de fraîcheur a un auteur.

   Cas fondateur (04/08/26, mesuré) : une note affirmait en tête de l'index, lu à CHAQUE session, « canal ntfy CÂBLÉ mais MUET : il ne me lit PAS ». Sonde directe du topic : HTTP 200, **24 messages livrés sur les 12 h précédentes**. Fausse depuis trois jours, et elle avait changé ma conduite. Enforcement, en trois gestes :

   - (a) **Un fait externe s'écrit AVEC SA SONDE**, exécutable en une commande, et avec la date de la mesure. Pas de sonde nommée, alors ce n'est pas un fait, c'est un souvenir, et il ne fonde aucune affirmation ni aucune inaction. Corollaire dur : **une condition de chute que personne n'est chargé d'exécuter ne fait pas tomber le fait**, elle lui donne l'apparence de la rigueur tout en le figeant (la note portait « ce bloc tombe le jour où un envoi RÉEL rend 0 » ; personne n'était nommé pour faire cet envoi). Cf. `lessons/2026-08-04-un-blocage-ne-produit-aucune-preuve-de-sa-levee.md`.
   - (b) **L'ÉCHEC SE QUALIFIE PAR LE CLIENT QUI L'A SUBI, JAMAIS PAR [noeud] DESTINATION.** Avant d'écrire qu'un canal, un service ou une machine est mort, le sonder par un **SECOND chemin indépendant** (autre client, autre pile TLS, autre machine, autre réseau). Dans le cas fondateur, les 210 échecs étaient réels mais concernaient **Python/OpenSSL** (qui refuse la CA d'Avast) ; `curl.exe`, via **schannel** donc le magasin de l'OS, passait sans broncher. Une requête curl suffisait à renverser le verdict.
   - (c) **TELL de rédaction, à traiter comme un signal, pas comme un style :** « il ne me lit pas », « c'est mort », « c'est bloqué », « HS ». Une formule qui tient en trois mots là où la mesure en demandait vingt a presque toujours **mangé le sujet en route**. Le raccourci n'est pas un accident : il est plus court, plus frappant et plus mémorable que la vérité, donc il se recopie mieux et remonte en tête d'index. Rencontrer ce tell dans une note, c'est l'occasion de re-sonder, pas de citer.

   Proportionnalité (identique aux autres classes) : on ne BLOQUE pas sur la présence d'un fait externe daté, on le **re-mesure au point d'action**, et en particulier avant de le rapporter à l'humain.

## Critère de proportionnalité (le cœur)

Un défaut de fraîcheur ne bloque PAS toujours. La règle souveraine, partagée par les trois foyers :

> Ne BLOQUER que si le dérivé périmé va NOURRIR UNE ACTION (une livraison, une décision, une propagation d'état). Sinon, SIGNALER (au flush, à la file, à la reprise) et AVANCER.

Sur-bloquer jammerait le système : la désync `data.py` existe en ce moment même et n'empêche aucune livraison qui ne touche pas l'entrée fautive. Le critère gouverne la RÉPONSE une fois le périmé détecté ; la DÉTECTION, elle, est l'affaire des trois points d'enforcement, pas du foyer.

## Le récent prime, le périmé est écarté d'une action (greffe : versant usage de l'horodatage-timeline, src Claude-Mem bKpRlBV6Qbs)

Versant ENFORCEMENT de l'horodatage des souvenirs dérivés ; sa STRUCTURE (timestamp, contexte temporel, marquage de dépréciation sur le souvenir) vit dans `memoire-gouvernance` (§ Horodatage et dépréciation par timeline). Ce foyer en porte la RÈGLE D'USAGE, parce qu'elle prolonge exactement le Principe souverain (« l'info la plus récente fait autorité ») et le Critère de proportionnalité ci-dessus :

- **Le récent PRIME.** Entre deux souvenirs concurrents sur le même fait, l'horodaté le plus récent fait foi. C'est la cascade M1+M2 (classe i) rendue tranchante : non seulement « la conv la plus récente est autorité » [SUPERSÉDÉ le 10/08/2026 pour l'outil seulement : elle se lit par La Solution d'abord, GARDE ANTI-RÉCURSION plus bas], mais « le souvenir le plus récemment vrai prime sur le souvenir périmé », l'horodatage fournissant le critère de tri.
- **Le périmé est ÉCARTÉ quand il NOURRIRAIT UNE ACTION** (et SEULEMENT là, par proportionnalité). Un souvenir marqué déprécié n'est pas effacé (memoire-gouvernance le garde daté), mais il est EXCLU de toute action, livraison, décision, propagation, au profit du récent. S'il sert juste à reconstituer l'historique (« quel était l'état avant ? »), il reste lisible et utile. On ne BLOQUE donc pas sur la simple présence d'un souvenir périmé : on l'écarte au point d'action, on le tolère ailleurs. Même garde anti sur-blocage que le reste du foyer.
- **Frontière (zéro doublon).** memoire-gouvernance DATE et MARQUE le souvenir ; ce foyer ARBITRE « lequel prime / lequel est écarté » au moment d'agir. Un pointeur croisé entre les deux, jamais une copie de la règle.

## Compose, ne double pas

- `redondance-multi-canal` POSSÈDE l'enforcement classe ii (exigence Fraîcheur) : le foyer le cite, la doctrine racine vit ici. Le mot « fraîcheur » est commun aux deux, la frontière ne l'est pas : ici la doctrine transverse aux 3 classes, là-bas l'enforcement porteur d'UNE classe.
- `memoire-gouvernance` POSSÈDE le cycle de vie (tri DURABLE / SUPERSÉDÉ / TRANSITOIRE-FAIT / OBSOLÈTE) : « cet item est-il obsolète ? » est sa question. Ici c'est « ces deux vues du même vrai s'accordent-elles ? » (cohérence/fraîcheur). Un SUPERSÉDÉ est à elle ; un inventaire-vs-fiche est classe iii.
- Un futur **aiguilleur de surface** (encore à concevoir, en quarantaine) ROUTERA une requête vers la bonne surface fraîche (web / disque / mémoire / council). Lui ROUTE, ce foyer DÉTECTE le périmé et déclenche le rafraîchissement. Deux fonctions, deux maisons ; il reste parqué, NON absorbé. [CORRIGÉ le 07/12/2026 : une compétence voisine existe, `aiguilleur-execution` (`skills/aiguilleur-execution/SKILL.md`), qui recommande la surface, la forme et le nœud d'exécution d'un travail ; son périmètre (Code, Cowork, agents, chat) n'est pas celui écrit ici (web, disque, mémoire, council) : rapprochement plausible, pas établi, la frontière « lui route, ce foyer détecte » tient dans les deux cas]
- `skill-check` audite à la demande ; ce foyer est un réflexe (auto). Aucun chevauchement.

## Déclenchement

S'auto-déclenche, via le chef d'orchestre, dès qu'on s'appuie sur une info qu'un fil parallèle a pu mettre à jour (versions, états, pointeurs), et à toute persistance ou livraison touchant un dérivé. Déclencheurs explicites (phrase courte dédiée) : « fraîcheur multi-source », « vérifie la fraîcheur », « réflexe anti-péremption ». Garde anti-copier-coller : inerte si le terme est noyé dans un paste.

## Capteur passif → push sur tag/condition (greffe : src bKpRlBV6Qbs)

Les trois sources ci-dessus [CORRIGÉ le 07/12/2026 : quatre sources, classe (iv) comprise, voir « Les quatre sources de péremption »] décrivent une détection PULL : je vais VÉRIFIER la fraîcheur au moment où je m'appuie sur une info (à la reprise, à la persistance, à la livraison). Cette greffe ajoute le versant PUSH : un **observateur de fond** qui surveille un tag, un pointeur ou une condition et ALERTE quand elle se déclenche, plutôt que d'attendre que quelqu'un demande. Le pull dit « est-ce frais maintenant que j'en ai besoin ? » ; le push dit « ceci vient de changer, signale-le sans qu'on demande ».

- **Modèle de déclenchement = condition, pas horloge.** Le capteur s'arme sur un TAG ou une CONDITION précise (« la version courante de la Lignée a bougé », « ce pointeur pointe désormais ailleurs », « cet état canonique a un nouveau timestamp ») et POUSSE l'alerte au bon canal (la file, le flush, la reprise). Cohérent avec le critère de proportionnalité : il SIGNALE par défaut, il ne BLOQUE que si le périmé qu'il détecte va nourrir une action.
- **Honnêteté de mécanisme (garde dure).** Je n'exécute AUCUN processus en arrière-plan entre deux tours : il n'y a pas de démon qui tourne tout seul. Le « capteur passif » se réalise donc comme un **réflexe armé au checkpoint** (à la reprise / à l'identification, là où la cascade M1+M2 tourne déjà) qui CROISE l'état observé contre le tag mémorisé et pousse l'écart. C'est un push DÉCLENCHÉ par l'événement-checkpoint, pas une surveillance continue, même honnêteté que « je n'écris pas en arrière-plan » de `memoire-gouvernance`. Promettre une veille temps-réel serait mentir sur le mécanisme.
- **Frontière avec `vigie` (partage explicite, voir SIGNAL).** Cette greffe recoupe la moitié sensing de `vigie` (capteur de gaps, sonde « sonder plutôt que supposer »). La frontière retenue : `fraicheur-multi-source` POUSSE sur un écart de FRAÎCHEUR (un fait/pointeur qu'un fil parallèle a bougé) ; `vigie` POUSSE sur un gap de CAPACITÉ (une borne outil/env atteinte ou frôlée) et le route vers le backlog. Mot commun « capteur/sensing », objet distinct. Le partage est tranché côté vigie le 12/12/2026 (section (c), paragraphe « Frontière du PUSH avec fraicheur-multi-source ») : vigie garde le push sur gap de capacité, ici reste le push sur écart de fraîcheur, et une surveillance continue se câble en organe (tâche, veilleur, hook).

## Honnêteté de mécanisme

Foyer de DOCTRINE, mince par conception. Il ne garantit pas la détection : la couverture vient des trois points distribués (cascade M1+M2, redondance exigence Fraîcheur, Contrôleur `skill-forge`). Sa valeur est la racine partagée + le critère de proportionnalité, qui empêche autant le travail-sur-périmé que le sur-blocage. Pré-prod : déclencheurs validés au banc (signal recette), à durcir après mesure par instances fraîches.

## Ancrage chronologique (volet 31/07/26, ordre : « avant-hier soir » inventé)

Cas fondateur : le site public servait une génération du code vieille de quelques HEURES (toutes
les bornes dataient du même jour, prouvables par `git log --date`), et je l'ai annoncée « d'avant-hier
soir », date inventée, extrapolée d'un simple indice d'interface (tel bouton absent) sans lire une
seule source datée. Le défaut n'est pas la relativité de la forme, c'est l'absence de SOURCE.

Règle (extension directe du Principe souverain à l'axe du temps) :

> DATER ou SITUER un fait dans le temps est une assertion de fraîcheur comme une autre. AUCUNE date,
> AUCUNE forme relative (« hier soir », « avant-hier », « la semaine dernière », « il y a N jours »)
> ne sort sans une SOURCE DATÉE LUE au moment de l'écrire : `git log/show --date`, horodatage d'un
> handoff, résultat d'archive. Les indices sont presque toujours dans le PASSÉ : on va les lire.

La boucle de vérification (même condition d'arrêt que la recherche de récence) : chercher multi-angles
(git, handoffs, archive conversationnelle, bus) jusqu'à ce qu'une passe complète ne rende PLUS AUCUN
résultat plus récent ; alors seulement passer en confiance TRÈS HAUTE et affirmer. Si la boucle ne
converge pas : dire « je ne sais pas dater » avec ce qui a été couvert, jamais combler le vide.

Enforcement (Code) : gate `archive_first_gate.py`, branche **L5 DATATION**, forme relative sans preuve
datée lue dans le tour = violation ; acquittement par lecture datée (`git log --date`, archive), par
ancre absolue portée par la ligne, ou marqueur conscient `[DATE-VERIFIEE: <source> -> <date>]`.
Gâchette per-turn : G5 élargie (datation = fait d'histoire). [CORRIGÉ le 07/12/2026 : le texte de G5 ne porte aucune datation (`engine/jauge/jauge-calibration.md` l. 18, FALLBACK `engine/jauge/jauge-enforce.py` l. 77 et 111) ; sur Code, seule la branche L5 DATATION du gate ci-dessus mord sur la datation] Ce foyer porte le RÉFLEXE toutes surfaces.

## Clause « carte avant le terrain » (refonte 10/08/2026, ordre, ADDITIVE)

Racine mesurée (chasse au logo [societe], 10/08/2026) : le savoir était GRAVÉ (corps de compétence monté côté claude.ai + note mémoire) et la session a sondé le MONDE avant de lire la CARTE : une quinzaine d'appels pour re-dériver une recette déjà écrite (canal binaire, filet sha256, hébergeur tiers). Défaut d'ORDRE DE CONSULTATION, pas défaut des compétences de recherche.

RÈGLE (additive, ne remplace rien) : avant toute manipulation d'un objet couvert par une compétence dédiée, lire son corps COURANT. Deux temps, déterministes (haiku-capable) :
1. corps monté (côté claude.ai : le PREMIER montage présent, `/mnt/skills/...` puis `~/.claude/plugins/synced/<id>/la-solution-chat/skills/<nom>/` ; un montage absent ne prouve PAS une compétence absente, sonder l'autre avant de conclure ; côté CLI : skills/ du dépôt ; hors du dépôt, la source primaire est le plugin, `~/.claude/plugins/cache/la-solution/la-solution-claude-code/*/skills/<nom>/SKILL.md`, jamais `~/.claude/skills`, copie perso retirée le 02/08, fossile divergent, `bootstrap-code/CLAUDE-md-global-cli.md` l. 11), coût quasi nul ;
2. si l'action dépend d'un détail qui a pu bouger, corroborer contre origin/main (git cat-file), car le mont sert du CACHÉ pour les mises à jour (modèle vigie) : une installation neuve se voit, une mise à jour d'un corps existant peut être servie périmée.

SONDE STANDARD de staleness du mont : sha256(corps monté) vs sha256(blob origin/main) ; divergence = mont périmé, la vérité est le dépôt.

PROPORTIONNALITÉ inchangée : on ne BLOQUE que si le dérivé périmé nourrit une ACTION ; sinon lire, signaler, avancer.

GARDE ANTI-RÉCURSION (ordre 10/08/2026) : cette clause améliore l'ordre de consultation et ne dégrade JAMAIS la hiérarchie des recherches : archives La Solution (rappel-archive, chercher_archive) d'abord, TOUJOURS ; conversation_search et recent_chats claude.ai = tout dernier recours, inchangé. Une exception vécue ne devient jamais une règle qui corrompt le nominal : toute leçon s'ajoute en clause ADDITIVE, testée au banc, jamais en remplacement du cœur.

## Rejouer une décision différée, c'est la RÉÉVALUER (12/08/2026)

Une décision tranchée porte l'état du monde de l'instant où elle a été tranchée. La rejouer plus
tard n'est jamais l'exécuter. Avant tout geste sur un ordre littéral qui a dormi :

1. re-mesurer les prémisses qu'il supposait ;
2. séparer le BUT qu'il vise du MOYEN qu'il nomme - **c'est le moyen qui périme**, parce que son coût
   ne dépend pas de l'état de départ mais de tout ce qui a été CONSTRUIT depuis ;
3. chercher la voie ADDITIVE qui atteint le même but sans défaire l'existant.

Un ordre verbatim endormi ne vaut jamais permission de détruire l'état actuel. S'il n'existe aucune
voie additive, le coût NOUVEAU se rend à celui qui a tranché, avant d'agir et pas après.
*Mesure* : « réparer en réécrivant l'historique », tranché le 09/08, rejoué le 11/08 après +87
commits et une resynchronisation de flotte - même but atteint par `git notes`, zéro sha changé.
*Déclencheur* : « rejoue », « applique cette réponse et poursuis », « on reprend la décision de
<date> », et tout ordre verbatim qu'on s'apprête à exécuter à la lettre après plus de quelques heures.

## Le seuil est devenu MÉCANIQUE (ordre 22/08/2026)

Ce foyer avait été écrit trois fois et n'avait jamais mordu, parce qu'un texte ne mesure rien. Il est
désormais porté par un organe : `engine/hooks/session-hook.py garde`, branché sur `UserPromptSubmit` (l'événement
qui tire AVANT le geste) et sur `SessionStart`. Ne réécrivez pas ce paragraphe une quatrième fois ;
si la garde rate un cas, c'est le **banc** qu'on ouvre (`engine/hooks/banc_garde_ecart_reprise.py`, 33 cas, dont 9 prouvés rouges sur le code d'avant). [CORRIGÉ le 07/12/2026 : le banc a grandi, mesure du jour `python engine/hooks/banc_garde_ecart_reprise.py` : « 57 vert(s), 0 rouge(s) | 15/15 cas prouves rouges sur le code d'avant »]

**Ce que l'organe mesure**, en prenant le canal le PLUS ANCIEN, jamais le premier trouvé :
l'âge du dernier échange du fil, l'âge du dernier signe au registre, et l'âge du fichier cité par une
consigne collée. Ce troisième canal est celui qui manquait : le 22/08, le registre disait « dernier
signe il y a 15 min », donc frais, pendant que la consigne collée datait de **213,7 h** et envoyait
surveiller un workflow terminé neuf jours plus tôt et relever un verdict « après 13h00 » d'un jour
révolu. Un canal frais ne disculpe jamais les autres. Ce troisième canal ne lit que le texte de
l'HUMAIN et ne date qu'un contenu (27/09) : une notification de fin de tâche, que l'app pousse dans le
canal « user », citait `claude.exe` et portait « on reprend » dans son résultat, et la garde a crié
44,6 h sur un fil vivant de quelques minutes. Les blocs injectés par l'app sont retirés avant la sonde,
et un binaire ou un fichier de logiciel installé ne témoigne jamais : son mtime date une installation.

**Paliers**, mesurés sur 300 écarts consécutifs de ce nœud (< 6 h : 84,7 % | 6-24 h : 12,7 % |
24 h-7 j : 2,7 %), donc la garde mord sur une reprise sur sept : 6 h → passe CIBLÉE (bus et signaux,
git local ET distant, tâches live, registre) ; 24 h → passe COMPLÈTE (+ archive à rebours,
transcripts, artefacts datés) ; 7 j → la consigne reçue est présumée PÉRIMÉE et se reformule avant
exécution. **Critère d'arrêt : ZÉRO NOUVEAU RÉSULTAT** (voir `rappel-archive`), jamais « plus rien de
postérieur à la consigne » : sur un dépôt vivant cette condition n'est jamais vraie, elle fabrique un
balayage sans fin qu'on finit par abandonner, et une garde abandonnée est un journal.

**Deux asymétries à ne pas « simplifier »** : une date illisible ou absente vaut PÉRIMÉ, jamais frais
(le code d'avant écrivait `(_age_hours(ts) or 0) > seuil`, où `None or 0` fait passer le checkpoint le
plus douteux pour le plus frais ; 54 des 99 `_LATEST.json` du dépôt tombaient de ce côté). Et les
sous-agents sont exemptés : sans fil antérieur, leur écart est structurellement absent, donc ils
paieraient une contextualisation à chaque naissance (39 en six heures sur ce nœud).

## Moisson du 15/08/2026

**Un avertissement de fraîcheur ignoré vaut une mémoire ABSENTE.** Quand l'outil dit
que ma lecture date d'avant une coupure et qu'il faut relire, la relecture se fait
AVANT le geste suivant, jamais à la fin de la session. Mesure du 15/08 : j'ai attendu
la fin, et l'interdiction qui comptait vivait précisément dans le fichier non relu.
Une mémoire qu'on croit avoir et qui est périmée coûte plus cher qu'une mémoire dont
on sait qu'elle manque : la seconde fait chercher, la première fait agir.

**Une hypothèse publiée qui tombe se retire PARTOUT où elle a été publiée.** Une piste
falsifiée qui reste écrite quelque part devient un fait pour la session suivante. On
la retire des DEUX supports où elle vit, mémoire longue et bus ou état, et on écrit ce
qui l'a falsifiée. Et on ne nomme pas un suspect suivant sans preuve : on instrumente.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « fraîcheur multi-source » (transcrit « fraîcheur multi sources », « fraîcheur multisource »), « vérifie la fraîcheur », « réflexe anti-péremption » (« anti péremption ») se reconnaissent tels quels.
- **L'organe ne mord pas seul en vocal.** Aucune garde d'écart de reprise ne tourne : avant de rapporter à la voix une version, un état ou un fait externe, faire soi-même la passe (archive La Solution d'abord, dépôt, bus), parce que c'est précisément ce qu'on DIT à l'humain qui doit être frais.
- **Datation à l'oral.** « hier soir », « la semaine dernière », « il y a trois jours » ne se prononcent jamais sans source datée lue dans le tour ; sinon dire « je ne sais pas dater ». Les horodatages et empreintes de preuve restent côté machine.
- **Étape évidente non demandée.** Re-sonder un fait externe ou relire un corps de compétence ne se demande pas : ce sont des lectures, toujours permises.
- **Atout en vocal, et sa limite.** Les sondes de fraîcheur sont des LECTURES : elles restent faisables même après expiration de l'outil d'attente. En revanche, estampiller un document SUPERSÉDÉ, réparer l'émetteur d'une prescription périmée ou retirer une hypothèse tombée sont des écritures : elles partent à un ouvrier côté machine (`spawn-cli-autonome`), qui écrit, commite et notifie.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
