# parallelisation-write-scope : historique

Lignes retirées ou réécrites du corps `skills/parallelisation-write-scope/SKILL.md`, gardées mot pour mot pour le retour arrière. À ouvrir pour retrouver une formulation d'origine ; la règle en vigueur reste dans le corps.

## Lignes réécrites en place (07/12/2026, corrections du lot 2 et relecture adverse)

Texte d'origine mot pour mot de chaque ligne que les corrections ont réécrite sans la garder dans le corps (accents remis, nom ou chiffre corrigé, renvoi réparé, jeton posé sur une ligne reformulée). Le commit nommé avant chaque bloc est celui qui a réécrit la ligne ; « relecture » = commit de la relecture adverse du 07/12/2026.

Commit `ab3285cb2` :

```text
Moitié « compétence » de la paire indissociable du sceau G7. Moitié « leçon » côté dépôt :
   bornée. Jamais d'écriture dans l'arbre partagé.
## Les six trous connus, à ne pas oublier
  l'aveugle, puis COMMUNIQUER (signal `signals/` + `git merge --ff-only origin` avant chaque push).
  c'est un acte réversible qui ne se demande pas (G6) ; **reprendre la clé dédiée du prédécesseur**
  depense, c'est le CONTENU DEFINITIVEMENT PERDU, et il ne leve aucune erreur -- le fichier existe, il
  -- un verrou pose au spawn herite du faux positif du lanceur et ment alors a taux fixe (mesure : 41
## Le détour qui déplace, et le second temps de G2
1. **Ecrire les ressources DANS LE TOUR** avant de lancer le premier agent : memoire libre, nombre de CPU, processus lourds, navigateurs headless orphelins. Un plafond de parallelisation qu'on n'a pas mesure est un pari, pas une decision — c'est le meme defaut que le write-scope suppose au lieu d'etre inventorie.
3. **Ne JAMAIS toucher l'infrastructure de La Solution** : `PontAgirServer`, `[ecosysteme]-ElevationBroker`, `GardienTaches`, `LiveBusSubscribe`, `PontSecuritySensors`, `[ecosysteme]-GardeTaches`, `[ecosysteme]-GardeCredentials`, Tailscale, Avast. Suspendre le pont, c'est se couper les mains — meme faute de forme que regler le lien qui me porte.
**Le point qui se paie si on l'oublie** : la reactivation. Une suspension non journalisee laisse un noeud durablement plus faible que ce qu'on croit, et ca ne se voit que la fois suivante — quand quelque chose ne tourne plus et que personne ne relie la panne au travail lourd de la veille.
RESSOURCES n'a simplement pas été regardé, et rien dans la méthode ne demandait de le faire. Voisine
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```

## Raccourci du 11/12/2026 (batterie-v1-ablation)

Le corps a été raccourci (mesure avec/sans : aucun apport mesurable du corps entier, environ 29 500 jetons par appel). Pour chaque section ci-dessous, son texte d'origine mot pour mot, tel qu'il était avant le raccourci ; il contient chaque passage retiré ou condensé. La section « Compose, ne double pas » et le frontmatter sont inchangés et ne figurent pas ici.

### Section « En-tête, avant « Le principe, en une phrase » »

```text
> Déplacé de la description le 03/12/2026 (plafond de 1024 octets UTF-8, sonde `python engine/sonde_description_octets.py --seulement parallelisation-write-scope`) : « (N auditeurs en LECTURE SEULE rendant un schéma dont le champ décisif est write_scope) »

Gravure ordonnée par l'humain le 25/07/2026 (« si cette façon de faire est concluante, en fin de session,
tu la graveras comme méthodologie haiku-capable »). Validée par ses effets, pas par un avis : 236 items
inventoriés avec preuve en une passe, 4 chantiers livrés en parallèle sans un seul conflit de fusion,
une faille de cloisonnement réelle fermée, et deux verdicts de l'orchestrateur réfutés par ses propres
agents avant qu'ils ne coûtent un geste destructeur.

Moitié « compétence » de la paire indissociable du sceau de la boucle fermée (G7). Moitié « leçon » côté dépôt :
`lessons/2026-07-25-paralleliser-par-write-scope-disjoint.md`. Note mémoire (véhicule Chat) :
`methodologie-paralleliser-par-write-scope-disjoint`.
```

### Section « Le principe, en une phrase »

```text
L'intuition dit « plus d'ouvriers, plus vite ». Elle est fausse dès que deux ouvriers partagent un
fichier. Le vrai budget de parallélisme d'un chantier est le nombre de zones d'écriture **disjointes**,
une grandeur qu'on ne connaît qu'**après** avoir inventorié, et qui n'a aucun rapport avec le découpage
fonctionnel du cahier des charges.
```

### Section « Le protocole : 11 gestes déterministes »

```text
Chaque geste est une question **binaire** à réponse mécanique. Aucun ne demande du jugement de gros
modèle : c'est ce qui le rend haiku-capable, donc exécutable en local à coût zéro, et c'est ce qui
l'empêche de se faire rattraper par un garde-fou (contrat : `state/haiku-capable-gate.md`).

1. **Ne rien écrire avant d'avoir inventorié.** Découper le chantier en tranches fonctionnelles et
   lancer **un auditeur en lecture seule par tranche**, en parallèle. Contrôle : un seul agent
   d'écriture lancé avant la carte des collisions invalide la passe.
2. **Chaque auditeur rend un schéma, jamais de la prose.** Par item : `id`, `titre`, `statut`
   (FAIT / PARTIEL / PAS_FAIT / INCONNU), `preuve` (fichier plus ligne, ou banc nommé), `reste`,
   `dependances`, `effort`, `write_scope`. Contrôle : un champ vide est un item non audité.
3. **`write_scope` est le champ décisif.** Ce n'est pas l'effort qui dit ce qui peut aller en parallèle,
   c'est la liste des fichiers touchés. Sans ce champ, le découpage se fait au thème, et le thème ment.
4. **Critique de complétude obligatoire.** Un agent de plus relit les briefs **ligne par ligne** contre
   l'inventaire et rend : (a) les items manquants, (b) les statuts FAIT dont la preuve ne prouve pas ce
   qu'elle prétend (présence au dépôt confondue avec déploiement, banc vert confondu avec preuve sur
   appareil réel), (c) la **carte des collisions** = tout fichier réclamé par 2 items ou plus.
   Mesure du 25/07 : 27 items absents trouvés, dont une section entière du brief sans aucun propriétaire.
5. **Compter les items par fichier. Le fichier le plus réclamé est le goulot, et il est séquentiel.**
   Mesure du 25/07 : environ 75 items voulaient écrire dans le même fichier de 3212 lignes. Deux
   ouvriers dessus ne vont pas deux fois plus vite, ils produisent des conflits.
6. **Un fichier = un propriétaire**, nommé explicitement dans le brief de chaque agent, avec la liste de
   ce qu'il ne doit **pas** toucher parce que ça appartient à un autre. Les fronts sont les classes
   d'équivalence du `write_scope`, pas les chapitres du cahier des charges.
7. **N fronts = N worktrees.** Chacun rebase sur la ligne principale **avant** de pousser, en boucle bornée. [SUPERSÉDÉ le 07/12/2026 pour « rebase sur la ligne principale » : ne plus rebaser avant de pousser ; chaque front vit dans son worktree `../l-<C>-wt`, et pour pousser : `git merge --ff-only origin/main`, puis `git add` de chemins explicites (jamais `-A`), puis `git push origin HEAD:main`, en boucle bornée ; règle en vigueur : CLAUDE.md du dépôt, puce WORKTREE, et `~/.claude/CLAUDE.md`, puce CLÔTURE DE PARITÉ (ordre du 18/07/2026) et section WORKTREES, préférence déclarée (27/09/2026)]
   Jamais d'écriture dans l'arbre partagé.
8. **Chaque correctif porte son banc qui rougit sur le code d'avant.** Un banc vert qui ne peut pas
   rougir ne prouve rien ; le rejouer contre la copie d'avant est le seul contrôle qui vaille.
9. **Compte honnête en sortie** : « X sur Y », avec la liste **nominative et datée** du reste. Jamais
   une couverture annoncée et fausse. Et ce compte se prend **sur pièces**, jamais sur les identifiants
   rendus au lancement : un fil lancé n'est pas un fil qui a livré. Deux passes, dans cet ordre, parce
   que chacune rattrape un faux verdict de l'autre (mesure du 04/08, vague de 18 fils, 12 sur 18) :
   **(a)** chercher le rendu **là où la consigne a envoyé le fil**, son worktree et sa branche, jamais
   la seule branche principale (3 rendus dormaient sur des branches non fusionnées, et un livrable
   entier dormait non commité dans l'arbre partagé) ; **(b)** chercher aussi par **empreinte de nom**,
   car un fil livre souvent sous un autre nom que celui annoncé (3 sur 16), et un contrôle par nom
   exact fabrique alors de faux manquants. Un fil n'est déclaré sans livraison que si les deux passes
   échouent. Ne jamais juger une vague sur un registre d'agents : le nôtre avait oublié 5 fils sur 14
   qui avaient pourtant travaillé.

10. **Un fil qui a fini son tour ne repart pas tout seul : prévoir qui le relance.** Un travail
    parallélisé qui dépasse un tour a besoin d'un **relais**, et le relais est en deux temps parce que
    la contrainte est double : un fil ne peut pas se relancer lui-même (son processus meurt avec son
    tour) et un veilleur externe ne peut pas connaître sa jauge (elle est interne). Donc le fil
    **dépose** son état à sa limite, et un tiers **persistant** (tâche planifiée, démon) le ramasse et
    lance le successeur en lui **injectant** cet état. Une phrase de reprise sans véhicule d'injection
    n'existe sur aucune surface : le 01/08, 7 phrases écrites, 0 consommée, et les fils sans phrase
    sont les seuls qui ont avancé. La preuve du relais s'écrit **côté consommation**, par le successeur
    à son premier geste, jamais par le prédécesseur : prouver qu'on a écrit ne prouve rien.

11. **Un pilote s'épuise de ce qu'il supervise : son troupeau s'inscrit au LANCEMENT, et il lègue la
    COMMANDE de relevé, jamais le relevé.** Contrôle **binaire** : ce fil a-t-il sa ligne dans le
    fichier de vague **dans le tour où on l'a lancé**, et la passation porte-t-elle (a) le chemin de ce
    fichier et (b) la commande qui le rejoue ? Sinon elle est incomplète, quel que soit son soin.
    Raison mécanique : superviser consomme la même ressource que produire, donc **chaque fil de plus
    rapproche le plafond de celui qui les orchestre**, la bascule du pilote n'est pas un incident,
    c'est la **fin normale d'une vague réussie**. Or « qui est vivant, où, sur quoi » n'existe que dans
    **sa tête** : les ouvriers laissent des branches, le pilote ne laisse rien. C'est le seul état du
    système sans trace matérielle. On l'inscrit donc au **lancement** (coût nul, information fraîche),
    jamais à la passation (coût maximal, information périmée). Trois règles en découlent :
    **(a) La bascule du pilote ne se négocie avec aucun ouvrier** (arbitrage l'humain du 04/08 : héritage
    à chaud, le successeur relève les vivants lui-même). Solder d'abord couple une échéance **qui ne
    peut pas glisser** à une durée qui peut glisser arbitrairement, et dépense en attente la seule
    ressource qui rend la supervision possible : le successeur hérite du même troupeau, transmis par un
    prédécesseur dégradé. Une précaution qui consomme la faculté qu'elle protège n'en est pas une.
    **(b) On n'hérite pas de FILS, on hérite de WORKTREES SALES.** Un fil n'existe, pour tout
    instrument, que par ce qu'il a **commité** ; le reste ne vit que sur son disque. Trois sources
    disent « rien » sur le même fil pour trois raisons différentes, le registre d'agents oublie les
    fils terminés, `controle_mission.py` ne lit que les références git, et un transcript est indexé par
    le **cwd de l'ouvrier**, pas par le vôtre. La seule commande qui voit tout :
    `git worktree list --porcelain` puis `git -C <wt> status --porcelain` sur chacun. Mesure du 04/08 :
    un fil déclaré « n'existe NULLE PART, vérifié » était **vivant**, et portait 194 lignes non
    commitées, dont 17 sur l'organe que le successeur allait modifier. **Avant d'écrire dans un organe
    pendant une vague, sonder si un worktree sale le touche déjà.**
    **(c) Un « VIVANT » hérité est une BORNE HAUTE, un « LIVRÉ » hérité est un FAIT.** Un fil ne se
    déplace que dans un sens, donc l'erreur d'un relevé hérité a **toujours le même signe** : le
    successeur travaille sur du travail **déjà fait**. Mesure du 04/08 : passation annonçant 4 fils
    vivants, 3 avaient déjà livré. Le successeur RELÈVE avant de lire le moindre verdict hérité :
    `python engine/boucle/controle_mission.py --repo <repo> --fils state/vague-<date>.json --json`.
    Une liste d'états sans la commande qui la régénère est **pire qu'une liste absente** : elle a
    l'apparence de l'exhaustivité, donc elle désarme le re-sondage.
    **Tell** : une date de bascule qui dépend d'un tiers (« dès qu'ils ont fini ») ; une liste
    d'identifiants écrite au présent sans la sortie de commande qui l'a produite ; le pilote proche de
    son plafond qui se met à FAIRE le travail d'un ouvrier pendant qu'il attend.
    Leçon : `lessons/2026-08-04-un-superviseur-s-epuise-de-ce-qu-il-supervise.md`.
```

### Section « Avant de lancer un ouvrier : trois renvois (ajout du 07/12/2026, audit du lot 2) »

```text
Rien de neuf ici : trois règles écrites ailleurs au dépôt, qui s'appliquent aux gestes 7, 9, 10 et 11 et à la Porte 0 bis.

- **Pilote en session `claude -p` : clause [AVANT-PLAN].** Sous `claude -p`, ni Workflow, ni Monitor, ni `run_in_background` : le processus sort à la fin du tour et tue tout arrière-plan. Les sous-agents synchrones restent permis, et le tour ne finit qu'une fois la livraison faite et prouvée. Source : `engine/fleet/marge_noeuds.py`, constante `AVANT_PLAN`, ajoutée d'office à toute mission déchargée par la fonction `clauses_obligatoires`.
- **Plafond d'usage du compte.** Un ouvrier arrêté net par le plafond d'usage du compte (`FIN rc=1`) perd ce qu'il n'a pas poussé : chaque ouvrier pousse sur main après chaque geste fini et validé, et on lance deux ou trois ouvriers à la fois par compte, pas davantage. Complète le geste 9 (un rendu resté en local n'existe pas pour la flotte) et la Porte 0 bis (la charge se mesure aussi par compte, pas seulement par nœud). Source : `skills/spawn-cli-autonome/SKILL.md`, section « Un ouvrier arrêté par un plafond d'usage du compte » (07/12/2026), et clause `[PLAFOND]` de la même fonction `clauses_obligatoires`.
- **Règle des 5 minutes et formule d'ETA.** Une tâche estimée à plus de 5 minutes environ et délégable sans perte de qualité part en ouvrier (un ouvrier lancé à part, jamais un `run_in_background` sous `claude -p`), et on annonce en clair « reviens dans X minutes, ce sera prêt ». ETA = estimation + marge ; marge = 20 % de l'estimation, plancher 2 minutes, plafond 10 minutes, arrondie à la minute supérieure ; un bug majeur hors marge, on prévient. Source : CLAUDE.md du dépôt, puce DIVISION & TEMPS (ordre du 27/06/2026), et gâchette division et temps (G2) de `engine/jauge/jauge-calibration.md`.
```

### Section « Les sept trous connus, à ne pas oublier »

```text
- **La phrase de reprise que TU émets rend la session parallèle PRÉVISIBLE.** Émettre une phrase de
  reprise = créer les conditions d'une session sœur sur la même branche. Corollaire dur : dès qu'un commit
  ou un fait `authored-by-Claude` **non-recall'é** apparaît sur ma branche, ce n'est PAS un « mystère » à
  élucider, c'est le parallélisme que j'ai moi-même rendu prévisible. L'ATTRIBUER au parallélisme et le
  VÉRIFIER (git log auteur+récence, `mcp [noeud] sessions_view`, bus) au lieu de s'en étonner ou d'enquêter à
  l'aveugle, puis COMMUNIQUER (signal `signals/` + `git merge --ff-only origin/main` avant chaque push).
  Incident fondateur : 2026-07-31, deux briques poussées par la session parallèle prises pour des commits
  mystères (`lessons/2026-07-31-phrase-de-reprise-implique-session-parallele.md`).
- **Le découpage ne protège que de VOS propres agents.** Le 25/07, une session sœur écrivait dans le
  même dossier qu'un front au même moment. Aucune collision, par chance (noms de fichiers disjoints), et
  les deux passes se sont révélées complémentaires, mais ce n'était pas prévu. Croiser le `write_scope`
  avec une **trace d'acte** des autres sessions (journal git daté), jamais avec le seul registre
  déclaratif.
- **Un auditeur en lecture seule peut rendre un verdict faux avec une preuve d'apparence solide.** Deux
  l'ont fait le 25/07, et ce sont les agents d'**exécution** qui les ont réfutés en essayant d'agir.
  Corollaire dur : **ne jamais laisser un verdict d'inventaire déclencher un geste destructeur ou
  créateur sans une seconde preuve d'une autre nature.** Poser une tâche qu'on croit absente et qui
  existe écrase du vivant.

- **Le juge a un PÉRIMÈTRE que le fichier de vague ne connaît pas.** `controle_mission.py` ne balaie que
  `chantiers/` et ne retient que les `.md`. Un `rendu_attendu` hors de ce périmètre est un **faux rouge
  PERMANENT, par construction**, et rien ne le signale. Mesuré le 04/08 :
  `conv-source-et-consommateur` déclaré SANS_LIVRAISON alors que son rendu `engine/conv/source_index.py`
  était sur `origin/main` depuis 19h23m53 (`4ec450e7`), et ce faux rouge a ensuite été **recopié comme
  un fait** par un audit indépendant. Trois gestes : dériver la racine de balayage du `rendu_attendu` de
  chaque fil ; exiger que **tout rendu attendu soit un artefact qui N'EXISTE PAS ENCORE** quand on écrit
  la vague (sinon le contrôle crédite le passé, vert par héritage), ce qui se vérifie **par une
  commande**, jamais par une note en prose ; et quand le livrable d'un fil est une MODIFICATION, écrire
  la limite dans un **champ structuré que le juge IMPRIME** à côté du verdict, car ce juge dit « a-t-il
  déposé son rapport », jamais « a-t-il fait le travail ».

- **Le périmètre dit ce que je peux ÉCRIRE, jamais ce que je peux VOIR : un audit scopé produit
  toujours des constats hors de son lot, et ils n'ont aucun destinataire prévu.** Faute de canal, ils
  se rangent là où l'auditeur a le droit d'écrire, c'est-à-dire dans son propre livrable, et ils y
  meurent. Mesuré le 26/08 sur `brochure-paris-client`, sur deux sessions successives du même
  front : la première avait rangé 5 anomalies de `data.json` sous une clé structurée
  `anomalies_de_contenu_hors_scope`, chacune marquée « hors write-scope de cette mission », et elles
  y étaient encore intactes le lendemain ; la seconde en a trouvé 3 de plus et les a écrites en prose
  libre, à l'intérieur du champ descriptif d'entrées dont le verdict était `CONFORME`, sans reprendre
  la clé de sa devancière. Résultat cumulé : 8 constats ouverts, invisibles à un filtre sur le verdict
  comme à une requête sur la clé, pendant que le compte rendu affichait « 42 conformes ». Quatre
  gestes : **router** le constat vers le porteur du fichier dans le tour (bus, `signals/`, registre de
  chantier), car le périmètre interdit d'écrire le fichier et jamais de prévenir son propriétaire, et
  c'est un acte réversible qui ne se demande pas (procuration opérationnelle, G6) ; **reprendre la clé dédiée du prédécesseur**
  avant d'en inventer une, sinon chaque session rend invisible ce que la précédente avait rangé ;
  **ne jamais héberger une réserve sous un verdict positif** (troisième état, ou rubrique à part,
  sinon le chiffre agrégé ment) ; et **décider où vont les constats hors lot AVANT de commencer**, en
  l'écrivant en tête du livrable quand la consigne ne le dit pas. Corollaire de jugement : une
  mission d'audit installe un référentiel et donc un accusé, mais une contradiction est symétrique.
  Le 26/08, trois fois sur trois, c'est le référentiel qui était périmé et l'objet audité qui avait
  raison (photo du domaine officiel datée de mai 2026 contre un texte plus ancien), donc le geste
  juste était l'inverse du geste demandé. Mémoire :
  `un-constat-hors-scope-s-enterre-dans-le-livrable-de-l-auditeur`.

- **Une ressource a CONSOMMATION UNIQUE ne se protege pas par un write-scope : elle se protege par une
  REVENDICATION LUE.** Le write-scope disjoint repond a « qui ecrit dans quel fichier ». Il ne repond pas
  a « qui traite quelle TACHE » quand la tache est prise sur une file partagee (une dette, un ticket, un
  verrou, un fichier d'etat). Mesure du 26/08/2026 : deux moissonneuses headless et une session
  interactive ont travaille les memes dettes, parce que le hook POSAIT une revendication que le message
  de demarrage ne LISAIT PAS. Six dettes portent `par=modele`, `lecons=0` : le perdant de la course a
  ferme le recu a vide, par-dessus le travail du gagnant. Le cout du double travail n'est pas le jeton
  dépensé, c'est le CONTENU DÉFINITIVEMENT PERDU, et il ne lève aucune erreur : le fichier existe, il
  est bien forme, il dit `solde`. Trois gestes : (a) avant de PRENDRE une tache sur une file partagee,
  LIRE la revendication, pas seulement l'ecrire ; un champ ecrit par tous et lu par personne ne coordonne
  rien ; (b) une ecriture TERMINALE (solder, clore, marquer fait) refuse le contenu VIDE tant qu'un autre
  executant est declare actif, car le vide est le seul cas ou l'ordre d'arrivee change le resultat ;
  (c) la revendication se pose sur une preuve d'ACTIVITE renouvelee, jamais sur l'evenement de LANCEMENT
  : un verrou posé au spawn hérite du faux positif du lanceur et ment alors à taux fixe (mesure : 41
  spawns sur 118, soit 34,7 %, ne produisent rien). Memoires :
  `un-outil-par-item-qui-reecrit-un-fichier-partage-ne-garde-que-le-dernier`,
  `un-processus-vivant-est-le-faux-positif-natif-d-un-lanceur`.
- **L'arbre partagé est un PORTEUR COMMUN, et deux de ses parties échappent au write-scope : son avance rapide et son INDEX.** (greffe du 23/09/2026 ; cas du 22/08 et du 23/08/2026, chantier reparation-connexions-et-coffre-[noeud].) Le write-scope dit qui écrit quel FICHIER ; il ne dit rien de l'état de l'arbre commun que toutes les sessions lisent. **(a) Une copie non commitée gèle la flotte.** Le 23/08, pour que des tâches planifiées exécutent un correctif tout de suite, des fichiers ont été copiés dans l'arbre partagé sans y être commités : ça marchait, et ça a bloqué son avance rapide ; l'arbre est resté 45 commits en arrière, donc TOUT organe lancé depuis lui servait du code vieux de 45 commits, pour toutes les sessions. Invisible depuis un worktree, et séduisant précisément quand le correctif est bon : c'est sa VOIE qui était mauvaise. Geste : pousser D'ABORD et laisser l'arbre partagé avancer par son avance rapide ; s'il est bloqué, mesurer chaque fichier bloquant par `git hash-object` contre `origin/main`, ne rendre au HEAD que ceux qui sont IDENTIQUES (après sauvegarde des générés qui ne sont pas les miens), et contrôler par `git rev-list --left-right --count HEAD...origin/main`, qui doit rendre `0 0`. **(b) L'INDEX est partagé au même titre que le fichier.** Dans un arbre commun, un `git commit` nu emporte TOUT ce qui y est indexé, y compris le travail d'une autre session : le 08/08, un `git add` échoué sur un chemin fautif n'a rien ajouté et le commit suivant a emporté neuf fichiers indexés par une autre session ; le 22/08, 15 fichiers brochures sont partis sous un message qui n'était pas le leur (réparés par `reset --soft` puis worktree). Gestes : regarder le code de retour de chaque `git add` avant de commiter ; hors worktree, jamais `git commit -m` nu mais `git commit --only -- <chemins>` (qui ne marche que sur des chemins déjà connus de git ; un fichier neuf exige un `add` préalable, réussi et vérifié). La garde `engine/hooks/git/pre-commit` (arbre-partage) vérifie OÙ l'on commite, jamais QUOI : une fois l'échappatoire `[ecosysteme]_ARBRE_PARTAGE_OK=1` utilisée, elle laisse passer n'importe quel périmètre ; la vraie réponse reste le geste 7 (N fronts = N worktrees). Leçon : `lessons/2026-08-08-un-commit-dans-un-arbre-partage-emporte-l-index-d-autrui.md` ; mémoire : `une-copie-non-commitee-dans-l-arbre-partage-gele-la-flotte`. Test haiku-capable, une question fermée : suis-je en train d'écrire, de copier ou de commiter dans l'arbre partagé plutôt que dans mon worktree ? Oui = je m'arrête et je passe par le worktree puis `push`.
```

### Section « Ce que ça change dans la conduite »

```text
Le premier livrable d'une parallélisation n'est **pas du code**, c'est un tableau « fichier vers items ».
Tant qu'il n'existe pas, le nombre d'agents à lancer est inconnaissable, et le choisir revient à parier.
```

### Section « Le détour qui déplace, et le second temps de la division et du temps (G2) »

```text
**Déclencheur** : le propriétaire ouvre un second front pendant qu'un premier tourne. Formes
mesurées : « GO `<sujet>` », « en parallèle de ce méga chantier », une urgence entrante, un
incident qu'il vient de constater.

G2 DIVISION & TEMPS demande « la tâche que je fais est-elle délégable ? ». Elle ne demande jamais
rien de la tâche que je viens d'**arrêter** de faire, et c'est exactement celle-là qui se perd.
**Second temps, à poser dans le même geste que l'accueil du nouveau front** : « qu'est-ce que ce
front vient de repousser, et cette chose-là est-elle délégable ? » Si oui, elle se délègue
MAINTENANT, pas après.

Un propriétaire qui ouvre un second front autorise le **travail**, jamais l'**ordre** dans lequel
on le mène. Ranger le premier front derrière le second est une décision, prise une fois, et qui ne
se représente plus jamais comme une décision : c'est ce qui la rend invisible.

**Mesure fondatrice, 03/08/2026, session `8b527d04`.** Ordre de mega fusion au tour 1 à 15h14,
portant dans sa propre phrase « paralléliser [...] dans d'autres sessions conversations ». « GO
Marketplace » au tour 3 à 16h05. Reproche au tour 7 à 20h21 : « rien de ce que j'ai demandé en
début de session n'a été respecté ni satisfait ». Démarrage réel de la mega fusion à 22h24, soit
**7 h 10 après l'ordre**. l'humain avait écrit « parallèle » à **trois tours distincts** (1, 4, 13) ;
tout a été mené en série.

**Tell côté propriétaire** : il prononce « en parallèle » et le rendu qui suit est séquentiel. Le
mot était dans sa demande, donc le signal ne demandait aucune déduction : c'est le plus cher des
signaux ratés. Leçon : `lessons/2026-08-04-un-blocage-ne-produit-aucune-preuve-de-sa-levee.md`.
```

### Section « PORTE 0, avant tout le reste : reconnaître SEUL qu'il faut paralléliser »

```text
_Greffe du 14/08/2026, ordre : « si tu ne l'avais pas compris, fais en sorte que ce
genre de contexte te le fasse comprendre intuitivement une prochaine fois »._

La compétence savait DÉCOUPER un chantier qu'on lui présentait comme parallélisable. Elle ne
savait pas RECONNAÎTRE, dans un prompt qui ne dit pas le mot, que la parallélisation est la
seule conduite juste. Le défaut n'était pas dans la méthode, il était dans le déclenchement.

### Les six signatures de contexte, aucune ne contient le mot « parallélise »

Une seule suffit à ouvrir la porte. Elles ne se cumulent pas, elles se constatent.

1. **N propositions indépendantes sont demandées.** « Trois déclinaisons », « plusieurs
   versions », « deux ou trois options ». Chaque proposition est un front à write-scope propre.
2. **Un même intrant doit nourrir plusieurs traitements.** Un document, un corpus, un jeu de
   données que N regards doivent traverser. Le digest se fait une fois, les regards en parallèle.
3. **Une attente longue est annoncée par un outil.** Un appel modèle, un crawl, un rendu, un
   déploiement. Tout ce qui se fait PENDANT cette attente est du temps gagné qui ne reviendra pas.
4. **Le travail se découpe en étapes dont l'ordre n'est pas contraint.** Écrire une compétence
   pendant qu'un essaim tourne, graver une note pendant qu'un dépôt se fait.
5. **Une délibération est demandée.** Un council, un essaim, un arbitrage à plusieurs voix : la
   parallélisation n'est pas une optimisation, elle EST la méthode.
6. **La jauge approche de son enveloppe.** L'organe le dit déjà en toutes lettres :
   « Paralléliser AVANT l'enveloppe ». Parallélise tard et tu ne parallélises plus, tu bascules.

### Ce que la porte 0 produit

Pas un plan de parallélisation, juste une DÉCISION binaire annoncée en une ligne, puis on
enchaîne sur les onze gestes déjà en place. Le silence sur une signature reconnue est une
faute au même titre que le silence sur une compétence nommée par le chef d'orchestre.

### Le contre-exemple qui borne la porte

Ne pas paralléliser pour paralléliser. Deux fronts qui écrivent le même fichier ne sont pas
deux fronts, c'est une collision avec deux ouvriers dedans. La porte 0 dit QU'IL FAUT, la
carte des collisions dit CE QU'ON PEUT. La seconde a toujours le dernier mot sur la première.
```

### Section « GESTE 0 bis : prendre la main sur les RESSOURCES du noeud avant un travail lourd (ordre du 02/09/2026) »

```text
> Renvoi : la même règle est gravée une seconde fois le 09/09/2026, section « Porte 0 bis » ci-dessous (l'axe des ressources posé comme second facteur limitant, et la réactivation comme dette). Les deux sections se lisent ensemble.

Le write-scope disjoint repond a « qui ecrit quoi ». Il ne repond pas a « la machine tient-elle le coup ». Ce sont **deux axes**, et le second a un cas paye : **Windows a plante entierement sur [noeud]** (4 CPU, 16 Go) pendant que quatre workflows de deux agents chacun, tous avec navigateur headless, tournaient a cote de deux serveurs MCP inutiles au travail (`prisma mcp` 1,1 Go, `desktop-commander` 275 Mo) et de neuf sessions Claude Code. Ordre, verbatim :

> « quand tu travailles sur [noeud], prends le controle de [noeud] pour prioriser tes travaux etc et suspendre (en pensant a reactiver) les autres taches/processus non importants qui vont te gener. »

**La regle, en quatre points mesurables.**

1. **Écrire les ressources DANS LE TOUR** avant de lancer le premier agent : mémoire libre, nombre de CPU, processus lourds, navigateurs headless orphelins. Un plafond de parallélisation qu'on n'a pas mesuré est un pari, pas une décision : c'est le même défaut que le write-scope supposé au lieu d'être inventorié.
2. **Suspendre le NON ESSENTIEL, de facon REVERSIBLE et JOURNALISEE**, sinon la reactivation est approximative et on laisse le noeud amoindri. L'organe : `python engine/gouvernance-lb.py --etat | --suspendre [--min-go 6] | --reactiver`, registre dans `state/gouvernance/<noeud>-suspendus.json`.
3. **Ne JAMAIS toucher l'infrastructure de La Solution** : `PontAgirServer`, `[ecosysteme]-ElevationBroker`, `GardienTaches`, `LiveBusSubscribe`, `PontSecuritySensors`, `[ecosysteme]-GardeTaches`, `[ecosysteme]-GardeCredentials`, Tailscale, Avast. Suspendre le pont, c'est se couper les mains : même faute de forme que régler le lien qui me porte.
4. **Plafond mesure sur un noeud a 4 CPU** : UN workflow a la fois, DEUX agents au plus, `--suspendre` AVANT le premier agent, `--reactiver` a la cloture ou a la bascule. Le verdict de `--suspendre` est chiffre : GO au-dela du seuil de memoire libre, sinon NO-GO avec le chiffre, code 2.

**Le point qui se paie si on l'oublie** : la réactivation. Une suspension non journalisée laisse un nœud durablement plus faible que ce qu'on croit, et ça ne se voit que la fois suivante, quand quelque chose ne tourne plus et que personne ne relie la panne au travail lourd de la veille.
```

### Section « Porte 0 bis : prendre la main sur le NŒUD avant un travail lourd (gravé le 09/09/2026) »

```text
> Renvoi : la section « GESTE 0 bis » ci-dessus porte la même règle depuis le 02/09/2026, avec la mesure de [noeud], l'organe `engine/gouvernance-lb.py` et la liste de l'infrastructure à ne jamais suspendre. Les deux sections se lisent ensemble.

Les onze gestes gouvernent la collision des ÉCRITURES. Ils ne disent rien de la ressource physique, et
c'est un second facteur limitant, indépendant du write-scope : un nœud n'a qu'une mémoire et qu'un
nombre de cœurs. Lancer un essaim sur un nœud déjà chargé ne produit pas des ouvriers lents, ça produit
des ouvriers MORTS, et leurs morts ressemblent à des échecs de mission.

**Le geste, avant le premier lancement, et il s'écrit dans le tour.** Mesurer sur le nœud VISÉ la
mémoire libre et le nombre de cœurs, puis décider en conséquence : suspendre ce qui peut l'être,
prioriser, ou réduire le nombre d'ouvriers. La mesure s'ÉCRIT, chiffrée, parce qu'un plafond qu'on n'a
pas noté ne sera pas relu au moment où un ouvrier meurt.

**Ce qui rend la faute invisible.** Le write-scope disjoint est vérifié, la carte des collisions est
propre, tout dit que la parallélisation est sûre. Elle l'est, sur l'axe des fichiers. L'axe des
RESSOURCES n'a simplement pas été regardé, et rien dans la méthode ne demandait de le faire [CORRIGÉ le 07/12/2026 : la méthode le demandait déjà depuis le 02/09/2026, section « GESTE 0 bis » ci-dessus ; la faute du 09/09 est de ne pas l'avoir appliquée, la règle des deux sections est la même ; source : cette compétence, section « GESTE 0 bis », ordre du 02/09/2026]. Voisine
directe : « une ressource partagée invisible annule le parallélisme », qui vise ce que chaque ouvrier
CONSOMME ; celle-ci vise ce que la MACHINE peut fournir.

**Et la contrepartie, qui est une dette.** Ce qu'on suspend pour faire de la place se REMET en marche
à la fin du travail. Une suspension non réactivée est une panne différée, qui se découvrira loin de sa
cause.
```

### Section « Surface vocale (conversation vocale de Claude Chat Claude.ai) »

```text
- **Déclencheurs oraux.** « write-scope » arrive en « raïte scope », « ouaïte scope », « right scope » ; « parallélise » et « en parallèle » passent tels quels ; « carte des collisions » aussi.
- **Porte 0 à l'oral.** « en parallèle » prononcé par le propriétaire reste le plus cher des signaux ratés : il ouvre la porte 0 en vocal comme à l'écrit, décision annoncée en une demi-phrase, jamais « je parallélise ? ».
- **Sortie parlée.** Le tableau fichier vers items, la carte des collisions, les schémas d'auditeurs et le compte X sur Y nominatif ne se lisent pas : ils partent côté machine. La voix dit le nombre de fronts réellement disjoints et nomme le goulot, en une phrase.
- **Travail de fond.** Tout le protocole (auditeurs en lecture seule, worktrees, fronts, fichier de vague) part côté machine via `spawn-cli-autonome` ; le pilote inscrit son troupeau au LANCEMENT (geste 11), jamais de mémoire dans la voix.
- **Attente.** Superviser des agents depuis la voix ne tient pas au-delà de l'outil d'attente : après expiration, seule la lecture reste. Le relevé se fait donc en LECTURE (fichier de vague, sortie de `controle_mission.py`), et la consolidation ou la fusion par un ouvrier côté machine (le relais du geste 10).
```
