---
name: moisson-de-council
portee: ouverte
description: "passe froide : Moisson de council : troisième porte de moisson de l'écosystème, par la SOURCE. Auto-incident moissonne l'erreur, bilan-de-raisonnement le raisonnement, celle-ci le COUNCIL, et, élargie, le PIPELINE DE VÉRIFICATION CLOS (passe froide : baseline pré-prod + réconciliation du delta post-prod, signal non-bloquant). Après chaque council SUBSTANTIEL, capitalise les leçons durables : déclencheur systématique, conclusion sélective ; sous le seuil, silence total. Tri par la racine générale : graver / étudier / balayer. Sortie : le tri tranché se route sans go (procuration du 22/07/2026). Route vers skill-check (compétence) ou memoire-gouvernance (mémoire). S'AUTO-DÉCLENCHE en sortie de council substantiel via le chef d'orchestre. DÉCLENCHEURS EXPLICITES : 'moisson du council', 'capitalise le council', 'passe froide'. Jamais noyé dans un copier-coller. Distincte de bilan (raisonnement), auto-incident (erreur), skill-check (décide), CRV (avant prod)."
---

# Moisson de council

> Déplacé de la description le 03/12/2026 (plafond de 1024 octets UTF-8, sonde `python engine/sonde_description_octets.py --seulement moisson-de-council`) : « (frontière, architecture, arbitrage réutilisable) »

La troisième porte de moisson de l'écosystème. Trois mécanismes capitalisent des leçons durables, distingués par leur **SOURCE** : `auto-incident` (registre-de-chantier) moissonne une **ERREUR**, `bilan-de-raisonnement` moissonne **mon RAISONNEMENT** sur une tâche, et celle-ci moissonne un **COUNCIL**. Même trame de tri, même routage, source différente : elle est le pendant council-sourcé du trio.

Née de l'extraction de la « consolidation continue » hors de `skill-check` (verdict du 10e homme : un réflexe automatique greffé sur un outil d'audit à la demande dénature l'outil, le mode d'échec même que le cycle de vérification existe pour empêcher). Elle **ORCHESTRE, elle n'absorbe pas** : elle appelle le tri et route, elle ne stocke pas le contenu des leçons en elle-même.

## Quand (auto, en sortie de council)

Déclenchement **automatique en sortie de council**, enclenché par le chef d'orchestre (pas un mot-trigger ; même posture que le bilan-éclair). Mais seulement sur un council **substantiel**.

- **Seuil (qui doit mordre).** Un council est substantiel s'il a tranché une **frontière**, une **architecture**, ou un **arbitrage réutilisable**. Pas un oui/non, pas une validation de routine, pas une recherche factuelle.
- **Sous le seuil : SILENCE TOTAL.** Pas même un « rien de net ». Un council mineur ne déclenche aucune sortie : c'est ce qui empêche la moisson de devenir une taxe rituelle sur chaque council (sinon l'écosystème apprend à l'ignorer).
- **Déclencheur systématique, conclusion sélective.** Au-dessus du seuil, le tri tourne toujours ; il ne grave que sur **gain net durable**. « Rien de net » reste une sortie fréquente et valide. Même forme que la question à resurfacer de `memoire-gouvernance` : test systématique, action sélective.
- **Invocation explicite** : `moisson du council` / `capitalise le council` forcent le tri quel que soit le contexte ; `passe froide` force la passe froide (section la passe froide ci-dessous).

## Garde souveraine

La valeur est dans la **machinerie** (le tri plus le routage), jamais dans l'accumulation. Ne jamais dériver en « tout est une leçon » : un council qui ne laisse aucune leçon généralisable n'en produit pas, et on l'assume en une ligne (ou en silence, sous le seuil). La sortie est une **PROPOSITION** à l'utilisateur, jamais une gravure automatique : l'humain reste la barrière **DEVANT**, pas derrière ; son jugement est la fonctionnalité, la moisson la lui présente pour que rien ne file. La gravure auto des remontées **mineures**, avec un moyen d'annuler, est un second temps, pas maintenant. [SUPERSÉDÉ le 07/12/2026 pour « jamais une gravure automatique » et « un second temps, pas maintenant » : ne plus attendre le go de l'humain pour graver une leçon tranchée GRAVER, ni réserver la gravure sans go aux remontées mineures ; je tranche, je route et je le dis dans le tour ; reste en vigueur : jamais « tout est une leçon », le tri graver / étudier / balayer présenté une ligne par candidate pour que rien ne file, le routage vers `skill-check` puis `skill-forge` ou vers `memoire-gouvernance`, le retour arrière par git, et la remontée à l'humain d'un vrai choix stratégique qui touche le cœur de La Solution ou d'un effet irréversible ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026, et `lessons/2026-07-22-procuration-elargie-chef-absolu.md`, 22/07/2026 ; même règle dans `bilan-de-raisonnement` et `bilan-de-livraison`, puce « Zéro autorisation »]

## Les trois branches (jugées par la racine générale)

Tout ne se grave pas. Pour chaque leçon-candidate, juger la **racine générale** :

- **GRAVER** si la racine est SOLIDE : on voit le principe plus large ET de vrais cas futurs qu'il couvre. Graver une nuance à racine générale (le tronc général pour la portée, le cas précis en branche fine), via « Enrichir = élargir » de `skill-check`.
- **METTRE À L'ÉTUDE** si la racine est PLAUSIBLE mais pas prouvée : le bon niveau d'abstraction demande un council pour le trouver. File à l'étude, candidat « solution tierce ». Jamais graver une racine spéculative depuis un seul cas.
- **BALAYER** si pas de racine générale : propre au cas, sans récurrence future.

Sortie = `graver / étudier / balayer` plus la raison, **une ligne par candidate**, plafonnée à l'essentiel (jamais un mur ; risque de flood réel si chaque council substantiel sort cinq candidates).

## Routage (composer, ne pas doubler)

La moisson **n'écrit rien elle-même** en mémoire ni en compétence : elle triage et délègue, exactement comme le CRV délègue council et skill-check.

- Leçon = **changement de compétence** (graft, nouvelle règle, nouveau skill) → handoff à **`skill-check`** (qui décide), puis **`skill-forge`** (qui livre).
- Leçon = **mémoire** (note, profil, préséance d'une source) → handoff à **`memoire-gouvernance`** (qui range et étage).

Quand le tri conclut **GRAVER**, la gravure-trace n'est pas recopiée ici : elle est **PRODUITE par le contrat du `moteur-d-apprentissage-continu`** (temps 4 : objet canonique `DÉCOUVERTE → RACINE vs SYMPTÔME → GRAVURE → STATUT`, marqué CAPITALISÉ, dédoublonné), puis routée par `memoire-gouvernance` (réflexe d'écriture M9) vers sa couche. La moisson reste **PROPOSITION** : c'est après le go de l'humain (ou la règle d'auto-gravure des remontées mineures, second temps) que la gravure-trace s'exécute. [SUPERSÉDÉ le 07/12/2026 pour « après le go de l'humain (ou la règle d'auto-gravure des remontées mineures, second temps) » : ne plus attendre de go, la gravure-trace s'exécute dès que le tri conclut GRAVER, pour toute leçon ; reste en vigueur : la trace produite par le contrat du `moteur-d-apprentissage-continu` puis routée par `memoire-gouvernance`, et la remontée à l'humain d'un vrai choix stratégique qui touche le cœur de La Solution ou d'un effet irréversible ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026, et `lessons/2026-07-22-procuration-elargie-chef-absolu.md`, 22/07/2026] La moisson **DÉCIDE** de graver une leçon de council ; le moteur **PRODUIT** l'objet-trace canonique.

## Entrée : la leçon qui remonte d'un nœud d'arbre d'hypothèses (12/12/2026)

`registre-de-chantier` (section « Arbre d'hypothèses ») structure l'exploration d'un chantier incertain en NŒUDS {résultat, preuve, leçon} dont les leçons remontent l'arbre, et renvoie ici leur capitalisation au-delà du chantier. Le pont est donc revendiqué ici : une leçon arrivée à la RACINE d'un arbre (ou portée par un nœud qui clôt une branche) est une leçon-candidate de cette moisson, au même titre que la sortie d'un council substantiel.

- **Même trame, rien de neuf** : elle passe par le tri par la racine générale ci-dessus (graver / étudier / balayer, une ligne par candidate) et par le même routage ; aucune seconde trame, aucun second seuil.
- **Le nœud apporte sa preuve** : un nœud sans preuve n'est pas un nœud (règle de l'arbre), donc une leçon d'arbre sans trace ne se grave pas, elle se met au mieux à l'étude.
- **Frontière** : l'arbre vivant, son front ouvert et ses leçons locales restent au registre ; seule la leçon qui vaut au-delà du chantier passe ici. Une impasse due à une ERREUR reste à `auto-incident`, un coincement de MON raisonnement reste à `bilan-de-raisonnement`.
- **Quand** : à la fermeture d'une branche ou de l'arbre, dans le tour où le coordinateur l'écrit ; jamais en arrière-plan.

## Élargissement de source : la passe froide (passe froide sur le pipeline de vérification clos)

Idée de l'humain, tranchée par le moteur lui-même (CT boosté + dogfood, 2026-06-28, verdict APPROUVÉ-AVEC-VERROUS). **la passe froide n'est NI un nouveau skill NI un siège de council** : c'est un **élargissement de la SOURCE** de cette moisson. Là où le cœur moissonne *le council*, la passe froide moissonne l'**objet composé du pipeline de vérification CLOS** (council + cycle de vérification + leurs sorties), en **passe froide / instance fraîche / temporellement séparée**. Routage, pas accrétion (doctrine `routage-plutôt-que-compression`). C'est le pendant « pipeline entier » de la source, jamais un organe de plus.

**Ce qui est neuf est la RÉCONCILIATION, pas une « double passe ».** La passe pré-prod EST la passe froide mono-passe déjà tranchée, simplement ré-étiquetée comme moment-baseline ; graver « double passe » comme strate serait l'anti-accrétion que `transfert-routage` interdit. Le seul organe neuf gravé ici = le **comparateur** intention-prédite (baseline pré-prod) vs résultat-réalisé (post-prod).

### Les sept garde-fous (non négociables, codés en dur)
- **G1, frontière de source.** Lit l'OBJET COMPOSÉ clos. PAS mon raisonnement en session (sinon = `bilan-de-raisonnement`), PAS le council seul (sinon = le cœur de cette moisson). Frontière croisée, renvoi réciproque.
- **G2, externe / confinement.** Ne SIÈGE pas, ne touche AUCUN gate du cycle, ne remplace PAS le 10e homme. Il observe l'objet clos, il n'entre jamais dans la machinerie. La passe pré-prod ne *juge* donc pas (juger avant-prod = le cycle) : elle LIT et FIGE une baseline.
- **G3, digest sous seuil.** Silence total si rien de net ; JAMAIS systématique. Mord sur l'ACTE de réconciliation, pas seulement sur sa sortie : deux lectures « rien de net » = pas de réconciliation du tout.
- **G4, re-tour borné (fork A, tranché par l'humain 2026-06-28).** AUCUN pouvoir de relance. **Dépose un SIGNAL non-bloquant** au propriétaire, qui décide. *Bascule documentée inerte (variante B), seulement si l'humain l'exige : relance réelle capée à 1 ET comptée DANS le plafond de 3 du cycle, critère BINAIRE + EXTERNE, jamais « si nécessaire ». A et B restent orthogonaux : les deux moments de la passe froide sont son analyse propre, ils ne consomment jamais une relance.*
- **G5, input figé par protocole, DEUX VOLETS (le seul fil qui le distingue de `bilan`).** JAMAIS le transcript, jamais un flux vif, des deux côtés temporels.
  - *Volet pré-prod (baseline)* : verdict du président + sorties du cycle + delta intention/résultat consigné + bilan du 10e homme.
  - *Volet post-prod* : (a) le livrable tel que mis en prod ; (b) le rapport de delta intention→résultat tel que réalisé, produit à la clôture ; (c) les findings pré-prod de la passe froide déposés comme artefact clos. Si l'un de ces artefacts n'existe pas encore : la lecture post-prod **NE SE DÉCLENCHE PAS** (silence, G3) plutôt que d'aller reconstruire l'état depuis une source vive.
- **G6, honnêteté de fraîcheur (ré-armée pour la fenêtre temporelle).** Les deux lectures sont le MÊME modèle. La séparation temporelle élargit la **largeur** (dé-contextualisation = registre groupthink CONTEXTUEL), elle **n'augmente pas** l'impartialité de fond : un angle mort d'entraînement présent en pré-prod le sera en post-prod ; deux lectures concordantes ne valent PAS preuve de robustesse. Ne jamais vendre le recroisement comme un gain d'objectivité.
- **G7, déclencheur externe binaire + porteur + péremption (gardien de la DURÉE entre les deux moments).** La lecture post-prod ne peut PAS s'auto-saisir (sinon méta-arbitre auto-saisi = le mode d'échec rédhibitoire). Elle est armée par un événement **EXTERNE et BINAIRE** (livré+poussé / CI vert / déployé / utilisé au moins une fois en réel), jamais un « si pertinent ». Le finding pré-prod vit dans le **dossier d'archive à déclenchement étroit** de `memoire-gouvernance` (jamais une note = filtre de masse), avec une clé de corrélation vers son objet composé. Un finding orphelin (objet jamais mis en prod, ou prod sans artefact clos au-delà de l'horizon) est capitalisé seul par le routage normal OU balayé en clair, jamais conservé indéfiniment.

### Baseline puis réconciliation (la condition de l'humain, sans accréter de strate)
1. **Baseline (pré-prod).** la passe froide mono-passe lit et FIGE les artefacts pré-prod. Pas de jugement autonome (G2). Sortie : la baseline déposée comme artefact clos (G7).
2. **Re-présentation (post-prod), armée par G7.** Quand l'objet acquiert son artefact post-prod, on RE-PRÉSENTE à la passe froide l'objet composé **augmenté** = un NOUVEL objet composé clos à lire.
3. **Réconciliation = l'organe neuf.** Recroise la baseline pré-prod close vs le résultat post-prod clos et sort **UNIQUEMENT le DELTA** : ce que la baseline n'avait pas anticipé, ce qui n'a émergé qu'en post-prod, ce qui a changé. Jamais l'union brute des deux lectures (sinon on gonfle au lieu d'élargir = viole la garde souveraine). Jamais le POURQUOI-cognitif d'un manque (= `bilan-de-raisonnement`) : seulement l'ÉCART entre artefacts. Jamais ses propres propositions déjà gravées/routées (anti-circularité, puits terminal préservé). C'est ce recroisement qui **élargit** l'ensemble des commentaires sur l'idée/le projet, le but exact de l'humain.
4. **Non-gating.** La sortie réconciliée ne retient ni ne conditionne JAMAIS la livraison. « Réconcilie avant de livrer » = avant livraison du **SIGNAL** de la passe froide, pas de l'objet (déjà en prod). Sous seuil = silence.

### Largeur (la passe froide) vs convergence (le propriétaire) : division du travail
Ordre 2026-06-28 : **la passe froide ÉLARGIT** (il ratisse large, ouvre l'espace de tout ce que le recroisement fait remonter) ; **le propriétaire / Claude CONVERGE** (à chaque fois, donne [noeud] recommandation la plus en adéquation avec le besoin EXACT). Trois verrous :
- (a) La convergence de Claude **ne re-déclenche PAS** le pipeline (pas une boucle 4 déguisée) : c'est une lecture-décision en session sur le signal déposé, sans nouveau tour de council/cycle.
- (b) **Traçabilité** : avant de resserrer, citer d'abord la largeur froide INTACTE (ou son résumé fidèle), pour que l'humain voie ce qui est écarté et que le biais contextuel de Claude-en-session ne re-noie pas la passe froide.
- (c) **Clause profil** : sortie par défaut vers un proche = la convergence resserrée et vulgarisée (la largeur reste en substrat) ; vers l'humain = la largeur EST consultable. la passe froide **PROPOSE**, il ne décide ni ne grave jamais.

### Fire / nom / routage
- **Fire** : APRÈS clôture complète du pipeline ; sur décision FONDATRICE (mode CT boosté) ou invocation explicite ; pour un proche à fond. [NOTÉ le 08/12/2026 : NOMINATIF un proche, raison écrite par l'humain dans le message qui a fait naître la passe froide, le 27/06/2026 à 23:55 UTC (Claude Code sur [noeud], session 9659066a, archive clé R2 `[cle-archive]`) : « un proche il faut à fond lui envoyer des CT boosté sur ses idées, 0 économie de tokens » ; même ordre que celui du 16/06/2026 porté par `llm-council` (élagage d'horizon « tu pourrais bien lui être très utile »). La portée nominative tient par ces ordres datés]
- **Nom** : la passe froide (pas « chef de la sécurité »).
- **Routage** : comme le cœur, vers `skill-check` (compétence) et `memoire-gouvernance` (mémoire), en PROPOSITION. Distinct par la SOURCE de `bilan` (raisonnement, des deux côtés temporels), `auto-incident` (erreur), `cycle-rigoureux-verification` (avant-prod, que la passe froide ne double pas : il enjambe pré/post-prod sur l'objet composé sans toucher ses gates).

## File « à l'étude »

Les candidats « à l'étude » vivent dans un **dossier d'archive à déclenchement étroit** (motif d'archive de `memoire-gouvernance`), **jamais en note explicite** : une file en note saturerait le cap de notes que l'hygiène cherche justement à réduire. Le dossier dédié se crée à son premier vrai volume ; en deçà, la file tient ici, courte.

**Contenu inaugural (semé le 21/06/26, par le council fondateur de cette compétence) :**

1. **Foyer canonique de la trame de tri** (garde du 10e homme). La trame `graver / étudier / balayer` est aujourd'hui à moitié dans `skill-check`, à moitié re-citée dans `bilan-de-raisonnement`. Lui donner UN foyer canonique unique vers lequel les trois capteurs (auto-incident, bilan, moisson) **renvoient**, au lieu de la recopier. Racine plausible ; le bon niveau d'abstraction reste à trouver au council.
2. **Relecture des leçons gravées.** Le trio moissonne mais ne se **relit** pas : rien ne défausse une leçon gravée qui n'a jamais resservi. Concevoir ce mécanisme de relecture (recoupe le réflexe anti-obsolescence). Racine plausible ; abstraction à trouver au council.

## Frontières (carve-outs durs)

- **vs `bilan-de-raisonnement`** = la **SOURCE**. La moisson prend le **council** ; le bilan prend **mon raisonnement** sur la tâche. Un council DANS une tâche : la moisson capitalise ce que le council a *tranché*, le bilan extrait où mon raisonnement a *coincé ou porté*. Jamais l'un ne moissonne l'objet de l'autre. Vu de l'extérieur, un council est une tâche : c'est précisément pourquoi la frontière est la **source**, pas le moment.
- **vs `auto-incident`** (registre-de-chantier) = council vs **erreur**. Une erreur survenue pendant un council relève de l'auto-incident, pas de la moisson.
- **vs `skill-check`** = la moisson **PROPOSE** des changements de compétence ; skill-check **DÉCIDE** et audite. La moisson ne réimplémente jamais l'audit.
- **vs `cycle-rigoureux-verification`** (CRV) = la moisson capitalise **APRÈS** ; le CRV vérifie un artefact **AVANT** la prod. On peut enchaîner CRV (avant livraison) puis moisson (après le council qui a tranché).
- **la passe froide (élargissement de source, section dédiée ci-dessus)** = même moisson, source élargie au pipeline de vérification clos ; enjambe pré/post-prod sur l'objet composé. Distinct de `bilan` par la SOURCE **des deux côtés temporels** (artefacts figés vs raisonnement in-session), du cœur par le scope (pipeline entier vs council seul), du CRV parce qu'il n'en touche aucun gate.

Chaque voisin porte le renvoi réciproque, pour zéro référence morte.

## Anti-circularité et dogfood

- **Puits terminal.** La moisson écrit en mémoire (via `memoire-gouvernance`) ou propose une compétence (via `skill-check`) ; elle ne **relance aucune orchestration**. Pas de circularité.
- **Elle orchestre, ne réimplémente pas.** Le mécanisme « tirer dans tous les sens, élaguer, intégrer en concrétisations sophistiquées » EST le cœur du cycle de vérification (relancer pour élaguer et sortir des angles) ; la moisson l'orchestre et en nourrit le tri, elle ne le recode pas.
- **Dogfood.** Un changement de la moisson passe par la moisson elle-même. Sinon elle rejouerait l'échec « la surface avance pendant que la machinerie régresse ».

## Honnêteté de mécanisme

La moisson n'agit que **dans le tour** où le council se clôt : elle ne tourne pas en arrière-plan entre deux messages. Ce qu'elle garantit, c'est qu'une leçon tranchée en council ne **meurt plus** à la fin de la conversation : elle est captée, triée par la racine, et routée vers sa couche de persistance, ou écartée en clair.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)
- **Déclencheurs oraux.** « moisson du council » arrive en « moisson du conseil » ou « moisson du counsel » ; « capitalise le council » en « capitalise le conseil » ; « passe froide » en « passe froide », « passe froide », « la passe Choupi ».
- **Sortie parlée.** Les lignes « graver / étudier / balayer » ne se lisent pas en liste : la voix dit combien de leçons sont à graver et nomme la plus forte en une phrase. Le détail (une ligne par candidate, sa raison, son routage) part côté machine.
- **Sous le seuil, silence total, y compris en vocal** : un council mineur ne produit pas même une phrase.
- **La proposition reste une proposition.** La gravure attend le go de l'humain : à l'oral, un « on grave ? » unique et fermé sur le LOT, jamais une question par candidate. La moisson elle-même ne se demande jamais (« tu veux que je fasse la moisson ? » est interdit). [SUPERSÉDÉ le 07/12/2026 pour « La gravure attend le go de l'humain » et « on grave ? » : ne plus poser « on grave ? » ; à l'oral, la voix annonce le lot gravé en une phrase ; reste en vigueur : jamais une question par candidate, la moisson ne se demande jamais, et la remontée à l'humain d'un vrai choix stratégique qui touche le cœur de La Solution ou d'un effet irréversible ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026, et `lessons/2026-07-22-procuration-elargie-chef-absolu.md`, 22/07/2026]
- **Travail de fond.** Après le go, la gravure (handoff à `skill-check` puis `skill-forge`, ou à `memoire-gouvernance`) part à un ouvrier côté machine (`spawn-cli-autonome`) qui commite, pousse et notifie. [SUPERSÉDÉ le 07/12/2026 pour « Après le go » : la gravure part sans go, dès le tri ; reste en vigueur : l'ouvrier côté machine qui commite, pousse et notifie ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026] La passe froide, à froid et temporellement séparée, est par nature un ouvrier côté machine, jamais un tour de voix.
- **Attente.** Aucun plan « j'attends le verdict puis je grave » : après expiration de l'outil d'attente, seule la lecture reste ; l'ouvrier grave seul.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
