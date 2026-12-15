---
name: registre-de-chantier
portee: ouverte
description: "Registre de chantier : tient l'état CANONIQUE et vivant d'un giga-chantier, colonne durable qui remplace les handoffs lossy à couches accrétées. Flags de hiérarchie, anatomie, protocole, reprise à tout point, template d'incident, marqueur de fraîcheur : au CORPS. En divergence avec la base R persistée, R prime. S'AUTO-DÉCLENCHE quand on lit ou met à jour l'état d'un chantier suivi, à la bascule, et à l'ouverture d'un incident. DÉCLENCHEURS : 'registre de chantier', 'état du chantier'. COMPOSE, ne double pas : dossier-patchnote versionne les compétences, bascule-reprise transporte, memoire-gouvernance range la mémoire, redondance-multi-canal gouverne la survie des porteurs. S'AUTO-DÉCLENCHE aussi quand un handoff RECOMPTE un volume (fiches, lots, pages) ou RECOPIE un item de reste : l'arithmétique repart du dernier RENDU, jamais du dernier PUBLIÉ, et un outil nommé se sonde avant d'être recopié."
---

# Registre de chantier

L'état CANONIQUE et vivant d'un giga-chantier au long cours (le chef d'orchestre, ou tout chantier qui grossit sur des dizaines de sessions). C'est la **colonne durable** qui remplace les handoffs lossy : au lieu d'un paquet de reprise refait à chaque bascule, qui accrète des couches et finit par se contredire (incident #001, et la section « TÂCHE IMMÉDIATE = council #1 » qui survivait à « council #1 appliqué »), un seul registre qui se MET À JOUR, garde l'état courant net, et élague le périmé.

Sibling de `dossier-patchnote` dans la famille **Gouvernance** : même patron (un instrument au-dessus d'une base persistée), objets distincts. Le patchnote versionne les COMPÉTENCES ; le registre tient l'ÉTAT DU CHANTIER.

## Source de vérité vs instrument (la règle qui évite la dérive)

- **Vérité = la base R** : un document vivant persisté (`registre-chef-orchestre.md`, un par chantier), chiffré par le canal réseau (bascule-reprise §6), pointeur (liens + clé + sha256) en note de persistance. Il GROSSIT, il n'est jamais refait à zéro.
- **Instrument = cette compétence** : la convention, l'anatomie, le protocole de mise à jour, le marqueur de fraîcheur, le pointeur. JAMAIS une seconde copie de l'état. En cas de divergence, **R prime, toujours**.
- **Échelle de préséance des sources, par TYPE de fait** (greffée le 12/12/2026, promise par `bilan-de-raisonnement` depuis son premier passage et jamais posée jusque-là ; signal SIG-2026-12-07T1043Z-echelle-preseance). Quand deux sources se contredisent, on ne choisit pas la plus confiante, on choisit celle qui fait foi pour CE type de fait :
  - **Fraîcheur** (qu'est-ce qui a bougé depuis ?) : les sources vivantes de La Solution d'abord, `dernier_handoff`, le bus, les signaux, `git log origin/main`, puis l'archive à rebours ; l'ordre détaillé est l'« Ordre des sources » de `bascule-reprise` (ordre du 10/08/2026).
  - **Structure du chantier** (quels lots, quelles décisions, quel reste) : la base R, et le handoff-contrat qui la pointe.
  - **État installé** (qu'est-ce qui tourne, qu'est-ce qui est posé) : le disque ou le nœud SONDÉ au moment du geste (`vigie`, live contre snapshot), jamais un document qui le décrit.
  - **Mémoire** (notes, souvenirs de session) : un FILTRE en retard, jamais une source ; elle dit où regarder, pas ce qui est vrai.

## Anatomie de la base R (la colonne durable)

Un ordre fixe, pour que la reprise sache toujours où regarder :

1. **Protocole de reprise** (copie courte du réordonnancement always-on : lire sous les yeux → M1 disque → cascade des convs récentes D'ABORD → fetch → reconstituer). [SUPERSÉDÉ le 10/08/2026 pour l'ordre : La Solution D'ABORD (`dernier_handoff`, `dernier_forward`, `lire_bus`, puis `chercher_archive`), la cascade de la plateforme en tout dernier recours ; l'ordre courant est l'« Ordre des sources » de `bascule-reprise`]
2. **État instantané** (daté, vérifié) : compteurs (compétences, notes), bases persistées et leur fraîcheur, cadrage permanent.
3. **Lots** : la carte T0…Tn + parallèles, chacun avec son **flag de hiérarchie**.
4. **Registre des leçons** : gravé / en staging (attente CRV) / à risque (pas encore en note durable).
5. **Drapeaux de risque** : ce qui peut mordre, à ne pas perdre.
6. **Journal des incidents** : un par incident, au template ci-dessous.
7. **Inventaire des conversations** du chantier (date + une ligne).

L'état courant reste NET : on **réécrit** une entrée quand elle change, on n'empile pas une couche par-dessus. C'est précisément le défaut qu'on corrige.

## Flags de hiérarchie

Chaque lot ou entrée porte un flag visible : **[FAIT]** · **[PRIORITÉ]** · **[OUVERT]** · **[EN ATTENTE]** · **[RISQUE]**. Au tri d'obsolescence (la méthode vit dans `memoire-gouvernance` : DURABLE / SUPERSÉDÉ / TRANSITOIRE-FAIT / OBSOLÈTE), un [FAIT] dont la trace n'a plus d'utilité se condense en une ligne, un SUPERSÉDÉ s'élague. Élaguer sans rétrécir : on coupe le périmé, jamais un angle encore ouvert.

## Reprise à tout point, sans dégradation

**L'ordre ne change pas : la cascade des convs récentes reste le PREMIER geste** (elle trouve le dernier registre par la date, cf. le réordonnancement always-on). [SUPERSÉDÉ le 10/08/2026 (ordre, « La Solution d'abord, TOUJOURS ») : le premier geste est `dernier_handoff(chantier)` puis le bus, qui rendent l'état daté le plus frais et, s'il y est cité, le pointeur du registre ; `recent_chats` et `conversation_search` ne viennent qu'en tout dernier recours (`bascule-reprise`, « Ordre des sources »). Ce qui RESTE : le registre se trouve par la DATE, jamais par un compteur, et se lit comme état canonique une fois trouvé. Dans ce corps, « la cascade » sans jeton se lit désormais « Ordre des sources » entier, jamais la plateforme seule] Le registre n'est donc JAMAIS lu *avant* la cascade : il est ce qu'on **fetch et lit comme état canonique** une fois la cascade faite. [SUPERSÉDÉ le 07/12/2026 pour « JAMAIS lu *avant* la cascade » : ne plus le lire comme « après `recent_chats` » ; le registre se lit après `dernier_handoff(chantier)` et le bus, qui en donnent le pointeur ; règle en vigueur : `bascule-reprise`, section « Ordre des sources », 10/08/2026] Là est sa force : comme l'état courant y est net, sans couches contradictoires, n'importe quelle session repart avec la même fidélité, sans qu'une vieille section périmée la mésoriente. C'est l'inverse du handoff accrété qui pouvait ancrer sur une section morte.

**Numéro de version non porteur.** La dérive v4→v5→…→v10 venait de s'ancrer sur un NUMÉRO injecté en mémoire, qui retarde. Ici, la cascade trouve le dernier registre **par la date**, jamais par un compteur ; le registre n'a pas de « version courante » à tenir à jour ailleurs. Le flag mémoire reste un FILET étiqueté « peut retarder », jamais le primaire. [SUPERSÉDÉ le 07/12/2026 pour « la cascade trouve le dernier registre » : ne plus le chercher d'abord par la plateforme ; il se trouve par `dernier_handoff(chantier)` puis le bus, toujours par la DATE, jamais par un compteur ; règle en vigueur : `bascule-reprise`, section « Ordre des sources », 10/08/2026]

## Template d'incident + auto-incident

L'**auto-incident** est une maxime always-on (le DÉCLENCHEUR : à chaque erreur réelle de ma part, ouvrir un incident + CRV modulé). Le **template et le détail vivent ici** :

```
INCIDENT #NNN | <date>
  Symptôme    : ce qui a été observé (faits, pas interprétation).
  Racine      : la cause réelle une fois trouvée (pas le symptôme).
  Fix durable : ce qui est gravé pour que ça ne revienne pas (compétence/maxime touchée).
  Statut      : OUVERT / RÉSOLU / GRAVÉ.
  Leçon       : si généralisable → router vers la consolidation skill-check.
```

La `<date>` du gabarit (et toute heure qui s'y écrit) se LIT à une source, jamais ne se calcule : section « Une heure écrite se LIT, jamais ne se calcule », plus bas.

Ordre strict (maxime **servir-d'abord**) : (1) servir l'humain, (2) PUIS traiter l'incident. L'incident s'écrit dans R, sa leçon durable passe par la consolidation `skill-check`. Dogfood = **incident #001** (à une reprise, council relancé comme si la définition du CRV était perdue alors qu'elle était disponible : même racine que le flag périmé, s'ancrer sur une représentation plausible au lieu d'aller voir la source vivante).

Dogfood = **incident #002** (24/06/26, parallélisme inter-conversations) : en persistant un handoff, le pointeur `_LATEST` GLOBAL unique a été bumpé alors qu'il indexait un AUTRE chantier parallèle, quasi-écrasant sa reprise. **Racine** : un pointeur de reprise global unique ne peut pas servir N chantiers concurrents (last-writer-wins, et chaque worker croit pointer SON propre handoff). **Fix durable gravé** : pointeurs de reprise **par chantier de droit** (champ `latest_par_chantier[<chantier>]` dans `_LATEST.json`, toujours **ADDITIF**) ; la reprise d'un chantier précis lit `latest_par_chantier[chantier]` via la phrase descriptive, **JAMAIS le `latest` nu** (ambigu sous parallélisme) ; et sur tout fichier partagé sous concurrence, **ADD plutôt que REPLACE**, le couloir `_LATEST` n'est le couloir d'AUCUN worker. C'est l'instance concrète de la cloison inter-conversations (un changement fait en conv parallèle est invisible et invérifiable ici) : exiger la visu sur l'état PARTAGÉ réel avant d'écrire (maxime M2).

## Redondance de la persistance (composée, gravé le 20/06/26)

La base R est un **porteur** : sa survie obéit à deux doctrines distinctes, citées ici, jamais redéfinies (factorisation du 20/06).

- **Redondance** → `redondance-multi-canal` : R vit sur au moins 2 canaux indépendants (double hébergeur, clé en mémoire ET dans le fil), chacun vérifié (sha256 plus aller-retour), rafraîchi à chaque bascule. Le critère d'indépendance et l'audit de fiabilité des hôtes (anciennement « lot C ») vivent désormais là-bas.
- **Repli** → `fallback-partout` (maxime always-on) : si les hôtes tombent, descendre la chaîne (la cascade des conversations reconstruit R, qui y est cité ; [Depuis le 10/08/2026, l'ordre de ce repli : l'archive La Solution d'abord (`chercher_archive`, `lire_transcript`), la cascade de la plateforme ensuite, en dernier recours] en dernier filet, le handoff voyage inline dans le fil).

Instanciation propre au registre : le porteur est R, son ultime recours de reconstruction est la cascade (R est cité dans les convs). Le mécanisme d'écriture (chiffrement, double upload, flag-de-version) reste `bascule-reprise §6`.

## Mise à jour (point de capture)

- **À la bascule** : `bascule-reprise` rafraîchit déjà les binaires (§6/§9) ; le même geste rafraîchit la base R et **avance le marqueur de fraîcheur**. Pas de rituel en plus.
- **À la demande** (« mets à jour le registre », « état du chantier »).
- **Sur changement d'état structurant** : un lot bascule de [OUVERT] à [FAIT], un incident s'ouvre, une décision d'archi tombe.
- **Marqueur de fraîcheur** (parade péremption silencieuse) : toujours tenir *dernière maj = <date> ; base persistée à jour jusqu'à = <date> ; écart*. Écart non nul = à re-persister à la prochaine bascule, visible dès l'ouverture. **L'écart est aussi une GÂCHETTE de reconstitution (gravé le 18/06/26) : un écart non nul signale que le snapshot R est potentiellement DOMINÉ, donc ne pas s'y ancrer comme état final, puiser au VIVANT (cascade des convs récentes lue à fond + disque/notes courants) [SUPERSÉDÉ le 10/08/2026 pour l'ordre : le vivant se lit par La Solution d'abord (bus, `dernier_forward`, `chercher_archive`), la cascade de la plateforme en dernier recours] et différer contre R jusqu'à re-vérification. C'est le versant mécanique de la garde pré-action « source précise ET vivante » (maxime M2) : R ne fait autorité que CONFIRMÉ à jour.** Les dates et heures du marqueur se LISENT, jamais ne se calculent : section « Une heure écrite se LIT, jamais ne se calcule », plus bas.
- **Deux écarts distincts, même patron de gâchette (gravé le 18/06/26).** L'écart de CE registre = snapshot R vs base R persistée (la gâchette de reconstitution ci-dessus). À ne JAMAIS confondre avec l'écart de la **Lignée** = fenêtre patchnote vs `data.py`, qui gouverne la régénération des **documents** : écart Lignée = 0 → régénération DIRECTE depuis la base persistée (rapide, fiable, QA rastérisation conservée) ; écart Lignée > 0 → reverser les deltas d'abord, PUIS régénérer (la mécanique complète vit dans `dossier-patchnote`, le geste de capture qui fait bouger l'écart vit dans `skill-forge`). Un seul écart Lignée gouverne les DEUX PDF (Lignée IT + variante grand public, base `data.py` partagée). Même patron « écart non nul = ne pas servir un état périmé », deux bases, deux instruments.
- **Un TROISIÈME écart, l'écart de RENDU (greffe du 02/09/2026, handoff 2026-09-01#4).** Il ne porte ni sur R ni sur la Lignée mais sur le VOLUME livré : c'est la liste des lots déposés depuis le dernier fichier RENDU (le PDF réellement produit, nommé avec son sha256), que ce fichier ait été publié ou non. Un handoff qui recompte un volume repart de ce rendu et y ajoute ces lots ; il ne repart JAMAIS du dernier PUBLIÉ, qui est plus ancien et fait disparaître en silence tout lot déposé entre les deux. Même patron « écart non nul = ne pas servir un état périmé », troisième base : le rendu. La règle, le cas payé et la gâchette vivent dans la section « Ce qu'un handoff recopie sans le mesurer » ci-dessous.

Même esprit que le trou silencieux de memoire-gouvernance et le marqueur du patchnote.

## Commit par jalon = filet de rollback (greffe, déjà en vigueur)

Doctrine explicite, déjà DOGFOODÉE par CE chantier (greffe G-CH5) : un chantier au long cours pose **un commit local propre par JALON**, pas par tour, pas par fichier, mais à chaque palier qui se tient (un lot bascule [FAIT], une greffe validée, un incident résolu, une décision d'archi gravée). Le jalon est l'unité atomique de progrès du registre ; le commit est son **filet de rollback** : si le pas suivant casse, on retombe sur le dernier jalon net plutôt que sur un état hybride. C'est le pendant *granulaire* de la re-persistance de R à la bascule (§ ci-dessus) : la bascule persiste le PORTEUR R sur ses canaux, le commit-par-jalon ancre l'HISTORIQUE local entre deux bascules.

- **Aligné sur le flag de hiérarchie.** Le bon moment pour commiter = l'instant où un flag change ([OUVERT]→[FAIT], incident OUVERT→RÉSOLU). Le message de commit nomme le jalon, pas le diff. Un jalon = un commit cohérent qui passerait seul.
- **Filet, pas porteur.** Le commit local est un point de retour, jamais la source de vérité de l'état (R prime, toujours) ni un canal de survie (la redondance reste `redondance-multi-canal`). Il ne dispense d'aucune des deux disciplines : il les complète entre les bascules.
- **Garde de propreté.** Ne JAMAIS commiter un état hybride (un lot à moitié basculé, un incident écrit sans sa racine). Un jalon sale n'est pas un filet, c'est un piège : on y retomberait sur du cassé. Si le palier n'est pas net, on finit le palier avant de commiter.

Déjà pratiqué ici (le worktree de chantier commite par jalon) ; cette section grave la PRATIQUE en DOCTRINE pour qu'un autre chantier la reprenne sans l'avoir inventée.

### Le commit par jalon se pose dans le WORKTREE, jamais dans l'arbre partagé (greffe 2026-07-25)

La phrase ci-dessus dit « le worktree de chantier commite par jalon ». Le **worktree** n'y est pas un détail d'implémentation : c'est la moitié qui rend la doctrine sûre. Deux fois dans la nuit du 24 au 25/07, un commit a été posé dans l'arbre partagé (`[racine-locale]`), et le dégât n'est pas celui qu'on attend.

- **Ce n'est pas un conflit d'édition, c'est une divergence silencieuse.** Le commit déplace le HEAD commun ; `git merge --ff-only origin/main` cesse de passer chez les autres (il refuse dès qu'il existe UN commit local que le distant n'a pas) ; les organes qui rafraîchissent AVANT de copier, le baker, le rattrapage de dette, échouent en **fail-soft** puis copient depuis un arbre périmé. Le registre annonce « à jour » en déployant du vieux. Aucune de ces marches ne fait de bruit.
- **L'arbre commun n'est pas non plus un endroit où DÉTENIR du travail.** Mesuré en direct le 25/07 : des éditions non commitées y ont été effacées par l'opération git d'une autre session. Elles n'ont survécu que parce qu'elles étaient déjà parties depuis un worktree. Une session peut réécrire l'arbre partagé sous vos pieds, sans intention hostile et sans avertissement.
- **La collision n'est jamais un prétexte pour différer** (ordre 18/07) : l'écosystème est bâti pour le parallèle. Le geste est toujours le même, `worktree add ../l-<chantier>-wt -b chantier/<nom> origin/main`, `add` par chemins **explicites**, commit, `fetch` + `rebase origin/main`, `push origin HEAD:main`, puis `merge --ff-only origin/main` sur l'arbre partagé pour le remettre à niveau sans rien détruire. Le `push` rejeté parce que `origin` a bougé pendant la passe est le cas NORMAL d'un dépôt vif : on rejoue fetch/rebase/push, on ne force jamais. [SUPERSÉDÉ le 07/12/2026 pour « `fetch` + `rebase origin/main` », « `merge --ff-only origin/main` sur l'arbre partagé » et « on rejoue fetch/rebase/push » : ne plus rebaser, ni merger dans l'arbre partagé ; la fin de branche se fait dans le worktree dédié, `git merge --ff-only origin/main` puis `git push origin HEAD:main`, et un push rejeté se rejoue par ce même couple, jamais forcé ; restent en vigueur le worktree `../l-<chantier>-wt` posé sur origin/main, l'`add` par chemins explicites et le refus de forcer ; règle en vigueur : CLAUDE.md du dépôt, section WORKTREE, et `~/.claude/CLAUDE.md`, puce WORKTREES (fin de branche), 27/09/2026]
- **Un garde le tient, et il laisse passer.** Hook `pre-commit` (`engine/hooks/git/pre-commit`, déployé hors de l'arbre dans `[racine-locale]`) : il refuse le commit dans l'arbre principal, laisse passer tout worktree lié, reste **fail-soft** si git ne répond pas, et porte une échappatoire consciente `[ecosysteme]_ARBRE_PARTAGE_OK=1` nommée dans son refus. Il discrimine en comparant le répertoire git au répertoire git **commun** (deux chemins résolus), jamais en cherchant un libellé dans un chemin.

Surface Chat (sans hook) : la même conduite s'applique par discipline, la mémoire `on-ne-commite-pas-dans-l-arbre-partage` la porte là où aucun garde ne mord.

## Patterns d'orchestration de boucle autonome (greffes)

Le registre tenait l'ÉTAT d'un chantier ; ces patterns disent comment ORCHESTRER une boucle de chantier qui avance sous incertitude, en partie ou en totalité sans la main de l'humain. Ils consolident dans le registre des leçons d'exploration autonome ; ils ne contredisent rien au-dessus, ils l'outillent.

### Arbre d'hypothèses : explorer sous incertitude sans perdre les leçons

Quand un chantier explore une question dont la réponse n'est pas connue (quelle archi, quelle cause-racine, quelle option tient), structurer l'exploration en **arbre d'hypothèses** plutôt qu'en file plate de tentatives :

- Chaque tentative est un **NŒUD** portant trois champs durs : **résultat** (ce qui s'est passé, faits), **preuve** (la trace qui l'établit, pas une impression), **leçon** (ce qu'on en retient pour la suite). Un nœud sans preuve n'est pas un nœud, c'est une opinion.
- Les **leçons REMONTENT l'arbre** : une leçon tirée d'une branche morte informe le nœud parent, donc les branches sœurs encore ouvertes n'y rejouent pas la même impasse. C'est la mécanique qui empêche l'exploration de tourner en rond, exactement le défaut que le registre corrige déjà sur l'ÉTAT (couches contradictoires), appliqué ici à la RECHERCHE.
- **Coordinateur PERSISTANT, exécuteurs JETABLES** : un fil coordinateur tient l'arbre (les nœuds, les leçons remontées, le front ouvert) et survit ; les explorations de branche sont des exécuteurs jetables (un sous-agent, un run cloud, une passe) qui font UN nœud puis disparaissent en ne laissant que {résultat, preuve, leçon}. Le coordinateur est au registre ce que la base R est à l'état : la colonne durable ; les exécuteurs ne persistent rien d'autre que leur nœud. C'est la forme « recherche » du shared-nothing : un seul écrit l'arbre, les autres rendent un nœud.

Composition : la **capitalisation** des leçons durables (graver / étudier / balayer une leçon au-delà du chantier) reste du ressort de `moisson-de-council` ; l'arbre ici est l'INSTRUMENT D'EXPLORATION d'un chantier (état de la recherche en cours), pas le puits terminal des leçons de l'écosystème. Le registre tient l'arbre vivant ; ce qui en sort de durable est routé, pas gravé ici (entrée « la leçon qui remonte d'un nœud d'arbre d'hypothèses » de `moisson-de-council`, 12/12/2026). [src Harbor, Apache 2.0]

### Les 5 briques d'une boucle de chantier autonome (checklist)

Avant de lancer un chantier en boucle autonome (qui avance sans la main de l'humain à chaque pas), vérifier les **cinq briques** ; il en manque une et la boucle n'est pas réellement autonome, elle est juste lancée :

1. **(a) Automatisation / déclencheur**, un événement (cron, signal, fin d'un pas) RÉVEILLE la boucle ; elle ne dépend pas d'un humain pour démarrer chaque itération. Le catalogue de ces déclencheurs vit dans le chantier `automatisation-planifiee` (voir la note ci-dessous).
2. **(b) Worktrees isolés**, chaque fil de la boucle travaille dans son propre worktree / write-scope (doctrine `write-scope-statique`) : collisions impossibles par construction, c'est le préalable au parallélisme.
3. **(c) Skills**, la boucle s'appuie sur l'arsenal de compétences pour le savoir-faire, elle ne réimplémente pas la doctrine à chaque run.
4. **(d) Connecteurs / MCP**, les outils externes (repo, web, services) par lesquels la boucle agit sur le monde, pas seulement sur du texte.
5. **(e) Sous-agents au rôle CODEUR ≠ VÉRIFICATEUR**, la boucle sépare qui PRODUIT de qui CONTRÔLE : un sous-agent fait, un AUTRE vérifie. Jamais le même qui s'auto-valide (c'est l'esprit du moteur de rigueur appliqué à l'orchestration : le contrôle est un rôle distinct, comme président jamais candidat).

Checklist, pas recette : on coche les cinq avant de qualifier une boucle d'autonome, on nomme celle qui manque sinon. [src IOexk-Md8vs]

### Pipeline de rôles chaînés

Un chantier peut s'orchestrer comme une **chaîne de rôles** où la sortie de l'un est l'entrée du suivant : **office-hours → plan → build → review → QA → ship**. Chaque maillon a un livrable net et un critère de passage au suivant ; le maillon **review** et le maillon **QA** sont les gardes (codeur ≠ vérificateur de la brique (e) instancié sur la chaîne). Le **commit par jalon** ci-dessus marque naturellement le franchissement d'un maillon : un jalon = un maillon passé. Le registre suit l'avancement de la chaîne via les flags de hiérarchie (chaque rôle = un lot flaggé). [src GitStack]

### Mode nocturne / différé d'amélioration récursive

Une boucle d'amélioration (réviser, durcir, consolider un chantier) n'a pas à tourner sous les yeux de l'humain : elle peut s'exécuter **en différé / la nuit**, quand l'attention humaine n'est pas requise au pas-à-pas. Le travail lourd (balayage, re-vérification, passes d'affûtage) se programme hors fenêtre active ; au réveil, l'humain lit un RAPPORT (pas un fil à dérouler), et tranche ce qui est PROPOSE-ONLY. C'est l'usage temporel des briques (a)+(e) : déclencheur cron + rôles séparés, exécutés quand la main humaine dort. La discipline de partition reste entière : une boucle nocturne tranche l'OPÉRATIONNEL et REMONTE le crucial (jamais une mutation de fond sans OK), exactement comme les routines planifiées. [src 4E0Gl9fryr0]

**Trigger événementiel externe lance un chantier (note).** Le déclencheur (a) peut être un ÉVÉNEMENT EXTERNE (un cron, un webhook, l'arrivée d'un fichier) qui lance une routine **qui RAISONNE**, un agent à prompt cold qui lit l'état réel et décide, à l'opposé d'un workflow rigide type n8n câblé en dur. Cette mécanique (catalogue des routines cron/cloud, prompts froids auto-suffisants, partition AUTO-OK / PROPOSE-ONLY) vit dans le chantier `automatisation-planifiee` (`state/automatisation-planifiee.md`), PAS ici : le registre cite le pattern comme brique (a) d'une boucle, le catalogue des déclencheurs concrets est là-bas.

<!-- greffe-ecart-de-rendu-2026-09-02 -->

## Ce qu'un handoff recopie sans le mesurer (greffes du 02/09/2026)

Le registre existe parce que le handoff est lossy. Deux façons précises dont il perd ont été mesurées sur le chantier brochure-paris-client : il RECOMPTE un volume depuis la mauvaise base (sous-section ci-dessous), et il RECOPIE un item de reste sans l'avoir sondé (section « Un item de RESTE peut désigner le mauvais outil, et personne ne le vérifie », gravée le 09/09/2026, plus bas, après les sections « Une heure écrite se LIT, jamais ne se calcule », « Anti-doublon », « Honnêteté de mécanisme » et « Descente de la description vers le corps »). Dans les deux cas la ligne recopiée a l'air d'un fait ; c'est ce qui la rend invisible.

### L'arithmétique d'un volume repart du dernier RENDU, jamais du dernier PUBLIÉ (greffe du 02/09/2026)

Source : handoff de clôture de la session Chat 2026-09-01#4 (clé R2 `chat-forward/inbox/2026-09-01#4/000002.json`), leçon 4, verbatim : « registre-de-chantier : un handoff qui refait l'arithmetique d'un volume enumere les lots deposes depuis le dernier RENDU, pas depuis le dernier PUBLIE (les neuf fiches de #2 avaient disparu de la carte de #3). » <!-- accents-ok : verbatim du handoff, tapé sans accents -->

**Le cas.** Sur client, le dernier PUBLIÉ était le v12 (Tables sha b8ac8022, Spots sha 91d39a51, sur travel.[societe].paris). La session #2 a déposé neuf fiches par-dessus, dans un RENDU non publié. La session #3, en refaisant la carte du volume dans son handoff, est repartie du v12 publié : les neuf fiches de #2 n'étaient plus dans la carte, et personne n'a rougi, parce qu'une carte recomptée depuis un fichier publié et vérifié par sha a toutes les apparences d'une carte juste. La carte v13 de la session #4 (15 rubriques, 79 fiches) a dû les réintégrer une par une.

**Pourquoi le publié piège.** Le publié est l'état BON CONNU le plus visible (une URL, un sha, une preuve) ; `bascule-reprise` demande justement de repartir du dernier état bon connu. Mais « bon connu » et « le plus récent » ne coïncident pas : entre un publié et le rendu suivant vivent des lots déposés, validés, jamais publiés. Repartir du publié est un `git reset` silencieux sur tout ce qui a été fait depuis.

**La règle.**
1. Tout handoff, tout registre, toute carte qui porte un TOTAL (fiches, lots, pages, entrées) nomme sa BASE : le dernier fichier RENDU, avec son chemin et son sha256, publié ou non. Le PUBLIÉ n'est une base qu'à la condition mesurée qu'aucun rendu ne lui soit postérieur.
2. La carte se construit par ADDITION : base rendue + chaque lot déposé depuis, listé nominativement avec sa session d'origine. Le total est la somme, jamais un chiffre recopié du handoff précédent.
3. Un lot déposé qui n'apparaît pas dans la carte suivante est un INCIDENT (template ci-dessus), pas un arrondi : il s'ouvre dans R avec sa racine.
4. Forme mécanique de la base, une ligne, dans tout handoff qui porte un total : `BASE-RENDU: <fichier> (sha <8 hex>) ; lots déposés depuis : <n> (<liste>) ; total = <n>`. Un total sans cette ligne est un total recopié.

**Test haiku-capable (une question fermée) :** « La carte de ce handoff a-t-elle été recomptée en partant du fichier RENDU le plus récent, nommé avec son sha, et en y ajoutant nominativement chaque lot déposé depuis ? » Non = le total est recopié, on ne l'envoie pas.

**Composition.** L'écart de RENDU est le troisième écart de la section « Mise à jour » ; `bascule-reprise` (repartir du dernier état bon connu) garde son sens et reçoit ici sa précision : bon connu ET le plus récent. `dossier-patchnote` fait déjà la même chose pour les compétences (fenêtre d'un flush = `git diff <tag précédent>..HEAD`), c'est le même patron appliqué au volume livré.

automatisme: CÂBLÉ le 29/09/2026 (vérificateur adverse, faute TAB-14) dans le hook Stop DÉJÀ enregistré sur les deux surfaces, `engine/op_guard.py` branche (f) `detect_handoff_recopie` (plutôt qu'un Nième hook à enregistrer) : sur tout fichier `handoffs/<chantier>/*.md` écrit dans le tour, R = item de reste identique au handoff précédent sans marque de sonde, O = item qui nomme un outil sans « docstring lue » ni commande complète, B = carte avec total sans `BASE-RENDU:` ; banc `engine/test_op_guard.py` (huit cas `HANDOFF_CAS`), rejeu sur les 52 handoffs du chantier brochure-paris-client : R 4, B 2, O 19. Spécification d'origine, conservée : engine/hooks/handoff_recopie_gate.py (Stop, fail-soft) : quand la réponse porte un handoff (marqueur HANDOFF, [moisson-recoltee] ou CARTE v<n>) ET un total (« <n> fiches|lots|pages|entrées »), exige une ligne `BASE-RENDU:` portant un sha de 8 hex ; banc engine/hooks/banc_handoff_recopie.py deux polarités sur le cas réel (carte de #3 sans base = ROUGE ; carte v13 avec `BASE-RENDU: rendu #2 ... ; lots déposés depuis : 9` = VERT) ; à enregistrer au Stop sur les DEUX surfaces (profil CLI et projet Code). D'ici là, cette section et le test fermé portent seuls, sur toute surface. [CORRIGÉ le 07/12/2026 : l'enregistrement au Stop sur les deux surfaces est FAIT, par la branche (f) `detect_handoff_recopie` de `engine/op_guard.py`, hook Stop déjà enregistré ; « à enregistrer » et « D'ici là » ne valent plus ; les deux fichiers de la spécification d'origine, `engine/hooks/handoff_recopie_gate.py` et `engine/hooks/banc_handoff_recopie.py`, n'ont jamais été créés (absents de `git ls-files` et de tout l'historique git) ; source : `engine/op_guard.py`, `engine/test_op_guard.py` (`HANDOFF_CAS`)]

## Une heure écrite se LIT, jamais ne se calcule (greffe du 07/12/2026, constat P33)

Toute heure écrite dans un état, un handoff, un journal ou un compte rendu se LIT à une source qui la donne, jamais ne se calcule de tête. Trois sources, et elles seules : l'horloge du nœud (`Get-Date -Format 'dd/MM/yyyy HH:mm'` dans PowerShell, heure locale ; jamais une variable `TZ` du shell, qui rend l'UTC sous Git Bash sans erreur), l'horodatage d'un commit (`git log -1 --format=%ci <sha>`), l'horodatage d'un événement (bus, signal, journal d'un ouvrier, fichier). Une session Chat sans horloge à portée la lit par le pont (`run_powershell` sur le nœud) ou écrit l'heure du commit qu'elle vient de pousser.

- **Déclencheur** : « j'écris une heure ». Au moment de taper « à 08 h 05 », « fin à 09:10 », un `"ts"` de `_LATEST.json` ou « AU <date> à <heure> » d'une section d'état : d'où vient ce chiffre ? Lu à une des trois sources, il s'écrit ; estimé, déduit d'un autre chiffre (« poussé à 07 h 44, donc 08 h 00 maintenant »), il ne s'écrit pas, on le lit d'abord.
- **Cas payé (07/12/2026, section 21.7 de l'état d'audit-ecosysteme-competences)** : la session Chat 2026-12-07#12 a écrit « 08 h 00 » et « 08 h 05 » dans l'état par un commit de 07 h 44 (`d7954a9`). La mesure de la garde sur les commits du 06 et du 07/12/2026 en a trouvé neuf de la même espèce (un `ts` de `_LATEST.json` ou une heure d'état écrits de 2 à 20 minutes AVANT d'arriver) : la faute est récurrente, pas un accident.
- **Une heure VISÉE n'est pas une heure lue** : un créneau, une heure planifiée, une échéance (« relance à 09 h 30 », « prochaine passe 05 h 15 ») s'écrivent comme telles, avec leur marque de futur.
- **Automatisme** : `engine/garde_heures_ecrites.py` (une heure lue ne peut pas être postérieure au commit qui l'écrit : elle relève, sur les lignes ajoutées de `state/**`, `handoffs/**` et des fichiers « journal », toute heure postérieure à l'heure du commit ; heures citées entre « » ou backticks et heures visées ignorées). Câblée au workflow `garde-heures-ecrites.yml` (PR, manuel, cron de secours), à la passe quotidienne de [noeud] (`engine/gates/gates_locaux_ls.py`, alerte ntfy sur rouge) et au rejeu `--plage` d'un ouvrier avant sa poussée. Elle ne voit pas une heure calculée ANTÉRIEURE à la vraie (une heure UTC prise pour locale l'hiver) : contre celle-là, seule la règle ci-dessus porte.
- **Compose** : la clause [HORLOGE] des missions d'ouvriers (leçon `2026-12-07-le-journal-d-un-ouvrier-s-horodate-par-get-date.md`, moitié compétence dans spawn-cli-autonome), le gate `engine/jour_local_gate.py` pour le code. Ici, le texte des états et des handoffs.

## Anti-doublon

- **dossier-patchnote** versionne les COMPÉTENCES (Lignée) ; ici on tient l'ÉTAT du chantier. Deux instruments Gouvernance, deux bases persistées, zéro recouvrement. Garde anti-confusion de nom : « registre des compétences » = Lignée (patchnote) ; « registre de chantier » = ici.
- **bascule-reprise** TRANSPORTE et PERSISTE (assemble le paquet, chiffre, double-hôte, round-trip) ; le registre est le CONTENU canonique qu'elle transporte, pas le transport. À la bascule, les deux coopèrent : bascule-reprise porte le geste, le registre porte l'état.
- **memoire-gouvernance** RANGE la mémoire (couches, hygiène, tri) ; le registre n'est pas une note mémoire, c'est une base persistée à part, gouvernée par sa propre convention.
- **redondance-multi-canal** GOUVERNE le standard de survie des porteurs (au moins 2 canaux indépendants, vérifiés, rafraîchis) ; le registre est un porteur qui s'y conforme, il ne le redéfinit pas. Le repli quand les canaux tombent reste `fallback-partout`.

## Honnêteté de mécanisme

Pas de tour en arrière-plan : le registre n'avance que dans le tour où on le met à jour. La base R ne se re-persiste qu'à une bascule ou à la demande. « Vivant » = tenu à jour à chaque changement structurant dans le fil, jamais en continu.

## Descente de la description vers le corps (08/08/2026)

> Re-routage sous `doctrine/routage-plutot-que-compression.md` : un champ à plafond DUR
> plateforme ne porte que ce qui DÉCLENCHE ; la machinerie descend au corps illimité.
> Le corps ci-dessus développe déjà ces points ; ce bloc conserve le **libellé exact
> d'avant re-routage**, mot pour mot, pour qu'aucune formulation ne soit perdue et que
> la preuve de non-perte reste mécanique.

Description d'avant re-routage (958 caractères), verbatim : [SUPERSÉDÉ le 07/12/2026 pour « R lu EN PREMIER » : ne plus lire le registre en premier ; le premier geste est `dernier_handoff(chantier)` puis le bus, qui en donnent le pointeur, et le registre se lit ensuite comme état canonique ; le verbatim ci-dessous reste mot pour mot comme preuve de non-perte ; règle en vigueur : `bascule-reprise`, section « Ordre des sources », 10/08/2026]

Registre de chantier : tient l'état CANONIQUE et vivant d'un giga-chantier (chef d'orchestre ou autre), la colonne durable remplaçant les handoffs lossy à couches accrétées. Sibling de dossier-patchnote dans la famille Gouvernance : un INSTRUMENT (convention, anatomie, protocole, marqueur de fraîcheur) au-dessus d'une base R persistée qui grossit ; en divergence, R prime. Porte les flags de hiérarchie, la reprise à tout point sans dégradation (R lu EN PREMIER, version non porteuse), le template d'incident et le détail de l'auto-incident. S'AUTO-DÉCLENCHE quand on lit ou met à jour l'état d'un chantier suivi, à la bascule (avec bascule-reprise) et à l'ouverture d'un incident. DÉCLENCHEURS EXPLICITES : 'registre de chantier', 'état du chantier'. Ne double ni dossier-patchnote (versions des compétences), ni bascule-reprise (transporte/persiste), ni memoire-gouvernance (range la mémoire), ni redondance-multi-canal (gouverne la survie des porteurs).

## Un item de RESTE peut désigner le mauvais outil, et personne ne le vérifie (gravé le 09/09/2026)

Seconde moitié de la section « Ce qu'un handoff recopie sans le mesurer » (plus haut) : elle en porte le versant RECOPIE d'un item de reste ; le versant RECOMPTE d'un volume est là-haut.

Un reste se recopie de handoff en handoff, et cette recopie est fidèle par construction : c'est même
sa vertu. Le défaut est là. Quand un item NOMME un outil (un script, une commande) ou porte une
parenthèse technique héritée (« exige un second argument », « purger avec »), cette désignation
traverse les fils sans que personne ne l'ouvre. Elle peut être fausse depuis le début, ou l'être
devenue, et le fil qui la reçoit n'a aucun moyen de le savoir : elle lui arrive avec l'autorité d'un
fait établi.

**La règle, au moment de RECOPIER.** Un item de reste qui nomme un outil ne se recopie pas sans avoir
lu ce que cet outil FAIT : sa docstring, son aide en ligne, sa première ligne utile. Le geste coûte
quelques secondes, il se fait au point de capture, et il vaut mieux que la découverte au moment
d'exécuter, quand le contexte du fil d'origine est mort.

**TELL, et il est visible sans rien ouvrir.** Un item recopié MOT POUR MOT sur plusieurs bascules
successives, dont la partie technique n'a jamais bougé : personne ne l'a relu, chacun l'a transporté.
`huissier-de-livraison` porte le versant jumeau (exécuter la première commande avant de relayer un
geste prescrit) ; ici vit le versant CAPTURE, celui qui empêche la fausse désignation d'entrer dans le
registre.

<!-- greffe-trace-de-sonde-dans-l-item-2026-09-02 -->
**Complément du lot forgé le 02/09/2026 (leçon 6 de `chantiers/2026-08-27-moisson-chat16-lecons.md`, session Chat 2026-08-27#16), les deux gestes que cette section ne portait pas encore.** Le cas payé : « Purge du lot paris-client-transit (effacer.py exige un second argument) » a voyagé au moins trois sessions ; `effacer.py` est l'effacement de personnes et de véhicules d'une photo par YOLOv8 et LaMa, sans aucun rapport avec R2, et le « second argument » est le fichier de sortie de l'inpainting. Une observation exacte sur le mauvais objet a immunisé l'item contre toute sonde. (1) **La trace de la sonde vit DANS l'item** : `docstring lue : <usage exact>`. Un item qui nomme un outil sans cette trace est un item recopié, donc SUSPECT, au même titre qu'un total sans `BASE-RENDU:` (section « Ce qu'un handoff recopie sans le mesurer », ci-dessus). (2) **Un outil qui ne fait pas ce que l'item lui prête** : l'item est RÉÉCRIT (l'état courant reste net, on n'empile pas une couche), et l'outil réel se cherche sur le disque du chantier avant d'être fabriqué (`[competence-privee]` §9, « Chercher l'INSTRUMENT du chantier »). Test haiku-capable, une question fermée : ai-je lu, dans CETTE session, la docstring ou l'aide de l'outil que cet item nomme, avant de le recopier ? Non = je la lis maintenant, ou l'item porte la marque « non sondé ». automatisme: CÂBLÉ le 29/09/2026, contrôle O de la branche (f) de `engine/op_guard.py` : tout item de RESTE qui nomme un fichier `.py`, `.ps1`, `.cmd` ou `.sh` porte `docstring lue`, `usage :` ou `sondé`, ou donne la commande complète (interpréteur + outil + argument, qui EST l'usage lu).


## Avant d'OUVRIR un chantier de reprise sur un « Reste : X » (gravé le 23/09/2026)

Un focus de session éteinte qui dit « Reste : X » n'est pas un chantier tant que trois lectures n'ont
pas répondu non. (1) La SUITE a-t-elle fait X ? Sessions postérieures du même jour au registre, puis
`git log origin/main --since=<jour> --grep=<mot de X>` et les branches de ces sessions. (2) Que veut
dire X dans l'écosystème ? `git grep "<X>" origin/main -- skills/ delivered/` : le sens maison prime
sur le sens courant. (3) Où vit la matière ? Sur une autre surface (Chat, mémoire Chat, dépôt tiers),
ce n'est pas un chantier d'ingénierie du dépôt. Si l'une répond, on n'ouvre pas : une ligne datée au
registre suffit.

Cas fondateur : `brochures-societe-livraison-plugin`, ouvert le 12/09 sur « Reste : livraison par le
plugin », alors que la session suivante du même soir l'avait fait (`0a1d80f5`, publication des
compétences par le plugin) ; 41 jours de faux ACTIF, clos par le CDO le 23/09. Leçon
`2026-09-23-un-reste-de-focus-se-verifie-contre-la-suite-avant-d-ouvrir-un-chantier`.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « Registre de chantier » (transcrit « registre du chantier »), « état du chantier » (« l'état du chantier », « où en est le chantier »), « mets à jour le registre ».
- **Sortie parlée.** Jamais lus : la base persistée, les flags entre crochets, la ligne de base de rendu, les empreintes, les clés. La voix rend l'état en trois phrases au plus (ce qui est fait, ce qui est prioritaire, ce qui bloque) ; le registre complet reste côté machine et la voix dit où.
- **Total dit à l'oral.** Un volume prononcé (fiches, lots, pages) se recompte depuis le dernier RENDU, jamais le dernier publié, AVANT d'être dit : un chiffre entendu se retient plus qu'un chiffre lu, et se corrige plus mal.
- **Ne pas demander** « je mets à jour le registre ? » après un changement structurant : la mise à jour est due.
- **Travail de fond.** Réécriture de la base, incident au template, commit par jalon dans le worktree (jamais l'arbre partagé) et re-persistance partent à un ouvrier côté machine qui livre seul.
- **Attente.** Jamais « j'attends la fin du rendu puis j'écris le registre » : l'ouvrier qui produit le rendu écrit lui-même la base de rendu et le registre.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
