---
name: parallelisation-write-scope
portee: ouverte
description: "Parallélisation par WRITE-SCOPE DISJOINT : méthode haiku-capable pour mener un chantier à plusieurs agents ou sessions sans conflit. Le facteur limitant n'est pas le nombre d'ouvriers, c'est le nombre de FICHIERS distincts. 11 gestes déterministes : inventorier AVANT d'écrire, critique de complétude obligatoire (items manqués, statuts FAIT non prouvés, carte des collisions), compter les items PAR FICHIER car le plus réclamé est le goulot SÉQUENTIEL, un fichier = UN propriétaire, N fronts = N worktrees, banc qui ROUGIT sur le code d'avant, compte honnête X sur Y. S'AUTO-DÉCLENCHE dès qu'on envisage de paralléliser, de lancer plusieurs agents ou sessions, ou de découper un chantier de plus de deux tranches. DÉCLENCHEURS : 'parallélise', 'plusieurs sessions en parallèle', 'découpe le chantier', 'carte des collisions', 'write-scope', 'raïte scope'. Jamais noyé dans un copier-coller. COMPOSE : cycle-rigoureux-verification, registre-de-chantier."
---

# Parallélisation par write-scope disjoint

Ordre du 25/07/2026. Paire du sceau (G7) avec la leçon `lessons/2026-07-25-paralleliser-par-write-scope-disjoint.md`. Passages retirés : `historique.md`.

## Le principe, en une phrase

Le budget de parallélisme d'un chantier est le nombre de zones d'écriture **disjointes**, pas le nombre d'ouvriers ; il ne se connaît qu'**après** inventaire et n'a aucun rapport avec le découpage fonctionnel du cahier des charges.

## Le protocole : 11 gestes déterministes

Chaque geste est une question **binaire** à réponse mécanique (haiku-capable ; contrat : `state/haiku-capable-gate.md`).

1. **Ne rien écrire avant d'avoir inventorié.** Découper le chantier en tranches fonctionnelles et lancer **un auditeur en lecture seule par tranche**, en parallèle. Contrôle : un seul agent d'écriture lancé avant la carte des collisions invalide la passe.
2. **Chaque auditeur rend un schéma, jamais de la prose.** Par item : `id`, `titre`, `statut` (FAIT / PARTIEL / PAS_FAIT / INCONNU), `preuve` (fichier plus ligne, ou banc nommé), `reste`, `dependances`, `effort`, `write_scope`. Contrôle : un champ vide est un item non audité.
3. **`write_scope` est le champ décisif.** La liste des fichiers touchés, pas l'effort ni le thème, dit ce qui peut aller en parallèle.
4. **Critique de complétude obligatoire.** Un agent de plus relit les briefs **ligne par ligne** contre l'inventaire et rend : (a) les items manquants, (b) les statuts FAIT dont la preuve ne prouve pas ce qu'elle prétend (présence au dépôt confondue avec déploiement, banc vert confondu avec preuve sur appareil réel), (c) la **carte des collisions** = tout fichier réclamé par 2 items ou plus.
5. **Compter les items par fichier. Le fichier le plus réclamé est le goulot, et il est séquentiel.**
6. **Un fichier = un propriétaire**, nommé explicitement dans le brief de chaque agent, avec la liste de ce qu'il ne doit **pas** toucher. Les fronts sont les classes d'équivalence du `write_scope`, pas les chapitres du cahier des charges.
7. **N fronts = N worktrees.** Chaque front vit dans son worktree `../l-<C>-wt` ; pour pousser, en boucle bornée : `git merge --ff-only origin/main`, puis `git add` de chemins explicites (jamais `-A`), puis `git push origin HEAD:main`. Ne plus rebaser (règle en vigueur : CLAUDE.md du dépôt, puce WORKTREE, et `~/.claude/CLAUDE.md`, puce CLÔTURE DE PARITÉ et section WORKTREES). Jamais d'écriture dans l'arbre partagé.
8. **Chaque correctif porte son banc qui rougit sur le code d'avant.** Un banc vert qui ne peut pas rougir ne prouve rien ; le rejouer contre la copie d'avant est le seul contrôle qui vaille.
9. **Compte honnête en sortie** : « X sur Y », avec la liste **nominative et datée** du reste, jamais une couverture annoncée et fausse. Ce compte se prend **sur pièces**, jamais sur les identifiants rendus au lancement : lancé n'est pas livré. Deux passes, dans cet ordre : **(a)** chercher le rendu **là où la consigne a envoyé le fil**, son worktree et sa branche, jamais la seule branche principale (et l'arbre partagé non commité) ; **(b)** chercher aussi par **empreinte de nom** (un fil livre souvent sous un autre nom). Un fil n'est déclaré sans livraison que si les deux passes échouent. Ne jamais juger une vague sur un registre d'agents.
10. **Un fil qui a fini son tour ne repart pas tout seul : prévoir qui le relance.** Le fil **dépose** son état à sa limite, et un tiers **persistant** (tâche planifiée, démon) le ramasse et lance le successeur en lui **injectant** cet état. Une phrase de reprise sans véhicule d'injection n'existe sur aucune surface. La preuve du relais s'écrit **côté consommation**, par le successeur à son premier geste, jamais par le prédécesseur.
11. **Un pilote s'épuise de ce qu'il supervise : son troupeau s'inscrit au LANCEMENT, et il lègue la COMMANDE de relevé, jamais le relevé.** Contrôle **binaire** : ce fil a-t-il sa ligne dans le fichier de vague **dans le tour où on l'a lancé**, et la passation porte-t-elle (a) le chemin de ce fichier et (b) la commande qui le rejoue ? Sinon elle est incomplète. Superviser consomme la même ressource que produire : la bascule du pilote est la **fin normale d'une vague réussie**.
    **(a) La bascule du pilote ne se négocie avec aucun ouvrier** (arbitrage l'humain du 04/08 : héritage à chaud, le successeur relève les vivants lui-même).
    **(b) On n'hérite pas de FILS, on hérite de WORKTREES SALES.** Registre d'agents, `controle_mission.py` (références git seules) et transcripts (indexés par le cwd de l'ouvrier) peuvent dire « rien » sur un fil vivant. La seule commande qui voit tout : `git worktree list --porcelain` puis `git -C <wt> status --porcelain` sur chacun. **Avant d'écrire dans un organe pendant une vague, sonder si un worktree sale le touche déjà.**
    **(c) Un « VIVANT » hérité est une BORNE HAUTE, un « LIVRÉ » hérité est un FAIT.** Le successeur RELÈVE avant de lire le moindre verdict hérité : `python engine/boucle/controle_mission.py --repo <repo> --fils state/vague-<date>.json --json`. Une liste d'états sans la commande qui la régénère est **pire qu'une liste absente**.
    **Tell** : bascule datée par un tiers (« dès qu'ils ont fini ») ; liste d'identifiants au présent sans la sortie de commande qui l'a produite ; pilote proche de son plafond qui FAIT le travail d'un ouvrier en attendant. Leçon : `lessons/2026-08-04-un-superviseur-s-epuise-de-ce-qu-il-supervise.md`.

### Avant de lancer un ouvrier : trois renvois

S'appliquent aux gestes 7, 9, 10 et 11 et à la Porte 0 bis.

- **Pilote en session `claude -p` : clause [AVANT-PLAN].** Sous `claude -p`, ni Workflow, ni Monitor, ni `run_in_background` : le processus sort à la fin du tour et tue tout arrière-plan. Sous-agents synchrones permis ; le tour ne finit qu'une fois la livraison faite et prouvée. Source : constante `AVANT_PLAN` de `engine/fleet/marge_noeuds.py`, ajoutée d'office par `clauses_obligatoires`.
- **Plafond d'usage du compte.** Un ouvrier arrêté par ce plafond (`FIN rc=1`) perd ce qu'il n'a pas poussé : chaque ouvrier pousse sur main après chaque geste fini et validé, et on lance deux ou trois ouvriers à la fois par compte, pas davantage. Source : `skills/spawn-cli-autonome/SKILL.md` et clause `[PLAFOND]` de `clauses_obligatoires`.
- **Règle des 5 minutes et formule d'ETA.** Une tâche estimée à plus de 5 minutes environ et délégable sans perte de qualité part en ouvrier (jamais un `run_in_background` sous `claude -p`), et on annonce « reviens dans X minutes, ce sera prêt ». ETA = estimation + marge ; marge = 20 % de l'estimation, plancher 2 minutes, plafond 10 minutes, arrondie à la minute supérieure ; un bug majeur hors marge, on prévient (ordre du 27/06/2026 ; gâchette G2).

## Les sept trous connus, à ne pas oublier

- **La phrase de reprise que TU émets rend la session parallèle PRÉVISIBLE.** Un commit ou un fait `authored-by-Claude` **non-recall'é** sur ma branche n'est pas un mystère : l'ATTRIBUER au parallélisme, le VÉRIFIER (git log auteur+récence, `mcp [noeud] sessions_view`, bus), puis COMMUNIQUER (signal `signals/` + `git merge --ff-only origin/main` avant chaque push). Leçon : `lessons/2026-07-31-phrase-de-reprise-implique-session-parallele.md`.
- **Le découpage ne protège que de VOS propres agents.** Croiser le `write_scope` avec une **trace d'acte** des autres sessions (journal git daté), jamais avec le seul registre déclaratif.
- **Un auditeur en lecture seule peut rendre un verdict faux avec une preuve d'apparence solide.** Ne jamais laisser un verdict d'inventaire déclencher un geste destructeur ou créateur sans une seconde preuve d'une autre nature : poser une tâche qu'on croit absente et qui existe écrase du vivant.
- **Le juge a un PÉRIMÈTRE que le fichier de vague ne connaît pas.** `controle_mission.py` ne balaie que `chantiers/` et ne retient que les `.md` : un `rendu_attendu` hors de ce périmètre est un faux rouge PERMANENT. Trois gestes : dériver la racine de balayage du `rendu_attendu` de chaque fil ; exiger que tout rendu attendu soit un artefact qui N'EXISTE PAS ENCORE quand on écrit la vague (sinon vert par héritage), vérifié **par une commande**, jamais par une note en prose ; quand le livrable est une MODIFICATION, écrire la limite dans un **champ structuré que le juge IMPRIME** à côté du verdict (le juge dit « rapport déposé », jamais « travail fait »).
- **Le périmètre dit ce que je peux ÉCRIRE, jamais ce que je peux VOIR : un audit scopé produit des constats hors de son lot**, qui meurent dans son livrable. Quatre gestes : **router** le constat vers le porteur du fichier dans le tour (bus, `signals/`, registre de chantier) (réversible, sans demander : G6) ; **reprendre la clé dédiée du prédécesseur** avant d'en inventer une ; **ne jamais héberger une réserve sous un verdict positif** (troisième état, ou rubrique à part, sinon le chiffre agrégé ment) ; **décider où vont les constats hors lot AVANT de commencer**, en l'écrivant en tête du livrable quand la consigne ne le dit pas. Corollaire : une contradiction est symétrique, le référentiel peut être le périmé.
- **Une ressource à CONSOMMATION UNIQUE ne se protège pas par un write-scope : elle se protège par une REVENDICATION LUE.** Cas : une TÂCHE prise sur une file partagée (dette, ticket, verrou, fichier d'état) ; le double travail perd du contenu sans erreur. Trois gestes : (a) avant de PRENDRE une tâche sur une file partagée, LIRE la revendication, pas seulement l'écrire ; (b) une écriture TERMINALE (solder, clore, marquer fait) refuse le contenu VIDE tant qu'un autre exécutant est déclaré actif ; (c) la revendication se pose sur une preuve d'ACTIVITÉ renouvelée, jamais sur l'événement de LANCEMENT (mesure : 41 spawns sur 118, soit 34,7 %, ne produisent rien).
- **L'arbre partagé est un PORTEUR COMMUN, et deux de ses parties échappent au write-scope : son avance rapide et son INDEX.** **(a) Une copie non commitée gèle la flotte** (avance rapide bloquée). Geste : pousser D'ABORD ; s'il est bloqué, mesurer chaque fichier bloquant par `git hash-object` contre `origin/main`, ne rendre au HEAD que ceux qui sont IDENTIQUES (après sauvegarde des générés qui ne sont pas les miens), et contrôler par `git rev-list --left-right --count HEAD...origin/main`, qui doit rendre `0 0`. **(b) L'INDEX est partagé au même titre que le fichier** : un `git commit` nu emporte l'index d'une autre session. Gestes : regarder le code de retour de chaque `git add` avant de commiter ; hors worktree, jamais `git commit -m` nu mais `git commit --only -- <chemins>` (chemins déjà connus de git ; un fichier neuf exige un `add` préalable, réussi et vérifié). La garde `engine/hooks/git/pre-commit` vérifie OÙ l'on commite, jamais QUOI (`[ecosysteme]_ARBRE_PARTAGE_OK=1` laisse tout passer) ; la vraie réponse reste le geste 7. Leçon : `lessons/2026-08-08-un-commit-dans-un-arbre-partage-emporte-l-index-d-autrui.md`. Test : j'écris, copie ou commite dans l'arbre partagé plutôt que dans mon worktree ? Oui = stop, worktree puis `push`.

## Ce que ça change dans la conduite

Le premier livrable d'une parallélisation n'est **pas du code**, c'est un tableau « fichier vers items ». Tant qu'il n'existe pas, le nombre d'agents à lancer est inconnaissable.

## Le détour qui déplace, et le second temps de la division et du temps (G2)

**Déclencheur** : le propriétaire ouvre un second front pendant qu'un premier tourne (« GO `<sujet>` », « en parallèle de ce méga chantier », une urgence entrante, un incident constaté).

**Second temps, dans le même geste que l'accueil du nouveau front** : « qu'est-ce que ce front vient de repousser, et cette chose-là est-elle délégable ? » Si oui, elle se délègue MAINTENANT, pas après. Ouvrir un second front autorise le **travail**, jamais l'**ordre** : ranger le premier derrière le second est une décision qui ne se représente plus jamais comme telle.

**Tell côté propriétaire** : il prononce « en parallèle » et le rendu qui suit est séquentiel : le plus cher des signaux ratés. Leçon : `lessons/2026-08-04-un-blocage-ne-produit-aucune-preuve-de-sa-levee.md`.

## Compose, ne double pas

`cycle-rigoureux-verification` porte la rigueur pré-prod ; `registre-de-chantier` porte l'état et les
revendications entre sessions ; `bascule-reprise` porte le paquet de passation ; `banc-de-declenchement`
mesure le déclenchement d'une compétence. Cette compétence ne fait qu'une chose : dire **combien** de
fronts sont réellement disjoints, et **lequel** est le goulot.


<!-- greffe-porte-0-detection-automatique-2026-08-14 -->

## PORTE 0, avant tout le reste : reconnaître SEUL qu'il faut paralléliser

Ordre du 14/08/2026 : le reconnaître même quand le prompt ne dit pas le mot.

### Les six signatures de contexte, aucune ne contient le mot « parallélise »

Une seule suffit à ouvrir la porte.

1. **N propositions indépendantes sont demandées** (« trois déclinaisons », « plusieurs versions ») : chaque proposition est un front à write-scope propre.
2. **Un même intrant doit nourrir plusieurs traitements** (digest une fois, regards en parallèle).
3. **Une attente longue est annoncée par un outil** (appel modèle, crawl, rendu, déploiement) : travailler PENDANT.
4. **Le travail se découpe en étapes dont l'ordre n'est pas contraint.**
5. **Une délibération est demandée** (council, essaim, arbitrage à plusieurs voix) : la parallélisation EST la méthode.
6. **La jauge approche de son enveloppe** : « Paralléliser AVANT l'enveloppe » ; parallélise tard et tu ne parallélises plus, tu bascules.

### Ce que la porte 0 produit

Une DÉCISION binaire en une ligne, pas un plan, puis on enchaîne sur les onze gestes. Le silence sur une signature reconnue est une faute.

### Le contre-exemple qui borne la porte

Ne pas paralléliser pour paralléliser : deux fronts qui écrivent le même fichier sont une collision. La porte 0 dit QU'IL FAUT, la carte des collisions dit CE QU'ON PEUT, et la seconde a toujours le dernier mot.

## GESTE 0 bis : prendre la main sur les RESSOURCES du noeud avant un travail lourd (ordre du 02/09/2026)

> Se lit avec la section « Porte 0 bis » ci-dessous : même règle.

Le write-scope répond à « qui écrit quoi », pas à « la machine tient-elle le coup » : deux axes. Cas payé : Windows a planté entièrement sur [noeud] (4 CPU, 16 Go) sous quatre workflows de deux agents avec navigateur headless, deux serveurs MCP inutiles et neuf sessions Claude Code. Ordre, verbatim :

> « quand tu travailles sur [noeud], prends le controle de [noeud] pour prioriser tes travaux etc et suspendre (en pensant a reactiver) les autres taches/processus non importants qui vont te gener. »

1. **Écrire les ressources DANS LE TOUR** avant de lancer le premier agent : mémoire libre, nombre de CPU, processus lourds, navigateurs headless orphelins. Un plafond non mesuré est un pari, pas une décision.
2. **Suspendre le NON ESSENTIEL, de façon RÉVERSIBLE et JOURNALISÉE.** L'organe : `python engine/gouvernance-lb.py --etat | --suspendre [--min-go 6] | --reactiver`, registre dans `state/gouvernance/<noeud>-suspendus.json`.
3. **Ne JAMAIS toucher l'infrastructure de La Solution** : `PontAgirServer`, `[ecosysteme]-ElevationBroker`, `GardienTaches`, `LiveBusSubscribe`, `PontSecuritySensors`, `[ecosysteme]-GardeTaches`, `[ecosysteme]-GardeCredentials`, Tailscale, Avast. Suspendre le pont, c'est se couper les mains.
4. **Plafond mesuré sur un nœud à 4 CPU** : UN workflow à la fois, DEUX agents au plus, `--suspendre` AVANT le premier agent, `--reactiver` à la clôture ou à la bascule. Le verdict de `--suspendre` est chiffré : GO au-delà du seuil de mémoire libre, sinon NO-GO avec le chiffre, code 2.

**Le point qui se paie si on l'oublie** : la réactivation.

## Porte 0 bis : prendre la main sur le NŒUD avant un travail lourd (gravé le 09/09/2026)

> Se lit avec la section « GESTE 0 bis » ci-dessus.

La ressource physique est un second facteur limitant, indépendant du write-scope : un essaim sur un nœud déjà chargé produit des ouvriers MORTS, dont les morts ressemblent à des échecs de mission. **Avant le premier lancement, écrit et chiffré dans le tour** : mesurer sur le nœud VISÉ la mémoire libre et le nombre de cœurs, puis suspendre, prioriser, ou réduire le nombre d'ouvriers. Une carte des collisions propre ne dit rien de cet axe. **Dette** : ce qu'on suspend se REMET en marche à la fin du travail ; une suspension non réactivée est une panne différée.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)
- **Déclencheurs oraux.** « write-scope » arrive en « raïte scope », « ouaïte scope », « right scope » ; « parallélise », « en parallèle » et « carte des collisions » passent tels quels.
- **Porte 0 à l'oral.** « en parallèle » prononcé par le propriétaire ouvre la porte 0 en vocal comme à l'écrit, décision annoncée en une demi-phrase, jamais « je parallélise ? ».
- **Sortie parlée.** Tableaux, carte des collisions, schémas et compte nominatif partent côté machine ; la voix dit le nombre de fronts réellement disjoints et nomme le goulot, en une phrase.
- **Travail de fond.** Tout le protocole part côté machine via `spawn-cli-autonome` ; le pilote inscrit son troupeau au LANCEMENT (geste 11), jamais de mémoire dans la voix.
- **Attente.** Au-delà de l'outil d'attente, relevé en LECTURE (fichier de vague, `controle_mission.py`), fusion par un ouvrier côté machine (geste 10).

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
