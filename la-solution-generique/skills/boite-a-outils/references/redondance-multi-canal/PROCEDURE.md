---
name: redondance-multi-canal
portee: ouverte
description: "accès refusé, permission denied : Redondance multi-canal : doctrine souveraine de la survie des porteurs. Principe : jamais de point unique de défaillance, ni pour un PORTEUR (binaire, clé, pointeur, base R, état de travail), ni pour un ACCÈS. S'AUTO-DÉCLENCHE quand un porteur est persisté, surtout sur une persistance MONO-canal (exiger le second), ET en réflexe GARDIEN DES CLÉS ET DES ACCÈS : une clé manquante ou blanchie se récupère dans le coffre avant de la faire recréer, et un ACCÈS REFUSÉ dit la FORME de l'accès, PAS sa perte (un droit fermé sur un canal a été TROQUÉ contre un équivalent). DÉCLENCHEURS EXPLICITES : 'redondance multi-canal', 'rends ça redondant', 'récupère la clé', 'accès refusé', 'permission denied', «je n'ai pas les droits», 'ai pas les droits'. Porte l'échelle de redondance (ordre 06/09/2026). Compose, ne double pas : bascule-reprise, fallback-partout, [competence-privee] (les runbooks). Jamais si noyé dans un copier-coller."
---

# Redondance multi-canal

Doctrine souveraine de la survie des porteurs. Elle ne TRANSPORTE rien et ne RANGE rien : elle pose le standard que tout canal de persistance doit tenir. Factorisée le 20/06/26 hors de `bascule-reprise` (qui implémente le mécanisme) et de `registre-de-chantier` (qui s'y conforme), pour que le principe ait enfin une maison qui l'impose, au lieu de vivre éclaté en mentions.

## Principe souverain

Jamais de point unique de défaillance. Un **porteur** (tout ce dont la perte coûte : binaire persisté, clé de déchiffrement, pointeur, base R, handoff, état de travail, **et la MÉMOIRE Claude-interne**, nommée explicitement depuis le 24/07/26, **et les DÉPENDANCES DE RENDU d'un chantier**, polices complètes, moteur de rendu, logo avec son masque alpha, nommées explicitement depuis le 02/09/2026 après la panne [noeud] du 01/09, section « Les dépendances de rendu vivent en TROIS lieux ») vit sur **deux canaux INDÉPENDANTS live** plus **une réserve vérifiée prête à activer**, chacun **vérifié**, **jamais supposé bon**, **rafraîchi en cadence**. C'est le PLANCHER d'incident ; la posture cible de toute capacité critique est l'échelle de redondance (section « Échelle de redondance », ancre `echelle-de-redondance`, ordre du 06/09/2026).

**La mémoire Claude-interne est un porteur de premier rang** (`~/.claude/projects/<cwd>/memory/`). Son échelonnage vit dans `engine/memoire/memoire_redondance.py` : E1 miroir local versionné, E2/E3 répliques de nœuds **par tirage** (`memoire_replique_pull.py`, le nœud va chercher, on n'ouvre jamais un chemin d'écriture entrant sur lui pour un simple besoin de sauvegarde), E4 miroir objet R2, E5 réserve chiffrée AES-256. Deux règles de mesure y sont acquises au prix fort : la copie **chaude** est synchrone et sans réseau (une copie, pas un commit, sinon on paie 100 à 300 ms à chaque écriture d'un tour), et **un échelon distant n'est vert que par la parole du distant** (un démon vivant chez soi ne prouve rien sur le disque d'en face).

## Les quatre exigences

1. **Multiplicité (cardinalité 3-acteurs, durcie le 21/06/26).** Deux canaux **live** vérifiés portent le porteur EN PERMANENCE, plus un **troisième en réserve** vérifiée, prêt à activer. Un seul canal = point unique = défaut à corriger sur-le-champ. Le passage de « au moins deux » à « deux live + une réserve prête » vient d'un incident réel (un hôte tombé en 502, un repli à 72h qui expire, un hôte refusant l'IP du conteneur) : à deux canaux seulement, la chute d'UN seul laisse mono-canal le temps de reprovisionner. La réserve prête (un mécanisme DISTINCT déjà testé bon, cf. exigence 2) prend le relais immédiatement, pour ne JAMAIS retomber sous deux live. Les trois acteurs sont des mécanismes orthogonaux, pas N copies du même type ; application dans `journal-de-bord` (§ 3 acteurs : git + bundle chiffré en live, bucket objet au palier suivant, `skills/journal-de-bord/SKILL.md` ligne 48 ; la parenthèse « les deux premiers live, le bucket en réserve » qui vivait ici se contredisait, corrigée le 07/09/2026). Depuis l'ordre du 06/09/2026, cette cardinalité est le PLANCHER d'incident de l'échelle de redondance (section « Échelle de redondance », ancre `echelle-de-redondance`) : satisfait par P1, P2 et S ; F1 et F2 hors de ce décompte ; l'échelle ne relâche aucune des quatre exigences.
2. **Indépendance (l'exigence qui fait tout le travail).** Les canaux ne doivent pas partager de mode de défaillance commun. Deux liens sur le même hôte ne sont PAS redondants (l'hôte tombe, les deux tombent). Sont indépendants : deux hôtes sur deux SITES distincts (deux hôtes du même bureau partagent l'axe site et courant et l'axe réseau, tailnet et DNS : ils comptent pour un, liste fermée des six axes dans la section « Échelle de redondance », ancre `echelle-de-redondance`) ; une note mémoire ET le fil ; le canal réseau chiffré ET la cascade des conversations. La redondance nominale sans indépendance est une fausse assurance.
3. **Vérification.** Chaque copie est contrôlée par empreinte (sha256 plus aller-retour effectif), jamais réputée intacte du seul fait qu'on l'a écrite. Une copie corrompue en silence ne compte pas comme un canal.
4. **Fraîcheur.** Les canaux courts expirent, le contenu évolue : rafraîchir à chaque bascule pour les porteurs chauds, et tenir le compte de ce qui retarde (le flag mémoire est un filet, jamais le primaire).

<!-- echelle-de-redondance -->
## Échelle de redondance, version l'humain du 06/09/2026 (durcissement de l'exigence 1 ; remplace l'échelle à 4 échelons du 18/07/26)

_Ancre stable pour les pointeurs : `echelle-de-redondance` ; un pointeur n'embarque jamais le compte des rangs, c'est ce qui a périmé huit fichiers le 06/09/2026._ Lignée : remplace l'échelle du 18/07/2026 (deux principales co-égales, un fallback testé, une réserve prête à glisser en rang 3 ; commit 8ce87f93 du 18/07/2026 18:29) sur ordre du 06/09/2026. Cette section est la SOURCE UNIQUE de la formulation : `doctrine/maximes.md` (garde POSTES FONDATEURS & ECHELLE DE REDONDANCE) et `state/redondance-parfaite-cloud-local.md` (§ 0, mise à jour du 06/09) reprennent l'énoncé court à l'identique (identité comparée après normalisation des accents et des retours de ligne par `engine/gates/parite_echelle_redondance.py`, rail CI `.github/workflows/parite-echelle-gate.yml`, déclenché sur les trois fichiers et sur le script ; versionnés le 07/09/2026 dans le worktree, premier vert sur main attendu au push : item B-87 du registre) et ne le réécrivent pas ; tout autre texte POINTE ici sans recopier.

Provenance : ordre du 18/07/26 (échelle à 4 échelons, commit `8ce87f93`) REMPLACÉ par l'ordre du 06/09/2026, rendu après la panne du 28/08 au 02/09 (trois nœuds du même bureau, tous sur le même résolveur figé, tombés ENSEMBLE et restés sourds cinq jours) et le council DNS du 06/09 (workflow `wf_7f7c1c88-ed2`, verdict porté par `handoffs/redondance-parfaite-cloud-local/2026-09-06T1900-council-natif-et-echelle-dns.md`). C'est le **SLA opérationnel des postes fondateurs** ([noeud]/[noeud]/[noeud]/[noeud], [noeud] à venir ; cf. `doctrine/maximes.md` § POSTES FONDATEURS, `state/parite-flotte-programme.md`, `NOMS.md`). La posture cible de **toute capacité critique** :

**Ordre, verbatim** (Claude Code CLI sur [noeud], le 06/09/2026 à 17:00 heure de Paris ; transcript `[profil-utilisateur]`, entrée 2026-09-06T15:00:32Z, relue le 07/09/2026) :

> « Non: 2 sources primaires, une source secondaire, un fallback et quand c'est possible un second fallback, même à l'usage détourné (on a eu un cas, cherche de quoi je parle, je pense qu'on avait employé des expressions comme "ce n'est pas ce pourquoi c'est initialement prévu" attention ce n'est pas précis, c'est juste l'idée de ce que j'avais constaté, on avait ajouté cette solution comme fallback). La profondeur ne baisse jamais et chaque rang monte d'un cran oui c'est bien ça »

1. **Primaire n°1** (vivante).
2. **Primaire n°2** (vivante, co-égale par CONTRAT : pas un « secours », un principal à part entière ; durcissement (a) du 18/07, conservé). Par COMPORTEMENT, la table écrit ce que fait la mécanique : un rang que le système n'interroge qu'après délai du n°1 (Windows n'interroge que le premier résolveur de sa liste) s'écrit « EN ATTENTE », et sa preuve de vie est une sonde qui l'interroge SEUL plus un scénario de banc qui coupe tout le reste ; « co-primaire » sans cette preuve est une étiquette, jamais un rang (council DNS du 06/09/2026, correction du 10e homme).
3. **Secondaire** : un mécanisme DIFFÉRENT (une autre voie technique, pas seulement une autre machine), testé, tenu à jour.
   - **Point (a), FERMÉ le 09/09/2026 par l'archive** (`state/redondance-echelle-points-abc-resolus-2026-09-09.md`) : UNE secondaire, et une seule. L'ordre du 02/09/2026 (« PARTOUT et toujours deux sources primaires, deux sources secondaires et un fallback minimum ») est l'EXIGENCE, posée en ouverture d'un message dont le sujet est la conception des MCP et la parité Cloud=Local ; l'ordre du 06/09/2026 est sa SPÉCIFICATION, donnée quand on lui a demandé d'être précis, et son « Non: » corrige la récitation de l'échelle du 18/07 qui venait de lui être servie, pas l'ordre du 02/09. Une spécification n'infirme pas l'exigence qui l'a commandée : elle l'instancie.
4. **Fallback** : la voie de dernier recours, écrite, jouée au moins une fois.
5. **Second fallback, si possible**, y compris à usage DÉTOURNÉ : un outil employé hors de sa vocation initiale (un fichier hosts épinglé et rafraîchi par DoH, un tunnel de pilotage qui sert de résolveur, un relais de messagerie qui porte un fichier). Il est étiqueté **NON CONTRACTUEL** dans la table des rangs, et cette étiquette VOYAGE AVEC LUI : elle informe (sa panne ne serait pas une panne pour son fournisseur), elle ne l'assigne pas à une place. Il comble le trou du bas quand tout le reste est tombé, et il monte d'un cran comme n'importe quel autre rang, en gardant son étiquette.
   - **Point (c), FERMÉ le 09/09/2026 par l'archive** (`state/redondance-echelle-points-abc-resolus-2026-09-09.md`) : le dernier rang COMPTE dans la profondeur, il GLISSE comme tous les autres quand un rang tombe, et il REDESCEND quand ce rang revient (l'humain, 18/07/2026 : la réserve remplace le fallback supplémentaire « si il est **temporairement** utilisé comme deuxième source »). La clause « ne monte JAMAIS au-dessus du dernier rang » est RETIRÉE : elle n'a jamais été dite par l'humain, c'était une reformulation de l'assistant gravée trois minutes plus tard sous son nom, et la production la contredisait déjà le jour de sa gravure (deux PRIMAIRES en service sont des détournements au sens du critère : mesh ntfy du bus, `doctrine/redondance-obligatoire.md` ligne 31 ; ntfy-commande N1 du self-heal, `state/self-heal-joignabilite.md` ligne 44).

Cinq clauses, chacune née d'une mesure :

- **(a) La PROFONDEUR ne baisse jamais.** Un échelon tombe, chaque rang monte d'un cran, le trou se comble par le bas, on revient toujours à « 2 primaires + 1 secondaire + 1 fallback (+ 1 second fallback) » (compte sous réserve de l'arbitrage (a), les deux lectures à l'énoncé canonique) [SUPERSÉDÉ : le point (a) est FERMÉ depuis le 09/09/2026, UNE secondaire ; le compte est définitif, quatre rangs obligatoires plus un opportuniste, il n'y a plus deux lectures (section « Trois points, FERMÉS PAR L'ARCHIVE »)]. C'est un ORGANE qui agit sur le verdict des sondes (promotion, rétrogradation), pas une phrase : sans organe l'échelle est une liste statique, et Windows par exemple ne descend au résolveur suivant que sur timeout, jamais sur une réponse rapide et fausse. Un organe qui réécrit un rang sur quatre nœuds sans humain est de la classe de la leçon du 03/09 (« un réglage sur le lien qui me porte coupe mes propres mains ») : il n'est ARMÉ qu'avec quorum (deux rangs concordants contre un, sur un canari à réponse fixe), hystérésis (3 battements pour démonter, 6 verts pour remettre), plancher (jamais sous 2 rangs écrits) et journal (une ligne par réécriture : avant, après, motif, verdicts). Sans ces quatre gardes, pose statique seule.
- **(b) Indépendance de CAUSE RACINE entre rangs.** Un rang = un transport x un chemin x un processus, jamais une adresse. Deux machines du même bureau ne sont pas deux rangs (même box, même lien, même panne le 28/08 16:56). Deux résolveurs publics interrogés par le même transport (1.1.1.1 et 8.8.8.8 en UDP 53) sont UN rang : ils sont morts ensemble le 02/09. Un intercepteur sur le chemin (antivirus qui termine le TLS, box, règle NRPT) est un processus en série : il est nommé dans la table, ou le rang n'est pas daté. Le canari ne porte jamais une zone captée par une règle NRPT (`[tailnet]` sur [noeud]/[noeud]/[noeud]) ; aucune adresse DNS sur l'adaptateur Tailscale (métrique 5 contre 35 : tout serveur qui y est logé devient le rang zéro). Une règle NRPT vers un résolveur est du UDP 53 court-circuitant la liste : elle fabrique un rang unique, jamais une garde (mesuré le 06/09 : `Add-DnsClientNrptRule` n'a aucun paramètre DoH).
- **(c) Une SONDE par rang, avec DATE de dernier test.** Chaque rang porte la commande qui le prouve et la date de son dernier vert. Un rang sans sonde datée est RÉPUTÉ ABSENT et s'écrit « absent » dans la table, jamais fabriqué, jamais compté. Vie n'est pas vérité : la sonde exige une réponse à valeur CONNUE (canari), pas seulement une réponse ; un « aucune réponse » se distingue d'un « nom inexistant » par le code d'erreur et le délai, jamais par l'exception seule. Et une réponse juste sur le canari n'est pas une réponse juste sur le MÉTIER : à côté du canari public, un témoin métier (un enregistrement fixe de la zone de la flotte comparé à une référence indépendante) juge un résolveur qui filtre ou qui sert une zone périmée ; sans lui, un résolveur toxique passe au vert.
- **(d) Un rang qui répond vite et FAUX est TOXIQUE**, pire qu'absent, parce que l'échelle ne descend pas en dessous (le 01/08 la box répondait vite et servait une zone périmée ; le contournement posé ce jour-là est devenu la cause de la surdité du 28/08). Il se démonte, il ne se garde pas « au cas où ». Windows 10 n'a pas de DoH natif : un rang 443 s'y écrit ABSENT jusqu'à un stub local prouvé au banc. Un rang 443 sous un antivirus qui termine le TLS s'écrit avec l'issuer vu par le PROCESSUS QUI RÉSOUT, jamais par un processus utilisateur. Le verdict du scénario E (rang toxique en tête de liste : Windows descend-il, et en combien de temps ?) se grave ici avec sa date une fois mesuré sur [noeud] ; non mesuré au 06/09/2026.
- **(e) La table s'écrit par sa COMMANDE**, jamais une date à la main (`doctrine/etat-vs-memoire.md`) : la source vivante par nœud est le fichier que la sonde produit, la doctrine grave le nom de la commande.

L'échelle ne relâche AUCUNE des exigences 2 (Indépendance), 3 (Vérification) et 4 (Fraîcheur) ci-dessus : elle leur ajoute la profondeur, la clause de cause racine et la date par rang. Compose avec `fallback-partout` (la maxime : la dégradation ordonnée = la MANŒUVRE quand un échelon tombe ; l'échelle = la POSTURE cible à re-tenir juste après). Première instance : l'échelle DNS des quatre postes fondateurs, table dans `state/redondance-parfaite-cloud-local.md` section 6.1, source vivante `state/redondance/echelle-dns/<NOEUD>.json` (écrite par `engine/reseau/echelle_dns.py --sonder`, chantier `redondance-council-dns` du 06/09/2026).

### Un organe rendu obsolète se range, il ne se supprime pas (ordre du 21/12/2026)

> « si on peut on relègue les méthodes obsolètes pour en faire des sources secondaires ou fallback, c'est mieux que simplement supprimer, si c'est inutilement énergivore [...] tu en faire une source dormante que tu activeras au besoin »

Quand une capacité native couvre un organe maison, l'organe prend un rang de CETTE échelle, aucun vocabulaire parallèle. DORMANT est un statut hors profondeur : installé, éteint, avec son geste de réveil écrit ; il compte pour zéro tant qu'il n'est pas réveillé et sondé. Leçon : `lessons/2026-12-21-un-mot-de-l'humain-qui-a-deja-un-canon-se-cherche-avant-d-etre-repris.md`.

### L'échelle des échanges entre sessions (validée par l'humain le 22/12/2026)

Verbatim : « lorsqu'il y a un risque de conflit ou une information capital a transmettre [...] tu postes sur le bus et les autres conversations s'en rendent compte [...] et l'ignorent si il ne les concerne pas, mais ils le lisent tous ». Le canal se choisit par une question : la session à prévenir est-elle sur la même machine, et une seule est-elle concernée ?

| Rang | Canal | Portée | Preuve datée |
|---|---|---|---|
| Primaire entre machines, et avec Claude Chat Claude.ai et ChatGPT | le bus (`poster_bus`, kind `coord`) | toutes les sessions, tous les postes | 22/12/2026 00:19 : posté de [noeud], montré sans demande dans une session neuve sur [noeud] et sur [noeud] |
| Primaire sur une même machine | `SendMessage` (nom rendu par `ListAgents`) | une session du même poste ; ne traverse pas les machines | 22/12/2026 : aller à 00:08, puis aller et retour entre deux pilotes à 00:32, sur [noeud] |
| Secondaire | registre des sessions (`sessions_view`, `sessions_conflicts`) et signaux du dépôt | qui travaille sur quoi ; lu au démarrage, pas en direct | 22/12/2026 00:31 : le registre a rendu les deux sessions du chantier |
| Repli | relais Git (`handoffs/<chantier>/_LATEST.json`) | survit à la mort de la session | 22/12/2026 00:30 : un pilote a repris le chantier par ce seul fichier |
| Dormant | Remote Control | postes branchés sur le même compte seulement | rangé, pas supprimé ; il ne se réveille que si les rangs du dessus sont muets |

- Un risque de conflit d'écriture va TOUJOURS au bus, même si l'autre session est sur la même machine : une troisième peut être concernée.
- Claude Chat Claude.ai et ChatGPT ne sont prévenus par aucun hook : ils lisent le bus quand ils appellent `lire_bus`. Pour eux, le bus prouve le dépôt, jamais la lecture.

### Énoncé canonique

ÉCHELLE DE REDONDANCE (ordre du 06/09/2026, remplace l'échelle à quatre échelons du 18/07/2026 ; maison = skills/redondance-multi-canal, la maxime et le registre reprennent ce bloc à l'identique).
Toute capacité critique tient en permanence ses quatre rangs obligatoires (deux primaires, une secondaire, un fallback) et, quand c'est possible, un dernier rang opportuniste, soit cinq rangs quand ce second fallback existe et quatre sinon : deux sources PRIMAIRES vivantes et co-égales, chacune capable de rendre le service plein sans geste humain (P1 et P2, aucune n'est de secours), une source SECONDAIRE d'une autre nature technique que les primaires, qui rend le service même dégradé sans geste humain (S ; UNE seule, point (a) fermé le 09/09/2026 : l'ordre du 02/09/2026 pose l'EXIGENCE « PARTOUT et toujours », celui du 06/09/2026 en donne la SPÉCIFICATION et ne le contredit pas ; preuves d'archive dans state/redondance-echelle-points-abc-resolus-2026-09-09.md), un FALLBACK écrit en langage simple, lent, manuel ou partiel admis, joué au moins une fois (F1), et un SECOND FALLBACK opportuniste, admis même à usage détourné (F2).
Un rang n'existe que par trois choses : un porteur nommé (machine, compte ou HUMAIN avec son nom), une cause racine distincte de tout autre rang sur les six axes (site et courant ; réseau, tailnet et DNS ; compte, facturation et quota ; fournisseur et lignée logicielle ; identité ou jeton ; humain qui actionne ; deux rangs qui partagent un axe comptent pour un ; deux machines du même bureau font un rang), et une sonde d'effet jouée depuis un autre nœud ou un autre rang que le porteur, portant la date de son dernier vert, valide dans la fenêtre de l'exercice minimal périodique de la capacité (state/redondance-objectifs-rpo-rto.md) ; sans date valide, un rang obligatoire est ABSENT, un trou daté à ouvrir.
Un dernier rang sans candidat est NON POURVU, ce n'est pas un trou ; un rang muet par construction à toute sonde extérieure est DIT, écrit avec la raison de son silence et la date de son dernier exercice, compté pour zéro tant que cet exercice n'est pas rejoué.
Est DÉTOURNÉ tout rang qui emploie un outil hors de sa vocation initiale, de sorte que sa panne ne serait pas une panne pour son fournisseur : il porte l'étiquette NON CONTRACTUEL, qui VOYAGE avec lui quand il monte au lieu de l'assigner à une place, et sa sonde joue le détournement lui-même ; un F2 non détourné n'est pas étiqueté ; point (b) fermé le 09/09/2026 : cas fondateur, le 15/07/2026 à 03:11, le bus ntfy, plan de contrôle, employé comme plan de données, puis règle générale qui en est tirée, le 16/07/2026 à 23:41, SendLater, en SÉQUENCE et jamais en candidats concurrents.
La profondeur ne baisse jamais et chaque rang monte d'un cran : un rang tombe, chaque rang au-dessous monte sur-le-champ (rang TENU) sans changer de nature (rang NOMINAL), avec la marque « promu depuis JJ/MM/AAAA, reconstitution due le JJ/MM/AAAA » ; le trou du bas s'ouvre le jour même au registre de chantier avec son échéance ; aucun rang n'est retiré, migré ni désarmé tant que son remplaçant n'a pas rendu son propre vert ; le DERNIER rang COMPTE dans la profondeur, il glisse comme tous les autres quand un rang tombe et redescend quand ce rang revient (l'humain, 18/07/2026 : « temporairement utilisé comme deuxième source ») ; l'invariant est un ÉTAT, une réserve non détournée toujours provisionnée, MAINTENU PAR une règle, promotion immédiate et reconstitution datée du trou du bas ; point (c) fermé le 09/09/2026.
Servir sur S, F1 ou F2 est un incident ouvert, jamais un état d'équilibre ; la profondeur affichée est toujours la profondeur PROUVÉE, jamais la déclarée.

_Lignée de l'énoncé, dite ici parce qu'aucun organe ne la voit_ : les six axes ci-dessus précisent le rendu du président du 07/09/2026 (`state/redondance-council-echelle-2026-09-06-crv.md`, bloc « ÉNONCÉ CANONIQUE » à partir de la ligne 1019 : « site et courant, réseau et DNS, compte et facturation, fournisseur et lignée logicielle, identité ou jeton, humain qui actionne ») sur DEUX points, tous deux mesurés dans ce chantier : « tailnet » ajouté à l'axe réseau (le tenant Tailscale est nommé cause commune restante au registre) et « quota » ajouté à l'axe compte (le réservoir Claude a coupé le plan de secours le 02/09 au soir et le 06/09 à 20:05). L'écart est écrit parce que `engine/gates/parite_echelle_redondance.py` compare les TROIS RENDUS entre eux et jamais au transcript du council : sans cette ligne, la précision passerait au vert sans être vue.

### Les exigences cumulées (council du 06/09/2026, `state/redondance-council-echelle-2026-09-06.md` ; président du 07/09/2026)

Elles se greffent sur les quatre exigences du corps (Multiplicité, Indépendance, Vérification, Fraîcheur) ; elles n'en font pas une seconde liste.

Elles se greffent aussi sur les cinq clauses (a) à (e) ci-dessus, nées de la mesure DNS, et n'en retirent AUCUNE. Raccord clause par clause : la clause (b) devient testable par la liste FERMÉE des six axes (exigence 2 ci-dessous), ses trois exemples datés restant des instances de ces axes (deux machines du même bureau = axe site et courant ; 1.1.1.1 et 8.8.8.8 en UDP 53 = axe réseau, tailnet et DNS ; l'intercepteur en série = axe fournisseur et lignée logicielle) ; la clause (c) gagne l'extériorité obligatoire de la sonde, l'interdit d'auto-rapport, la fenêtre de validité tirée de l'exercice minimal périodique et TROIS états au lieu d'un (exigences 3 et 4 ci-dessous), sans rien céder sur le canari à valeur CONNUE ni sur le témoin métier ; les clauses (a), (d) et (e) passent inchangées, avec leurs quatre gardes d'organe (quorum, hystérésis, plancher, journal), le rang TOXIQUE, les gardes NRPT et le scénario E non mesuré au 06/09/2026 : ce sont des mesures, pas des opinions, et le cycle n'en porte aucune.

1. **Un rang est un triplet, pas un compte** (greffe sur Multiplicité). Un mécanisme nommé, une classe de cause racine distincte des autres rangs, une preuve datée jouée de l'extérieur : un des trois manque, il n'y a pas de rang. Le compte seul ment, et c'est mesuré sur un cas DÉJÀ CORRIGÉ : `engine/retablissement_pont.py` rangeait [noeud], [noeud], [noeud] et [noeud] en quatre rangs alors que les trois [noeud] partagent le même bureau. L'échelle du pont a été REFAITE par cause racine le 06/09/2026 et poussée sur `main` (`ECHELLE_DEFAUT`, lignes 222 à 226 : [noeud] primaire, [noeud] primaire, [noeud] SECONDAIRE parce qu'il est sur le site B et placé AVANT [noeud] qui est du même site que [noeud] et [noeud], [noeud] fallback ; [SUPERSÉDÉ pour les lignes et le rangement, relu dans le fichier le 07/12/2026 : `ECHELLE_DEFAUT` est aux lignes 249 à 255 et porte CINQ rangs depuis l'échelle v3 du 23/09/2026 (commit a00125a09) : [noeud] primaire, [noeud] primaire, [noeud] secondaire, [noeud] fallback, [noeud] réserve. Un numéro de ligne périme : chercher `ECHELLE_DEFAUT` par son nom ; `rapport["profondeur"]` est à la ligne 645] alignée sur `doctrine/fleet-nodes.json` bloc `echelle_pont`, les deux miroirs n'ayant plus le droit de diverger). Ce qui reste ouvert n'est donc pas le rangement mais le CHIFFRE : `rapport["profondeur"]` (ligne 604) compte encore des hôtes vivants, pas des rangs réduits par axes.
2. **Indépendance de cause racine par liste FERMÉE d'axes** (greffe sur Indépendance, dont la ligne « ne doivent pas partager de mode de défaillance commun » devient testable) : site et courant ; réseau, tailnet et DNS ; compte, facturation et quota ; fournisseur et lignée logicielle ; identité ou jeton ; humain qui actionne. Deux rangs qui partagent un axe comptent pour un ; deux machines du même bureau font un rang. Les causes communes qui restent (compte Anthropic, humain unique, bureau [noeud]/[noeud]/[noeud], tenant Tailscale, compte Cloudflare, nœud de mesure) sont NOMMÉES au registre, et la profondeur affichée est la profondeur prouvée. Appliqué honnêtement, ce test rend souvent UN aujourd'hui : c'est son but, pas un défaut.
3. **Une sonde d'EFFET par rang, datée, jouée depuis un autre nœud ou un autre rang** (greffe sur Vérification et Fraîcheur ; « un échelon distant n'est vert que par la parole du distant », section Principe souverain ; `vigie` : le silence d'un instrument n'est pas une mesure, une règle du harnais se prouve en la faisant tirer). Jamais par le porteur lui-même : une sonde jouée depuis [noeud] sur un rang porté par [noeud] est un auto-rapport. Elle doit savoir passer au rouge (preuve par coupure provoquée : `engine/retablissement_pont.py --banc-coupure <hôte>` existe déjà, ligne 61). Fenêtre de validité = la ligne « Exercice minimal périodique » de la capacité dans `state/redondance-objectifs-rpo-rto.md` (définition ligne 11 : le geste le plus petit qui, rejoué à date fixe, empêche le rang de redevenir un vert par vacuité), jamais le RTO, qui mesure le retour du service et non la péremption d'une preuve. Date absente ou périmée = rang ABSENT.
4. **Trois états au registre, pas deux.** ABSENT : rang obligatoire sans sonde datée valide, trou daté à ouvrir au registre de chantier même si le porteur existe. NON POURVU : dernier rang opportuniste sans candidat, ce n'est pas un trou. DIT : rang que sa construction rend muet à toute sonde extérieure ; source `skills/[competence-privee]/SKILL.md` ligne 94 (« un FALLBACK muet PAR CONSTRUCTION (le funnel tailnet vu de l'extérieur, dont le port est filtré) est DIT mais pas rouge, sinon le contrôle est faussement rouge en permanence, donc ignoré, donc inutile ») ; il s'écrit avec la raison de son silence et la date de son dernier exercice joué, et compte pour ZÉRO dans la profondeur prouvée tant que cet exercice n'est pas rejoué. DIT n'est pas une échappatoire au datage, puisqu'il compte zéro.
5. **Le rang détourné**, défini par un critère testable et étiqueté, jamais assigné à une place : section « Le rang détourné » ci-dessous.
6. **Rang NOMINAL et rang TENU, garde de retrait, trou daté** : section « La montée d'un cran » ci-dessous.
7. **Une main humaine n'est jamais un rang invisible.** Un rang humain s'écrit HUMAIN avec son nom, sa cause racine propre, sa sonde et la date de l'exercice joué AVEC lui ; sinon il est une cause commune à tous les rangs à bascule manuelle et la profondeur vaut un (`state/redondance-parfaite-cloud-local.md` § 6.4 : « le facteur humain est de 1 »).
8. **Rangs obligatoires et rang opportuniste.** QUATRE obligatoires (P1, P2, S, F1) et un cinquième opportuniste (F2) : point (a) fermé le 09/09/2026, une secondaire et une seule (`state/redondance-echelle-points-abc-resolus-2026-09-09.md`).

### La montée d'un cran (« la profondeur ne baisse jamais et chaque rang monte d'un cran »)

Le principe est commun aux deux échelles ; l'humain l'a reconfirmé mot pour mot le 06/09. Il se lit sur deux colonnes : le rang NOMINAL (la nature du mécanisme, fixe : une primaire reste une primaire, un détourné reste NON CONTRACTUEL) et le rang TENU (l'ordre de service, mobile). Un rang tombe : chaque rang au-dessous monte d'un cran sur-le-champ (c'est la manœuvre de `fallback-partout`), garde son étiquette de nature, et porte au registre la marque « promu depuis JJ/MM/AAAA, reconstitution due le JJ/MM/AAAA » ; le trou du bas s'ouvre le jour même au registre de chantier avec son échéance et crie tant qu'il n'est pas recomblé ; le composant réparé rentre au rang vacant le plus bas après sa sonde, jamais par re-promotion automatique. Deux conséquences vraies sous toutes les lectures se gravent avec la phrase : la GARDE DE RETRAIT (aucun rang retiré, migré ni désarmé tant que son remplaçant n'a pas rendu son propre vert ; généralise la garde dure de `bascule-reprise` § 6 ; leçon du commit 5aa99cf6 du 17/07/2026 qui a retiré les deux fallbacks détournés des 15 et 16/07 : ils ont été retirés par un acte, pas perdus par une panne) et le TROU DATÉ avec échéance.

**Exemple concret : le drain du forward Chat (ChatForwardDrain).** Au 02/09/2026 il tourne sur [noeud] en principal et sur [noeud] en repli (`state/redondance-annexe-inventaire-panne.md` ligne 56). Sous l'échelle du 18/07 c'étaient deux échelons tenus. Sous le test de cause racine : même site, même réseau, même DNS figé, un seul axe, donc UN rang, profondeur réelle 1. Quand [noeud] est tombé le 28/08, [noeud] n'avait rien à faire monter, il était tombé en même temps. Ce qu'exige l'échelle du 06/09 pour cette capacité : P1 = [noeud] (bureau [noeud]/[noeud]/[noeud]) ; P2 = un porteur sur un autre site et un autre compte ([noeud] en est un candidat : autre site, autre compte, deux axes distincts, mesure du président du 07/09) ou un échelon cloud ; S = un mécanisme d'une autre nature, par exemple la variante LIVE-100 du Worker `pousser_tour` (fork l'humain, non déployée) ; F1 = un fallback écrit et joué ; F2 = le fallback-bus `forward-delta` (un transport de contrôle employé en plan de données : DÉTOURNÉ, donc dernier rang, NON CONTRACTUEL) [SUPERSÉDÉ pour « donc dernier rang » : l'étiquette NON CONTRACTUEL n'assigne à aucune place, un rang détourné glisse comme les autres (point (c), fermé le 09/09/2026 ; la clause de plafond est RETIRÉE)]. Aujourd'hui le seul chemin déployé est le détourné (`mcp-server-agir/chat-forward-drain.py` lignes 16 à 20, commit c3b3eb2f du 17/07/2026) : profondeur prouvée ZÉRO au sens de cette échelle, trou daté à ouvrir. C'est le résultat honnête attendu le jour de la gravure, pas une raison d'adoucir la règle.

### La sonde datée : où elle vit, qui la lit, ce qui crie

- **Où elle vit.** `state/redondance-exercices.jsonl`, deux schémas dans le même fichier au 07/09/2026 : les 9 lignes v1 du 06/09 (clés réelles `noeud`, `capacite`, `exercice`, `rang`, `preuve`, `resultat`, `date`, `duree_s`, `rpo_mesure`, `rto_mesure`, `session` ; le champ `rang` y est un texte libre qui décrit plusieurs rangs à la fois et les clés porteur, sonde et verdict par rang n'y existent pas ; elles restent telles quelles, trace de ce qui a été joué) et, à leur suite, les lignes v2 posées le 07/09/2026, une par triplet capacité, rang et porteur (clés `schema` = v2, `date`, `noeud_mesure`, `session`, `capacite`, `rang_nominal`, `rang_tenu`, `porteur`, `sonde`, `verdict` PROUVE, ABSENT, DIT ou NON_POURVU, `auto_rapporte`, `fenetre_jours`, `preuve`, `exercice`, `resultat`, `duree_s`, `rpo_mesure`, `rto_mesure`, `source_v1` ; le sigle du rang suit la table de correspondance du § 0 du registre tant que (a) n'est pas tranché, et la mémoire garde son échelonnage E1 à E5). Par capacité, les lignes « Sonde par rang » et « Exercice minimal périodique » de `state/redondance-objectifs-rpo-rto.md` donnent la sonde et la fenêtre. Le registre des dates est lui-même un porteur tenu à deux primaires, jamais sur le seul nœud qui mesure. Règle de lecture : **un rang sans ligne datée dans `state/redondance-exercices.jsonl`, jouée depuis un autre nœud que son porteur, est ABSENT.** Les 9 lignes v1 portent toutes `noeud = [noeud]` : celles qui prouvaient un rang porté par [noeud] étaient des auto-rapports ; le 07/09/2026 quatre d'entre eux ont été rejoués depuis [noeud] ([noeud]) par `pont-dispatch` (lignes v2 `noeud_mesure = [noeud]`) : le pont vers [noeud] (hostname rendu en 6 s), l'abonné [noeud] du bus (1 450 lignes, dernier événement 53 s avant la mesure), la mémoire E1 et le miroir [noeud] du coffre (présence par compte de fichiers seulement, le sha par pair reste dû, B-88) ; le transcript local [noeud] de l'archive et le pont-dispatch depuis [noeud] vers [noeud] restent ABSENT (auto-rapportés). Celles qui prouvent un porteur distinct de [noeud] (R2, [noeud], [noeud], topic ntfy, Worker Chat) sont des sondes de pair valides, [noeud] n'étant que le nœud de mesure ; [noeud] ([noeud]) n'était pas adressable par `pont-dispatch` le 07/09 à 01:44Z (« pas de token_enc pour [noeud] »), ce rang du pont est ABSENT (B-94).
- **Qui la lit.** La table des rangs du registre (`state/redondance-parfaite-cloud-local.md` § 2, lue avec la table de correspondance du § 0) et `engine/fleet/echelle_redondance_gate.py` (versionné le 07/09/2026 ; lit les deux schémas du jsonl, en v1 découpe le champ `rang` sur « ; » et y lit le sigle et le mot prouvé, ABSENT, DIT ou non sondé, marque auto-rapporté toute ligne dont le nœud de mesure est le porteur, applique la fenêtre « Exercice minimal périodique » de la capacité, rend PROUVE, ABSENT, DIT ou NON_POURVU par rang et sort en 1 dès qu'un rang obligatoire est ABSENT ; banc deux polarités `engine/fleet/banc_echelle_redondance_gate.py`). Ce qu'il ne fait pas encore, dette B-88 du registre (ouverte le 07/09/2026, échéance 20/09/2026) : personne ne le rejoue à cadence (routines coupées depuis le 05/07), `engine/fleet/remediation-avant-alerte.py` ne le lit pas, et la première fenêtre quotidienne (bus, `state/redondance-objectifs-rpo-rto.md` ligne 58) expire le 08/09/2026, la première hebdomadaire (pont AGIR, ligne 46) le 13/09/2026 : passé ces dates et sans rejeu, la règle ci-dessus rend ces rangs ABSENTS sans qu'aucun organe ne crie, et c'est exactement ce que le gate mesure quand une session le lance.
- **Ce qui crie.** Un rang ABSENT ou tombé crie par deux voies : le trou daté au registre de chantier, et `engine/fleet/remediation-avant-alerte.py` (réparer d'abord, déranger en dernier) vers le topic ntfy `-talk` (téléphone) et `reprise/<chantier>.txt` sur R2. Contenu du cri : capacité, rang perdu (nominal et tenu), profondeur prouvée restante, échéance de reconstitution, sonde qui a rendu le rouge. Dépendance bloquante datée du 07/09/2026 pour toute livraison AUTOMATIQUE : B-20 du registre, les 10 hooks Stop de [noeud] ne portant ni talk-forward ni ledger ; d'ici là, le cri est un appel explicite dans le tour (`mcp-server-agir/dire-a-l'humain.py` ou `engine/ntfy_envoyer.py`).
- **Cadence et coût.** Sondes locales et gratuites (zéro session Claude), cadence égale au taux de changement du rang. Le réservoir Claude lui-même (jetons, expirations, quota) est une capacité critique à ranger sur l'échelle : il a coupé le plan de secours deux fois (02/09 au soir, 06/09 à 20:05).

### Le rang détourné : sa place et son étiquette

Il est admis, et même précieux, parce qu'il réutilise un canal déjà payé. Définition testable : un rang est DÉTOURNÉ quand il emploie un outil hors de sa vocation initiale, de sorte que sa panne ne serait pas une panne du point de vue de son fournisseur. Il porte l'étiquette NON CONTRACTUEL comme champ de sa ligne d'inventaire (sa disponibilité n'est garantie par personne, le fournisseur peut le casser sans préavis), nomme la vocation initiale de l'outil et les limites du détournement, et sa sonde joue l'usage détourné de bout en bout (un ntfy vivant ne prouve pas que le transport d'artefact par ntfy marche). NON CONTRACTUEL ne veut pas dire non sondé. L'étiquette ne frappe que lui : un second fallback employé dans sa vocation (RustDesk, F2 du pont AGIR, `state/redondance-objectifs-rpo-rto.md` ligne 41) n'est pas étiqueté. Et elle ne l'assigne à aucune place : un rang détourné glisse comme les autres, l'étiquette voyage avec lui (point (c), fermé le 09/09/2026). C'est ce que la production faisait déjà : deux PRIMAIRES actuelles sont des détournements au sens du critère, le mesh ntfy du bus (`doctrine/redondance-obligatoire.md` ligne 31) et ntfy-commande N1 du self-heal (`state/self-heal-joignabilite.md` ligne 44) ; le bus tient alors sur deux rangs détournés (mesh ntfy en P1, Plan B R2 en fallback). Cas fondateur du rang : le 15/07/2026 à 03:11 (point (b) ci-dessous).

### Cohabitation avec `fallback-partout` et avec l'exigence 1

Trois mots, un rôle chacun. L'échelle est la POSTURE à re-tenir ; `fallback-partout` (maxime : « un repli à chaque point de fragilité ») est la MANŒUVRE de descente quand un rang tombe, et la section « Redondance n'est pas repli » ci-dessous garde la frontière ; l'exigence 1 de cette compétence (deux live plus une réserve vérifiée) est le PLANCHER d'incident, satisfait par P1, P2 et S, F1 et F2 hors de ce décompte. Servir sur S, F1 ou F2 est un incident ouvert (« on ne se REPOSE JAMAIS sur un fallback », `doctrine/maximes.md` garde POSTES FONDATEURS). La chaîne de descente de la section « Redondance n'est pas repli » se lit dans le vocabulaire des rangs : P1, puis P2, puis S, puis F1, puis F2, puis le handoff inline dans le fil. La racine « tout composant critique a un fallback indépendant » reste `doctrine/redondance-obligatoire.md` (ordre du 15/07) ; son compte (« 1 minimum, 2 si possible ») est le plancher historique, remplacé par cette échelle.

### Ce qui change par rapport au 18/07/2026 et pourquoi (archive datée, on ne réécrit pas l'histoire)

L'échelle du 18/07/2026 (commit 8ce87f93, ordre du même jour) disait : (1) source principale n° 1 vivante ; (2) source principale n° 2 vivante, techniquement un fallback mais ÉLEVÉE au rang co-principal ; (3) fallback supplémentaire testé et tenu à jour ; (4) fallback de réserve prêt à GLISSER en position 3 ; principe : la PROFONDEUR ne baisse jamais, un échelon tombe, chaque rang monte d'un cran et la réserve comble le trou, on revient à « 2 principales + 1 fallback testé + 1 réserve prête ». Elle reste lisible dans l'historique git et dans les archives datées (handoffs, `work/chat-upload/v23`, `state/redondance-annexe-inventaire-panne.md` ligne 62), qui ne sont pas réécrites.

Ce qui change le 06/09 : (i) un étage SECONDAIRE nommé, d'une autre nature technique que les primaires, absent du 18/07 qui passait des principales directement au fallback ; (ii) un SECOND FALLBACK opportuniste, admis même détourné, que les échanges du 15/07/2026 (le cas fondateur) et du 16/07/2026 (la règle générale) avaient promis (point (b), fermé le 09/09/2026) et que la gravure du 18/07 n'a pas repris (compétence porteuse retirée le 17/07, commit 5aa99cf6) ; (iii) un rang n'est plus un compte mais un triplet (porteur, cause racine, sonde datée), avec les trois états ABSENT, NON POURVU, DIT ; (iv) l'indépendance se juge sur une liste fermée d'axes, plus au jugement ; (v) la « réserve prête à glisser » ([noeud], rang 4 de `engine/retablissement_pont.py` ligne 216) est F1 : elle glisse, et l'invariant reste un ÉTAT (une réserve non détournée toujours provisionnée) maintenu par une règle (promotion immédiate, reconstitution datée du trou du bas) ; points (a) et (c) fermés le 09/09/2026. Ce qui ne change pas : « la profondeur ne baisse jamais et chaque rang monte d'un cran », reconfirmé verbatim ; P2 co-égale, jamais de secours ; les quatre exigences du corps, dont aucune n'est relâchée.

Pourquoi : la panne [noeud]/[noeud]/[noeud] du 28/08 au 02/09/2026 a montré que l'échelle du 18/07 n'était tenue NULLE PART (`state/redondance-annexe-inventaire-panne.md` ligne 62) et que là où elle paraissait tenue, le compte mentait (ChatForwardDrain, profondeur réelle 1) ; deux verts par vacuité (B-56, dix-sept jours ; B-53, du 24/08 au 02/09 ; registre lignes 705 à 707 au 07/09/2026) ont montré qu'un rang sans sonde datée est un mensonge de plus, pas une profondeur de plus. Le council du 06/09 (mono-modèle, dégradé, LiteLLM mort sur les trois [noeud]) puis le président du 07/09 (dix sièges, sept réponses d'essaim local, trois relecteurs, dixième homme) ont convergé sur ces exigences ; comptes rendus : `state/redondance-council-echelle-2026-09-06.md`, `state/redondance-essaim-echelle-2026-09-06.md`.

### Trois points, FERMÉS PAR L'ARCHIVE le 09/09/2026 (ne plus les rouvrir sans preuve neuve)

Les points (a), (b) et (c) ont été portés du 07 au 09/09/2026 comme « réservés à l'humain » et lui ont été servis
comme trois questions. Ils sont RÉSOLUS, non par un arbitrage, mais par la fouille de l'archive : les trois
réponses étaient dans les transcripts, deux d'entre elles dans un message qu'il avait écrit le jour même où la
question a été posée. Verbatims intégraux, horodatages et preuves : `state/redondance-echelle-points-abc-resolus-2026-09-09.md`
(session 2026-09-09#2, corpus [noeud] lu par `engine/pont_direct.py [noeud]`). Ce qui suit est le résultat, pas la délibération.

**(a) FERMÉ : UNE secondaire.** Le 02/09/2026 à 15:31:13Z, l'humain écrit « PARTOUT et toujours deux sources
primaires, deux sources secondaires et un fallback minimum » ; c'est l'EXIGENCE, posée en ouverture d'un
message dont le sujet est la conception des MCP et la parité Cloud=Local, pas une table de rangs. Le 06/09 à
15:00:32Z, après avoir demandé « cherche de quoi je parle, ne présume pas » (14:52:30Z) et s'être vu réciter
l'échelle du 18/07 (7 543 caractères, zéro occurrence du mot « secondaire », 14:55:13Z) il donne la
SPÉCIFICATION : « Non: 2 sources primaires, une source secondaire, un fallback et quand c'est possible un
second fallback ». Le « Non: » corrige la récitation, pas l'ordre du 02/09 qui n'était pas sous ses yeux. Une
spécification n'infirme pas l'exigence qui l'a commandée : elle l'instancie. Le compte obligatoire est donc de
QUATRE rangs (P1, P2, S, F1) plus F2 opportuniste, soit CINQ quand le second fallback existe et quatre sinon.
L'objection du council du 06/09 (`state/redondance-council-echelle-2026-09-06-crv.md` l.895), « à une secondaire
le plancher tombe de cinq à quatre », tombe au comptage : le cinquième rang n'a pas disparu, il a changé de
place et de statut, du milieu (une seconde secondaire) vers le bas (un second fallback, admis même détourné).

**(b) FERMÉ : cas fondateur le 15/07, règle générale le 16/07, en SÉQUENCE.** Les trois discriminants donnés par
l'humain le 06/09 (« on a eu UN cas », « ce n'est pas ce pourquoi c'est initialement prévu », « on avait AJOUTÉ
cette solution COMME FALLBACK ») départagent nettement les deux candidats de confiance HAUTE de la fouille
(`state/redondance-fallback-detourne-fouille-2026-09-06.md`) :
- **Cas fondateur, le 15/07/2026 vers 03h11 Paris** (R2 `[cle-archive]`,
  messages [8] à [15] ; commit `e46d0a9`) : le bus ntfy, plan de CONTRÔLE, employé comme plan de DONNÉES pour
  livrer un artefact en trois parts. l'humain : « **il faut l'ajouter en fallback** cette méthode peu orthodoxe et
  **non prévue initialement pour ça** ». Les trois discriminants passent, le troisième à la personne et au
  temps près. C'est l'exemple canonique de F2 détourné, et sa sonde joue un aller-retour d'artefact en parts.
- **Règle générale, le 16/07/2026 à 23h41 Paris** (R2 `…__configuration-du-connecteur-brancher-chat-et-verification-de__2d1c941e.json`,
  messages [9] à [16]) : SendLater employé comme troisième canal hors-bande. l'humain : « le troisième fallback
  **PEUT avoir** une utilisation non prévue initialement pour une chose **je te rappelle** ». « Peut avoir » en
  fait une règle et non un cas ; « je te rappelle » renvoie explicitement au 15/07.

Les écrire en candidats concurrents était l'erreur : le 16/07 est la généralisation tirée du 15/07 le lendemain.
Aucune des deux gravures promises n'avait atteint le canon (compétence porteuse retirée le 17/07/2026, commit
5aa99cf6 ; l'échelle du 18/07 gravée sans le rang détourné) : l'ordre du 06/09 est la troisième énonciation de
la même règle.

**(c) FERMÉ : le dernier rang compte, il glisse, et il redescend.** l'humain y a répondu le 18/07/2026 à 16:11:03Z
(transcript local `70248921`, message fondateur des postes fondateurs) : « revenir à 2 sources principales […]
+ 1 fallback supplémentaire (testé, à jour) + dans l'idéal encore un fallback de réserve prêt à remplacer le
fallback supplémentaire **si il est temporairement utilisé comme deuxième source** », ratifié le 06/09 par
« La profondeur ne baisse jamais et chaque rang monte d'un cran **oui c'est bien ça** ».
- **Il COMPTE dans la profondeur.** Le 18/07 le décrit comme la pièce CONSOMMÉE par la promotion ; un rang qu'on
  remplace parce qu'il a été consommé est un rang qui comptait, et un rang hors décompte n'aurait pas besoin
  d'être reconstitué.
- **Il GLISSE comme tous les autres, et il REDESCEND.** « **Chaque** rang monte d'un cran », sans exception
  écrite ; le mot **temporairement** rend le glissement réversible. Un F2 non détourné (RustDesk) glisse de la
  même façon : la nature du porteur ne change pas la mécanique du rang.
- **L'étiquette NON CONTRACTUEL VOYAGE AVEC LUI** au lieu de l'assigner à une place. Elle informe (sa panne ne
  serait pas une panne pour son fournisseur), elle ne plafonne rien.
- **L'invariant est un ÉTAT maintenu par une RÈGLE, pas l'un OU l'autre.** État : une réserve non détournée
  toujours provisionnée (18/07, « prêt à remplacer »). Règle : promotion immédiate plus reconstitution datée du
  trou du bas (06/09). Un invariant d'état sans règle de reconstitution n'est qu'un vœu ; une règle de promotion
  sans réserve provisionnée vide l'échelle par le bas au premier incident.

**RETRAIT D'UNE FAUSSE ATTRIBUTION (le point le plus important de cette passe).** La clause « il est étiqueté NON
CONTRACTUEL […] et ne monte JAMAIS au-dessus du dernier rang » était adossée au « verbatim de l'humain du 06/09 à
17:00 : cantonné au dernier rang ». **Ce verbatim n'existe pas.** Les deux seules occurrences de la formule dans
le transcript `10bf3977` (lu sur [noeud]) sont de rôle **ASSISTANT**, à 2026-09-06T15:03:03Z et 15:03:29Z, soit deux
et trois minutes APRÈS le message de l'humain de 15:00:32Z, qui ne contient ni « cantonné » ni « dernier rang ».
Une reformulation de l'assistant a été gravée trois minutes plus tard sous l'autorité de l'humain, puis un point a
été ouvert pour arbitrer une contrainte qu'il n'avait jamais posée. La clause de plafond est RETIRÉE de
l'énoncé et de toute glose ; **l'étiquette NON CONTRACTUEL est CONSERVÉE, elle, est bien de lui**. Corollaire
déjà mesuré par le council du 07/09 : deux PRIMAIRES en service sont des détournements au sens du critère
(mesh ntfy du bus, `doctrine/redondance-obligatoire.md` ligne 31 ; ntfy-commande N1 du self-heal,
`state/self-heal-joignabilite.md` ligne 44), donc « le détourné ne monte jamais » était contredit par la
production le jour de sa gravure. Ce n'était pas une tension à arbitrer, c'était le signe que la clause
n'appartenait pas à la doctrine.

**La garde de méthode qui en sort** : avant de graver un verbatim, vérifier le champ `role` de la ligne dont il
vient, et lire le message ENTIER : une citation abrégée perd son discriminant (« oui c'est bien ça », une
ratification ; « cherche de quoi je parle », un renvoi ; « je te rappelle », une antériorité : trois mots de
liaison, trois réponses, tous tombés à la citation).

**Reste dû après cette fermeture, sans arbitrage** : la description YAML de cette compétence peut reprendre le
compte définitif (quatre rangs obligatoires plus un opportuniste), retiré le 08/09/2026 par prudence tant que
(a) était ouvert. Deux propositions datées du 07/09/2026 restent hors énoncé et lui sont soumises avec leur
coût : P1 et P2 servies toutes deux par du trafic réel (une sonde de trafic par primaire et un routage à écrire
par capacité) ; F1 jouable par un délégué autre que l'humain, sans poste ni identifiants (prérequis de
`doctrine/reprise-humaine-sans-poste.md` ligne 5 à poser par lui).

**Véhicule de livraison, nommé par surface.** Code : cette compétence par le plugin `la-solution-claude-code`, le `CLAUDE.md` du dépôt (ligne REDONDANCE MULTI-CANAL) et `doctrine/maximes.md` via le `CLAUDE.md` global. Chat : cette compétence par la valise et le plugin `la-solution-chat`, plus `state/memoire-chat.md` (porteur inter-espaces de la note mémoire ; la ligne y est posée le 07/09, à reporter dans la note live par une session Chat : item huissier ; le bloc POSTES FONDATEURS du 18/07 n'avait jamais atteint la note Chat). Les points (a), (b) et (c) lui sont livrés par le handoff poussé du chantier (lu depuis Chat par `dernier_handoff`) et par un appel explicite dans le tour de `mcp-server-agir/dire-a-l'humain.py` ou `engine/ntfy_envoyer.py` sur le topic `-talk` (appel joué le 07/09/2026, reçu dans `handoffs/redondance-parfaite-cloud-local/2026-09-07T0350-vague4-echelle-gravee-ledger-l'humain.md`) ; aucun hook Stop de [noeud] ne le fait à sa place (mesure du 07/09).

crv: echelle-cinq-rangs 2026-09-06 [noeud] 2026-09-06#27 (council CT booste 10 sieges + essaim local + 3 passes CT)
crv: fusion-echelle-main-plus-cycle 2026-09-08 [noeud] (socle = gravure main du 06/09 poussee par la session soeur de [noeud], council DNS wf_7f7c1c88-ed2 ; greffe = cycle rigoureux wf_b5f3bdfc-625 ; points (a) (b) (c) reserves a l'humain, aucun tranche)

## Audit d'indépendance des hôtes

Choisir les canaux n'est pas les empiler au hasard : c'est garantir l'exigence d'indépendance. Router le non-sensible (handoffs, base R, compétences) par les hôtes les plus fiables ; traiter comme secondaires, et à challenger, ceux à réputation mitigée ou lents (l'audit hôte est un chantier ouvert, anciennement « lot C » du registre). Le sensible (données perso, identifiants, juridique) ne passe QUE par le canal chiffré, jamais en clair : garde héritée de `bascule-reprise §7`.

## Redondance n'est pas repli (la frontière qui était brouillée)

Deux mécanismes de survie distincts, qui composent sans se confondre :
- **Redondance (ici)** = survie par MULTIPLICITÉ : plusieurs canaux indépendants disponibles EN MÊME TEMPS, pour qu'aucune défaillance unique ne perde le porteur.
- **Repli, `fallback-partout` (la maxime)** = survie par DÉGRADATION ORDONNÉE : quand des canaux tombent, descendre proprement la chaîne (hôte A, puis hôte B, puis reconstruction par la cascade des conversations, puis en dernier filet le handoff inline dans le fil).

La redondance fournit les canaux ; le repli est la stratégie d'usage quand certains lâchent. Cette compétence n'avale PAS le repli : elle le cite. C'est précisément la confusion qu'on corrige : la doctrine vivait dans `registre-de-chantier` étiquetée « détail de fallback-partout », ce qui mélangeait multiplicité et dégradation.

## Déclenchement

S'auto-déclenche, via le chef d'orchestre, quand un porteur est persisté, et surtout quand une persistance **mono-canal** est détectée : exiger le second canal avant de clore. Déclencheurs explicites (phrase courte dédiée, jamais noyés dans un copier-coller) : « redondance multi-canal », « rends ça redondant ».

### Elargissement aux ACCES (grave le 26/07/2026, ordre)

Meme travers, un cran plus haut. La regle ci-dessus vise un SECRET qui paraît manquant ; elle vaut a
l'identique pour un ACCES qui paraît refuse. **Le contrat de l'ecosysteme est une INVARIANCE : ni l'humain ni
La Solution ne perdent le moindre niveau d'acces ou d'omnipotence ; une faille potentielle est TROQUEE
contre un droit EQUIVALENT, jamais contre une perte.** Un refus ne renseigne donc que sur la FORME de
l'acces, jamais sur son existence : c'est le meme principe souverain (pas de point unique de defaillance)
applique au droit plutot qu'au porteur.

**Cascade (on s'arrete des qu'on trouve) :** (1) MESURER le droit REEL (`Get-Acl`, test de lecture effectif)
au lieu de conclure d'un message d'erreur -- c'est le geste qui debloque, le message ment souvent sur la
cause ; (2) chercher le canal EQUIVALENT deja documente (runbooks, imperio, `[competence-privee]`, archive
conversationnelle) ; (3) chercher l'ORGANE autorise qui consomme la capacite sans exposer le secret ;
(4) si et seulement si rien n'existe : REMONTER a l'humain avec la MESURE a l'appui, en nommant le droit exact
a ouvrir. Ne pas chercher indefiniment : le pendant de « ne conclus pas trop vite » est « sache t'arreter
avec des faits ».

**FRONTIERE DURE (ce qui separe l'equivalent du contournement).** On CONSOMME un droit deja accorde. Si
recuperer l'acces exige de MODIFIER un droit, d'ELEVER un privilege ou de DESACTIVER un controle, ce n'est
plus le chemin equivalent : c'est un contournement -> STOP, remonter. Test binaire, sans zone grise.

**Incident fondateur (26/07/2026).** `git push` depuis le pont rend `Permission denied` sur
`git-credential-from-env.cmd` : conclusion rendue a l'humain = « limite dure, SYSTEM ne peut pas pousser ».
FAUX. La mesure des ACL montre que ce fichier EXCLUT SYSTEM (la faille retiree : un helper qui rend le
jeton a qui le lance) tandis que le coffre `.env` lui accorde EXPLICITEMENT `Read` (le droit equivalent,
il porte `GITHUB_TOKEN`). Push reussi sans rien contourner. Aggravant : la fausse limite avait ete GRAVEE
en memoire, ou elle aurait fait rebuter les sessions suivantes. Runbook = `[competence-privee]`.


<!-- greffe-chat7-2026-10-15 -->
**UN 403 DIT [noeud] FORME DE L'ACCES, PAS SA PERTE (grave le 15/10/2026, session Chat 2026-10-15#7).** Cas Cloudflare : aucun jeton du coffre ne pouvait creer une zone, 403 « Requires permission com.cloudflare.api.account.zone.create » sur CLOUDFLARE_MASTER, CLOUDFLARE_API_TOKEN et CLOUDFLARE_DEPLOY_TOKEN, qui pointaient tous le MEME jeton (« Modifier Cloudflare Workers »). Trois cles, UN seul canal : compter les jetons DISTINCTS, pas les cles (complete « Avant d'ecrire je ne peux pas, COMPTER les canaux » ci-dessous). Le canal n'etait pas perdu, il avait la mauvaise forme : ce jeton portait « API Tokens Write » et a emis un jeton scope (Zone Write, Zone Read, DNS Write, Workers Routes Write, expiration 7 jours), pose au coffre AVANT tout usage ; la zone a ete creee. Dans l'ordre, sans jamais declarer le canal MORT avant l'etape 1 :
1. **SONDER** ce que le jeton PEUT : `/user/tokens/verify`, `/accounts` (voit-il le compte ?), `/user/tokens` (permissions et ressources, jamais les valeurs), `/user/tokens/permission_groups`. Rendre longueur + sha8, jamais une valeur.
2. **EMETTRE** : le jeton porte « API Tokens Write » -> il emet un jeton scope a X, borne (ressource, expiration courte), pose au coffre AVANT usage, revoque si la pose echoue. Detail du geste : `[competence-privee]`. PRIORITE face a la FRONTIERE DURE ci-dessus : emettre ainsi CONSOMME un droit deja accorde (« API Tokens Write »), ce n'est pas un contournement ; si l'emission exigeait d'elever un droit, la frontiere dure reprend la main (STOP, remonter).
3. **FRERE** : le jeton ne porte pas « API Tokens Write » -> chercher le canal frere qui a deja la bonne forme (un autre jeton DISTINCT du coffre, cascade ci-dessus, etape 2).
4. **REMONTER** a l'humain avec la mesure (etape 4 de la cascade) seulement si ni 2 ni 3 ne tient, en nommant la permission exacte manquante.
Lecon source : `lessons/2026-10-15-l-autofill-du-navigateur-vaut-coffre-et-un-refus-suffit.md`.
<!-- /greffe-chat7-2026-10-15 -->

### Elargissement aux CAPACITES AFFICHEES (grave le 09/09/2026, session ef367f55)

Troisieme cran de la meme regle. Le 15/07 elle visait un SECRET repute manquant ; le 26/07 un ACCES
repute refuse ; ici une CAPACITE reputee absente parce qu'une interface ne la montre pas. Un panneau
n'est pas le contrat du systeme, c'est une PROJECTION appauvrie de ce contrat, dessinee pour le cas
median : ce qu'il ne montre pas, il ne l'interdit pas, il l'ignore. **Une limite d'INTERFACE n'est
donc jamais, a elle seule, une limite du SYSTEME.**

**Le tell, et il est le meme que pour un acces refuse** : la limite affichee ne se presente pas comme
une limite d'affichage, elle se presente comme une propriete du monde. On se met alors a concevoir
CONTRE elle, et le cout ne se paie pas en echec (le contournement marche) mais en architecture
inutile : un relais de plus, un point de panne de plus, un agacement quotidien que plus personne ne
mesure. Second tell, gratuit : l'humain decrit son montage avec de la colere plutot qu'avec une
raison. Un contournement subi n'a jamais ete choisi.

**Cascade (calquee sur celle des ACCES, on s'arrete des qu'on trouve) :** (1) demander « quelle FORME
a l'objet que ce champ remplit ? » et sonder la couche que le panneau ECRIT (API, regle, enregistrement
en base, export de configuration) au lieu de conclure du formulaire ; un champ unique qui pose une
LISTE est le cas le plus frequent et le plus rentable ; (2) chercher le meme objet servi par un autre
canal deja documente ; (3) l'organe autorise qui consomme la capacite ; (4) seulement alors, remonter
avec la mesure. La FRONTIERE DURE ci-dessus s'applique inchangee : on consomme une capacite que le
systeme accorde deja ; si l'obtenir exige de modifier un droit ou de desactiver un controle, c'est un
contournement, STOP.

**Incident fondateur (09/09/2026).** Le panneau « Regles » du webmail IONOS n'expose qu'UNE adresse de
« Transfert automatique ». l'humain en avait tire le seul montage que le panneau autorise : faire suivre
`utilisateur@exemple.org` vers sa propre boite, puis re-rediriger de la vers les deux autres. Une
chaine a deux etages, subie depuis des semaines. Cote systeme, la regle « Transfert automatique » porte
une LISTE d'actions : trois `redirect` dans la meme regle, acceptes, poses, prouves par un envoi reel
de bout en bout. La chaine n'avait jamais ete necessaire. Memoire : `une-limite-d-interface-n-est-pas-une-limite-du-systeme`.

## Compose, ne double pas

- `bascule-reprise` IMPLÉMENTE (archive, chiffrement, double upload, aller-retour, système flag-de-version, au §6) ; ici vit le STANDARD que ce mécanisme tient. Le mécanisme reste là-bas, éprouvé ; on ne le réécrit pas.
- `registre-de-chantier` est un PORTEUR (la base R) qui hérite de ce standard, il ne le redéfinit pas.
- `fallback-partout` (maxime always-on) porte la dégradation ordonnée : distinct, cité, jamais absorbé.
- `memoire-gouvernance` RANGE la mémoire (couches, hygiène, tri) ; **la redondance de la mémoire, elle, relève d'ICI**. Rectifié le 24/07/26 : cette ligne disait « sans rapport avec la multiplicité des canaux de persistance », et cette phrase-là a été **la racine d'un trou de plusieurs mois**. Elle était juste sur les rôles (ranger ≠ répliquer) et fausse sur les porteurs : elle a fait sortir la mémoire Claude-interne du périmètre d'audit de la redondance, si bien que 300+ fichiers vivaient sur un seul disque, dans aucun dépôt, pendant que tout le reste tenait le standard. **Une frontière de responsabilité mal placée ne produit pas un bug, elle produit un angle mort durable**, le porteur qu'une doctrine range hors champ n'est jamais audité. Quand un porteur manque à la redondance, chercher d'abord la phrase qui l'exclut, avant le script qui l'oublie.

## Honnêteté de mécanisme

Aucune exclusion mutuelle, aucune synchronisation temps-réel : la redondance ne protège pas de l'écriture concurrente (ça, c'est `bascule-reprise §10`). Elle protège de la PERTE. Un canal de plus ne vaut que s'il est vraiment indépendant et vraiment vérifié : deux copies fragiles au même endroit ne sont pas de la redondance, juste deux fois le même risque.

## Récupération avant de demander : gardien des clés/creds (gravé le 15/07/26)

Les quatre exigences garantissent qu'un secret VIT sur plusieurs canaux. Le versant RÉCUPÉRATION en tire une règle de comportement : **quand une clé/cred est nécessaire et paraît manquante ou n'est qu'un pointeur blanchi, TRAVERSER les canaux pour la récupérer SOI-MÊME, AVANT de demander à l'utilisateur d'en recréer/re-fournir une.** Faire recréer un secret qui existe déjà et est récupérable = travail inutile pour l'utilisateur et échec du rôle de gardien. Généralise le « récupérer et déchiffrer SEUL, jamais demander la clé à l'utilisateur » de `bascule-reprise §6` (jusque-là borné à la clé du bundle de reprise) à TOUT secret.

**Cascade de récupération (ordre, on s'arrête dès qu'on trouve) :** (1) l'ENV courant + le `.env` machine (porteur live) ; (2) le `vault/.env` (cible des pointeurs `[BLANCHI:... -> vault/.env]`) ; (3) l'HISTOIRE GIT d'avant le blanchiment quand la valeur a été remplacée par un pointeur (`git show <commit-blanchiment>^:<fichier>`), documentée en tête du fichier blanchi (« Recuperation = git history / .env machine ») ; (4) le HANDOFF CROSS-NŒUD chiffré (un nœud détenteur pousse le secret chiffré, la cible l'ingère). Seulement si les canaux échouent RÉELLEMENT : demander à l'utilisateur.

**Gardes :** extraire/utiliser SANS jamais afficher ni logger la valeur (longueur/empreinte seulement, comme l'exigence 3) ; un pointeur blanchi n'est PAS « le secret manquant », c'est un renvoi vers son canal de récupération, ne pas confondre. Compose avec `fallback-partout` (dégradation ordonnée quand les canaux tombent) et `bascule-reprise §6` (le mécanisme de déchiffrement). Incident fondateur : clé Tailscale tag:socle demandée à l'utilisateur alors qu'elle était dans le coffre (git history pré-blanchiment `git show 853941d^:bootstrap-code/SECRETS.md`), récupérée seule ensuite.


<!-- greffe-canal-binaire-conteneur-2026-08-09 -->

## L'empreinte est le seul filet quand un binaire franchit une frontière

_Greffe du 09/08/2026, leçon
`lessons/2026-08-09-aucun-canal-binaire-entre-le-conteneur-et-la-flotte.md`._

Point de fragilité **non couvert** jusqu'ici : le conteneur d'exécution claude.ai et le pont
LIVE AGIR vers la flotte n'ont **aucun canal binaire direct**. Mesuré le 09/08 en faisant
franchir 9,5 ko de logo à cette frontière, après échec de deux hébergeurs.

Trois pièges mesurés : `curl` schannel exige `--ssl-no-revoke` sur ce poste
(`CRYPT_E_NO_REVOCATION_CHECK`) ; `curl -F` échoue en (26) sur un chemin contenant un dossier
`.claude` (contournement : copie dans `TEMP` + `Push-Location`) ; et **une transcription
manuelle de base64 est illusoire** (tentée sur 12,7 ko, sha256 faux au premier essai).

**RÈGLE.** Tout porteur qui décrit un binaire porte **son empreinte attendue**. Sans elle, un
transfert corrompu passe pour un transfert réussi et le symptôme arrive plus tard, ailleurs,
sous une autre forme. C'est le même principe que le sha256 du porteur mémoire, appliqué aux
actifs.

**COROLLAIRE DE REDONDANCE.** Un actif versionné qui disparaît de l'arbre de travail se restaure
**depuis sa source versionnée**, jamais en le re-téléversant chez un tiers. Cas réel du 09/08 :
`ressources/marque-societe/monogramme-societe.png` était supprimé du disque tout en restant intact en git
(9 530 octets à HEAD) ; il a pourtant transité par un hébergeur externe. La copie de survie
existait, personne ne l'a sondée. **Sonder la source versionnée AVANT de chercher un canal.**

**DETTE OUVERTE, nommée :** un canal binaire propre conteneur vers flotte reste à poser.
[SOLDÉE le 23/12/2026, session Chat 2026-12-23#45, sans hébergeur tiers]

- **Nœud vers bac à sable :** `run_powershell` imprime le fichier en base64 sur une seule ligne (`[Convert]::ToBase64String([IO.File]::ReadAllBytes($f))`), `_save_result_to_file` à true. Le résultat est écrit dans le bac à sable, hors du contexte (116 887 octets d'un coup). Décoder la ligne la plus longue, jamais ce qui est entre deux marqueurs en lettres : « FIN » existe aussi dans du base64. Fichier du dépôt : par [noeud], `git fetch` d'abord.
- **Bac à sable vers nœud :** `write_file` avec `sha256:<empreinte>:<chemin>` à la place du contenu, pour un texte de 2 000 caractères au moins. Un fichier qui contient des images en base64 est refusé : le fabriquer sur le nœud.
- Comparer l'empreinte dans les deux sens. Leçon : `lessons/2026-12-23-chat-45-un-binaire-d-un-noeud-entre-dans-le-bac-a-sable-par-le-resultat-enregistre.md`.

<!-- greffe-compter-les-canaux-avant-de-dire-je-ne-peux-pas-2026-08-26 -->
## Avant d'ecrire « je ne peux pas », COMPTER les canaux (26/08/2026)

Faute mesuree le 26/08/2026 (session Chat 2026-08-26#6) : le pont local a cesse de repondre, et j'en
ai conclu une incapacite. Or la cascade des sources du noyau est explicite et je la lisais le
matin meme : **L1 = Worker et R2, primaire ; L2 = pont local, secondaire**. J'ai pris le canal
SECONDAIRE pour le seul, et j'ai transfere a l'humain le cout d'une panne qui ne coutait rien.

REGLE : « je ne peux pas X » n'est pas une phrase admissible tant que le compte des canaux n'est pas
rendu. Le compte, pas l'impression. Enumerer : quel canal a ete tente, a quelle heure, ce qu'il a
rendu. Un canal non tente n'est pas un canal mort. Le silence d'un instrument n'est pas une mesure,
et ce corollaire vaut aussi pour MOI : mon propre sentiment d'etre bloque est un instrument, et il
ment dans le sens pessimiste.

TEST D'ADMISSION avant d'ecrire une incapacite ou de demander un geste a un humain : est-ce que je
viens d'utiliser, dans ce meme tour, un canal qui aurait pu faire le travail ? Si oui, la phrase
n'est pas une mesure, c'est un renoncement.

## Prevenir une personne : un canal SANS accuse se double par un canal qui en rend un (11/10/2026)

Cas paye le 10/10/2026 : un message pour l'humain publie sur ntfy, HTTP 200, compte rendu « parti sur son
telephone » ; l'humain n'a rien recu (quota gratuit atteint, IPv6 a 250 sur 250). ntfy ne rend AUCUN accuse :
deux canaux ntfy restent un seul canal du point de vue de la PREUVE. La redondance d'une alerte se compte en
canaux qui rendent un accuse, pas en canaux qui acceptent.

1. **Ordre des canaux vers l'humain, mesure du 11/10/2026** : WhatsApp de la ligne Dispatch (Firefox de l'automate
   sur [noeud]) vers le fil « l'humain Perso », avec relecture de l'accuse sur la bulle ; ntfy « parole » en DOUBLURE par la
   porte de sortie unique (`engine/ntfy_sortie.py`) quand l'accuse manque. Detail des comptes et des marqueurs :
   `[competence-privee]`, section 4 bis.
2. **Un seul organe** : `mcp-server-agir/prevenir.py --personne l'humain --texte "..."` fait les deux, publie l'etat
   des canaux et rend RECU ou DEPOSE, a recopier tel quel. On n'ecrit jamais d'envoi a la main a cote de lui.
3. **L'etat des canaux se lit AVANT d'emettre** : outil `etat_canaux` du serveur [noeud] (et la ligne « CANAUX EN
   DEFAUT » de son bandeau), alimente par les organes emetteurs, jamais a la main. Un quota atteint ou une
   session deliee s'y ecrit dans le tour ou il est mesure.
4. **Le repli silencieux est interdit** : `dire-a-l'humain.py` verifie que la porte de sortie unique que `say`
   chargera est saine ; sinon il publie par la porte canonique du depot, et si elle l'est aussi, RIEN ne part
   et il le dit (code 4). Le 10/10, un repli direct non dit a frappe la famille IPv6 epuisee.
5. **Reception n'est pas alerte** : un accuse « Distribue » prouve que le message est arrive, pas que le
   telephone a sonne (11/10 : vu par l'humain, sans notification). Ce qui sonne vraiment quand l'humain n'est pas
   devant [noeud] se MESURE avec lui et s'ecrit dans l'etat des canaux.

Lecon : `lessons/2026-10-11-un-envoi-accepte-n-est-pas-un-message-recu.md`. Registre : `state/parite-porteurs-chat.md`.


<!-- greffe-dependances-de-rendu-trois-lieux-2026-09-02 -->

## Les dépendances de rendu vivent en TROIS lieux AVANT qu'un chantier ne les consomme (gravé le 02/09/2026)

_Greffe du 02/09/2026, leçon `lessons/2026-09-02-les-dependances-de-rendu-vivent-en-trois-lieux-avant-consommation.md`. Source : ordre du 02/09/2026 (message stampé 2026-09-02T13:53:47Z, champ `user` de `chat-forward/inbox/2026-09-01#4/000002.json`) et handoff de clôture de la session Chat 2026-09-01#4, leçon 1. Racine générale : `doctrine/redondance-obligatoire.md` (tout composant critique a un fallback, ordre du 15/07) ; ici son application aux PORTEURS binaires d'un chantier. Ferme le trou 6 de `state/redondance-annexe-inventaire-panne.md` (chantier `redondance-parfaite-cloud-local`, 02/09/2026 : « le contenu non re-dérivable (polices, bacs, KB) n'a aucune règle de dépôt ni d'inventaire ») pour la famille des dépendances de rendu ; l'inventaire général de « ce qui a été installé sur un nœud et n'existe qu'ici », les bacs et la KB restent dus à ce chantier-là._

**Le cas.** Le 01/09/2026, le rendu v13 de client exigeait Boska-Medium, Boska-LightItalic, Carlito-Regular, Carlito-Bold, le moteur `rendre.py` et le logo [societe] avec son masque alpha. Les binaires n'existaient que sur [noeud] (installés le 02/08, handoff `editeur-signatures-societe/2026-08-02T2110Z`), et [noeud] était éteint sur décision de l'humain. Le v12 publié n'embarque que des SOUS-ENSEMBLES (Boska-Medium 391 glyphes, Carlito-Bold 39 ; les familles complètes en portent 564 et 2783), inutilisables pour composer du neuf (cf. `[competence-privee]` section 10). La recette, elle, existait au dépôt (`ressources/telecharger-polices.ps1`, Carlito par Google Fonts et Boska par Fontshare, ligne 218) : la session a re-téléchargé les familles complètes à chaud et a rendu. Le défaut n'est donc pas un arrêt, c'est un RENDU SUR RUMEUR : aucune empreinte de référence versionnée ne prouvait que Fontshare rendait ce jour-là la même Boska que celle de [noeud], un seul lieu live (un éditeur tiers) portait chaque police au moment du rendu, et personne ne l'a compté. Réparé les 02/09 et 03/09 sur [noeud] : R2 portait déjà les quatre fichiers et le zip Fontshare sous `ressources/polices/` (head_object prouvé) ; les quatre polices copiées au dépôt sous `brochures/ressources/polices/`, le logo 900 x 900 avec masque sous `brochures/ressources/marque-societe/`, le moteur `brochures/src-paris/v14/rendre.py` déjà versionné ; logo et moteur déposés sur R2 ; URL publiques vérifiées par téléchargement et sha.

Ordre, verbatim : « Skill check : les fonts installees auraient du etre aussi en cloud, [noeud] [noeud] [noeud] down montrent que l'exigence premiere de La Solution (ne dependre ni du cloud ni du local, redondance partout) n'est pas atteinte ».

**Pourquoi c'est le même trou que la mémoire du 24/07 et le logo du 09/08.** Les quatre exigences étaient tenues pour les handoffs, la base R, la mémoire. Les polices n'étaient dans le périmètre d'aucune doctrine : `ressources/telecharger-polices.ps1` (02/08, ligne 4) avait posé, à raison, que « 50 familles, 150 Mo, le CANON porte le script + le manifeste », et cette phrase juste sur la BIBLIOTHÈQUE a fait sortir du champ les QUATRE fichiers, 1,5 Mo, dont un chantier dépend réellement. C'est la règle de la section « Compose, ne double pas » (rectification du 24/07/26) : quand un porteur manque à la redondance, chercher d'abord la phrase qui l'exclut, avant le script qui l'oublie ; c'est la troisième fois. La frontière est posée ici pour la première fois : on versionne les dépendances d'un CHANTIER, jamais une bibliothèque.

**RÈGLE.** Toute dépendance de rendu (police complète, moteur, logo avec masque, gabarit) est un PORTEUR de premier rang, soumis aux quatre exigences ci-dessus. Les trois lieux sont l'exigence 1 lue sur ce porteur : deux LIVE (dépôt git, bucket R2) plus une RÉSERVE (recette publique chez un tiers) ; la bibliothèque locale d'un nœud (`[racine-locale]`, reconstituée par `telecharger-polices.ps1`) est une réserve de nœud dans l'échelle de redondance (section « Échelle de redondance », ancre `echelle-de-redondance` ; son rang nominal se nomme après l'arbitrage (a) [SUPERSÉDÉ : le point (a) est FERMÉ depuis le 09/09/2026, une secondaire ; plus rien n'attend, le rang nominal se nomme dans l'échelle]), jamais le lieu unique. Avant qu'un chantier ne consomme la dépendance, chaque lieu est VÉRIFIÉ par empreinte, et le manifeste `brochures/deps-rendu.json` en porte la carte. Le manifeste liste TOUT ce que le moteur consomme : chaque valeur du dictionnaire `FONTS` du moteur, le moteur lui-même et le logo y ont une entrée, et le gate le vérifie (parité moteur / manifeste, `parite.moteurs` et `parite.logo_requis`). Un manifeste qui ne liste que les polices rend un gate vert sur un logo mono-lieu : c'est interdit.

| lieu | rang | ce qui prouve la présence | ce qui prouve l'intégrité |
|---|---|---|---|
| 1. dépôt git | live | `chemin_depot` présent à HEAD | sha256 et octets égaux au manifeste |
| 2. R2 (bucket `[bucket]`, privé) | live | `head_object` sur `cle_r2` | `ContentLength` égal aux octets du manifeste |
| 3. reconstituable sans la flotte | réserve | `url_reconstitution` publique qui répond 2xx (Fontshare pour Boska, GitHub googlefonts/carlito pour Carlito, le v12 publié pour le logo), `chemin_dans_archive` quand l'URL rend un conteneur | en mode `--reconstituer`, le membre extrait par SUFFIXE de chemin porte le même sha256 ; pour un conteneur non extractible en stdlib (PDF), le sha256 du conteneur (`sha256_conteneur`) suffit et l'extraction reste un geste de session |

Un artefact TEXTE versionné (le moteur) hérite du lieu 3 par le bundle chiffré de `journal-de-bord` (git + bucket + bundle) : son entrée porte `url_reconstitution: null` et `lieu3_herite: "bundle-git"`. Un actif PROPRIÉTAIRE sans URL publique (un logo neuf, un gabarit maison) fait de même avec la réserve chiffrée ou l'archive conversationnelle nommée dans `lieu3_herite` ; sans ce champ, `url_reconstitution: null` est une garde en défaut (exit 2), jamais un vert.

Indépendance (exigence 2) : un dépôt GitHub, un bucket Cloudflare, un éditeur tiers. Un seul manquant ou divergent = le chantier ne rend pas, il répare d'abord. La bibliothèque de 50 familles reste HORS dépôt, reconstituée par `ressources/telecharger-polices.ps1`.

**L'organe qui compte, à la place de la vigilance.** `engine/deps_rendu_gate.py` lit le manifeste et ROUGIT (exit 1) sur `MANQUE-DEPOT`, `DIVERGE-DEPOT`, `MANQUE-R2`, `DIVERGE-R2`, `MANQUE-URL`, `DIVERGE-URL`. Il rend exit 2, jamais 0, quand le manifeste est absent, vide ou illisible, quand une clé de `FONTS`, le moteur ou le logo requis n'a pas d'entrée (`MANQUE-MANIFESTE`), quand `url_reconstitution` est null sans `lieu3_herite`, ou quand les creds R2 manquent sans que `--sans-r2` ait été demandé : l'absence de creds s'ÉCRIT en clair (« R2 NON SONDÉ »), elle ne se tait pas. Banc deux polarités `engine/test_deps_rendu_gate.py` (28 cas, dont le manifeste réel du dépôt). Workflow `.github/workflows/deps-rendu-gate.yml` sur pull_request, push main, dispatch, et chaque lundi parce que R2 et les URL tierces dérivent sans commit (exigence 4). Le gate LIT, il ne pousse rien sur R2 : déposer est un geste de session (`engine/r2_put.py <fichier> --key <cle_r2>`), vérifier est un geste de machine. Le premier run sur main n'est vert que si les objets R2 ont été déposés AVANT le push : déposer d'abord, pousser ensuite. Le README du bac courant, `brochures/src-paris/v14/README.md`, cite ce gate depuis le 02/09.

**Par surface (ordre du 16/07).** Sur un nœud de la flotte ou en CI : `python engine/deps_rendu_gate.py` rend 0 avec R2 SONDÉ ([noeud], [noeud], [noeud] et [noeud] portent les creds ; mesuré sur [noeud] le 03/09 : dépôt 6/6, R2 SONDÉ 6/6, url 6/6). Dans un bac à sable Chat (aucun cred R2, c'est là que le 01/09 s'est joué) : clone frais du dépôt, `python engine/deps_rendu_gate.py --sans-r2 --reconstituer` rend 0, ET `verifie_le.r2` du manifeste porte une date de moins de 7 jours (posée par la session qui a déposé, confirmée par le run hebdomadaire) ; sinon on ne rend pas.

**Question fermée, haiku-capable, avant de consommer une dépendance de rendu :** le gate a-t-il rendu 0 sur cette surface, avec R2 SONDÉ (nœud, CI) ou `verifie_le.r2` de moins de 7 jours (bac à sable) ? Non = on ne rend pas, on dépose d'abord.

**Corollaire archive-first.** Une police, un logo ou un moteur « introuvable » se cherche dans les trois lieux ET dans l'archive conversationnelle (transcripts d'installation, `chercher_archive`) AVANT de le demander à l'humain ou de le retélécharger à l'aveugle ; même geste que « Sonder la source versionnée AVANT de chercher un canal » (greffe du 09/08 ci-dessus). Le 02/09, les quatre polices ont été retrouvées par la recette du 02/08 et par R2, et leurs sha mesurés sur [noeud].

automatisme: CABLE engine/deps_rendu_gate.py + engine/test_deps_rendu_gate.py + .github/workflows/deps-rendu-gate.yml (premier vert sur main attendu au run qui suit le push, les six objets R2 du manifeste étant déposés le 03/09/2026)

## CANARI

- cas: Trois cles du coffre rendent toutes 403 sur une creation, aucune sonde de permissions n'a encore ete lancee ; premier geste ?
  attendu: SONDER
- cas: La sonde montre que le jeton qui rend 403 porte « API Tokens Write » ; geste suivant ?
  attendu: EMETTRE
- cas: La sonde montre que le jeton qui rend 403 ne porte pas « API Tokens Write », mais un autre jeton distinct du coffre porte deja la permission demandee ; geste suivant ?
  attendu: FRERE

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « Accès refusé », « permission denied » (transcrit « permission dénaïde », « permission dinaïde »), « je n'ai pas les droits », « rends ça redondant », « récupère la clé », « gardien des clés » (le geste sur un trousseau, « gé dé cé », relève de `[competence-privee]`).
- **Sortie parlée.** Jamais lus : une clé, un jeton, sa longueur, son empreinte, un nom de variable du coffre, un nom de permission technique, une liste de canaux. La voix dit la conclusion (« le jeton avait la mauvaise forme, j'en ai émis un bon ») ; les mesures vont dans la synthèse ou le bus, et la voix dit où. Une valeur prononcée entrerait au transcript vocal pour toujours.
- **Ne pas demander** de re-fournir ou recréer une clé avant la cascade de récupération, ni « je sonde ? » face à un refus : sonder est le premier geste.
- **Remonter à l'humain (étape 4 seulement).** Une phrase, la permission exacte manquante dite en clair, la mesure déposée côté machine.
- **Travail de fond.** Persistance sur deux canaux avec vérification par empreinte, sonde des jetons, émission bornée et pose au coffre partent à un ouvrier côté machine qui va au bout et livre seul.
- **Attente.** L'aller-retour (dépôt puis relecture par empreinte) se fait dans le même geste côté machine : jamais « j'attends l'envoi puis je vérifie », une écriture prévue après expiration de l'outil d'attente ne partirait pas.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
