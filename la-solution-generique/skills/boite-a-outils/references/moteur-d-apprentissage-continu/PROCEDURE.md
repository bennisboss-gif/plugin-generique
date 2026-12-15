---
name: moteur-d-apprentissage-continu
portee: ouverte
description: "Moteur d'apprentissage continu (lot A) : reflexe ALWAYS-ON de capitalisation systematique. A chaque DECOUVERTE, diagnostic, motif recurrent, raccourci ou correctif trouve en travaillant (PAS les erreurs = M7) : grave la solution, tranche RACINE vs SYMPTOME (indetermine permis), depose un CANDIDAT-RACINE passif si ca engage un chantier, laisse une TRACE EXPLOITABLE indexee + dedoublonnee, jamais noyee dans le handoff. Soeur de skill-check, PUITS TERMINAL STRICT : ecrit en memoire, ne re-emet ni council/CRV/skill-check/signal (zero circularite) ; M9 route vers registre-de-chantier ou memoire-gouvernance. Machinerie + test d'admission = dans le CORPS. NE DOUBLE NI M7 (erreurs), NI M9 (route), NI bilan-de-raisonnement (post-tache), NI journal-de-bord (logs). DECLENCHEURS EXPLICITES : 'capitalise ca', 'trace exploitable' (le verbe graver est a skill-check). Jamais noye dans un copier-coller."
---

# Moteur d'apprentissage continu (lot A)

Le réflexe qui fait qu'une trouvaille ne se perd jamais. À chaque fois que je découvre quelque chose en travaillant - un diagnostic, un raccourci, un piège, un correctif, un motif qui revient - ce moteur intercepte AVANT que la trouvaille ne se dissolve dans le flux du fil courant, la grave, tranche si c'est une cause profonde ou juste un symptôme, et laisse une trace que mon futur moi (ou un autre worker) pourra ré-exploiter.

C'est la demande directe de l'humain (27/06/2026) : instituer un réflexe SYSTÉMIQUE de capitalisation, parce que « le petit plus » - laisser une trace exploitable d'une découverte - n'était garanti par rien. Cas vécu le jour même : un `git pull` sur la branche d'une autre conversation (worktree partagé) a été annulé (symptôme réglé) sans que la cause soit gravée (le GESTE 0 disait « git pull » alors qu'en worktree partagé ça merge dans la branche d'autrui). Symptôme corrigé, racine perdue. C'est exactement le trou que ce moteur ferme.

## Pourquoi c'est un vrai trou (constat honnête, anti-complaisance)

Les disciplines existantes ne couvrent que des morceaux, et aucune ne garantit la capitalisation d'une DÉCOUVERTE hors-erreur :

- **M7 (auto-incident)** : déclencheur = ERREUR / interruption / dégradation / dérive **seulement**. Une découverte ou un raccourci trouvé sans qu'il y ait eu faute ne le déclenche pas.
- **M9 (réflexe d'écriture en mémoire)** : se déclenche quand J'ÉCRIS DÉJÀ une note (il route ce que j'écris vers la bonne couche). Il ne déclenche pas l'acte de capitaliser une trouvaille que je n'avais pas pensé à écrire.
- **bilan-de-raisonnement** : INVOQUÉ (pas always-on), POST-tâche, et il lit mon RAISONNEMENT (frictions / gains / méthode), pas un fait technique découvert en plein milieu d'une tâche.
- **registre-de-chantier** : c'est la MAISON de la trace (cas d'école, incidents, backlog) - mais rien ne GARANTIT qu'une découverte y soit routée. La maison existe ; le réflexe qui y dépose manquait.

Le manquant exact = **un réflexe TOUJOURS-ACTIF, à déclencheur LARGE, avec trace GARANTIE.** Ce moteur est ce réflexe.

## Le déclencheur - gâchette binaire, puis test d'admission

Correction du council (convergence des conseillers aveugles A/B/C/D/E + 2 présidents ; council essaim du 27/06/2026 : conseiller A gemini-flash, B deepseek, C glm-5.2, D qwen3.7-max, E cohere, source `handoffs/lot-a-apprentissage/2026-06-27T063500Z-conception-moteur-apprentissage-continu.md`) : un déclencheur « sémantique » (« découverte », « diagnostic », « raccourci ») classé EN LIGNE à chaque pas est une gâchette active-classifieuse qui viole le budget d'attention. On scinde en deux étages.

**Étage 1 - la GÂCHETTE (always-on, binaire, minimale).** Un seul réflexe qui mord en ligne : *« viens-je de trouver quelque chose qui resservira, hors-erreur et hors-méthode ? »*. Rien de plus. Pas de classification fine dans la maxime. Si oui, on charge la machinerie de ce corps ; sinon, on continue sans coût.

**Étage 2 - le TEST D'ADMISSION (dans la machinerie, pas dans la gâchette).** Avant tout déclenchement complet du contrat, trois questions binaires :
1. **Réemploi** : cette trouvaille peut-elle resservir HORS du fil courant ?
2. **Actionnabilité** : peut-on l'écrire sous la forme « si contexte X, faire ou éviter Y, parce que Z » ?
3. **Nouveauté** : n'est-elle pas DÉJÀ capturée dans une maison connue (dédup avant gravure) ?

Règle : **moins de deux oui → ne pas déclencher** (on ne grave pas le bruit). Doute → trace ultra-courte (une ligne indexée), sans tag racine, sans candidat chantier. Ce test remplace l'ancienne « règle de proportionnalité » qui n'était qu'un vœu pieux : c'est désormais une garde exécutable.

**Ce que la gâchette couvre une fois admis** : découverte (fait système/outil qui resservira), diagnostic (le POURQUOI d'un comportement, même sans bug), motif récurrent (2e occurrence), raccourci (chemin plus court/sûr), correctif réutilisable.

**Ce qui NE déclenche JAMAIS** :
- une **erreur / dégradation / dérive** → M7 (auto-incident). M7 peut appeler ce moteur EN AVAL pour la seule trace réutilisable, mais l'ouverture d'incident reste à M7 (sens unique formalisé plus bas).
- un fait **trivial / jetable / propre au seul fil** → bruit, on s'abstient.
- une **rétro-analyse de méthode** → bilan-de-raisonnement.

## Le contrat en quatre temps (la machinerie - toujours présente quand le moteur tourne)

C'est le cœur. L'ordre est garanti ; chaque temps est non sautable (le temps 3 est conditionnel et PASSIF).

1. **GRAVER** la trouvaille : la solution, le raccourci, le correctif, le diagnostic - en clair, réutilisable, pas un renvoi vague.

2. **TRANCHER racine vs symptôme - par HEURISTIQUE MÉCANIQUE, pas par enquête.** Le council a relevé (conseillers A/B/C/D/E) que la question ouverte « est-ce la cause ? » produit soit de fausses racines, soit une mini-enquête qui hache la tâche. Règle binaire :
 - **RACINE** si le correctif/la découverte modifie un INVARIANT, une règle de compétence, un fichier de config, une doctrine, ou un comportement always-on.
 - **SYMPTÔME** si le correctif est LOCAL à une instance, un fil, un cas particulier.
 - **INDÉTERMINÉ (autorisé explicitement)** si l'heuristique ne tranche pas : on pose le flag `RACINE-NON-TRANCHÉE` et on passe au temps 4 SANS bloquer. Interdit de délibérer plus de deux échanges sur ce point (anti-cérémonie). Si symptôme, on note quand même la cause pressentie pour ne pas la reperdre.

3. **DÉPÔT PASSIF du CANDIDAT-RACINE (conditionnel, si racine engage un chantier) - JAMAIS une émission.** Correction du council « dépôt passif du candidat-racine » (P1), UNANIME (conseillers A/B/C/D + 2 présidents) : lever directement un item de backlog ou un signal `TO-<propriétaire>` serait une émission d'action vers un fil tiers, ce qui CASSE le puits terminal. À la place : le moteur **dépose dans la maison** un bloc structuré tagué `CANDIDAT-RACINE` (description de la cause pressentie + chantier concerné). C'est le chantier qui, lors de sa PROPRE revue/flush, ASPIRE le candidat et crée le ticket. Le moteur ne réveille personne, ne crée pas le backlog, n'émet pas de signal. Il dépose et se tait.

4. **TRACE EXPLOITABLE** : produire l'objet canonique structuré + indexé + **dédoublonné** (vérifier que la même leçon n'est pas déjà gravée sous d'autres mots - garde anti-duplication des conseillers A et E) + **marqué `CAPITALISÉ`** (flag + id de fil + timestamp). Format canonique réutilisé du dogfood CRV : `DÉCOUVERTE → RACINE vs SYMPTÔME → GRAVURE (correctif/raccourci) → STATUT`. Le moteur PRODUIT cet objet ; **le réflexe d'écriture en mémoire (M9) le ROUTE** vers la bonne couche physique (ordre verrouillé, voir frontière M9). Jamais un fait noyé dans la prose du handoff.

**SORTIE** : trouvaille gravée, nature tranchée (racine / symptôme / indéterminé), candidat-racine déposé passivement si besoin, trace marquée `CAPITALISÉ` et routée. Le moteur s'arrête là - **puits terminal strict**.

## Puits terminal - la garde anti-circularité (souveraine)

Le moteur ÉCRIT en mémoire et **n'en ré-émet rien** : il ne relance NI council, NI CRV, NI skill-check, NI bilan, NI signal d'action vers un autre fil. Sinon une découverte déclencherait un council qui produirait une découverte qui déclencherait un council - boucle infinie. C'est exactement la frontière posée par le CRV (section « moteur d'apprentissage continu ») : le CRV vérifie un OBJET ponctuel, ce moteur capitalise un ÉVÉNEMENT continu ; orthogonaux, jamais imbriqués. Le moteur se branche en aval, de lui-même, et se tait.

**Anti-circularité par LECTURE (garde « anti-circularité par lecture » (P6), dissidence retenue du council).** Une trace fraîche, relue par un autre worker, ne doit pas être re-traitée comme une « découverte » qui reboucle. Deux verrous cumulés : (a) chaque trace émise porte le flag `CAPITALISÉ` (+ id de fil + timestamp) ; la gâchette IGNORE toute lecture qui le porte. (b) la gâchette ne mord que sur un fait NÉ dans le fil courant, jamais sur un fait [noeud] dans une maison. Cheap, et ça casse la boucle d'auto-réflexivité.

Conséquence sur les compétences : si une trace révèle qu'une COMPÉTENCE devrait changer, le moteur **ne décide pas** la modif (ce serait ré-émettre vers skill-check). Il dépose la trace + un flag « candidat skill-check » dans la maison ; c'est l'invocation explicite ultérieure de skill-check qui tranchera. Garde anti-dilution (conseiller E) : le flag « candidat » est réservé aux motifs à vrai impact, pas levé à chaque trace, sinon il noie la priorité des audits réels. Le moteur informe, il n'ordonne jamais en aval. [SUPERSÉDÉ le 07/12/2026 pour « l'invocation explicite ultérieure de skill-check » : ne plus renvoyer à plus tard la moitié compétence d'une GRAVURE DE CONDUITE (réflexe, discipline, façon de faire) ; elle se livre en PAIRE {leçon + compétence} dans la même passe atomique, et un processus réutilisable part en compétence via skill-check dans la passe ; le puits terminal reste en vigueur pour un FAIT, une leçon, un diagnostic ; règle en vigueur : `doctrine/maximes.md`, N4 « discrimination de forme » (12/07/2026, sceau paire du 18/07/2026), et `CLAUDE.md`, BOUCLE FERMÉE (11/07/2026, « on ne diffère pas ce qui est atomique »), verrou `engine/crv_gate.py` `check_gravure_pair`]

## Où ça vit - délègue la MAISON, ne réimplémente aucun magasin

Le moteur est un RÉFLEXE, pas un magasin. Il PRODUIT l'objet canonique ; le ROUTAGE physique est délégué au **réflexe d'écriture en mémoire (M9)** (l'ordre est verrouillé : ce moteur en amont décide qu'il faut capitaliser et normalise le paquet ; M9 en aval le pose à la bonne couche). Destination par nature :

- **trace de chantier vivant** (cause/raccourci propre à un giga-chantier en cours) → `registre-de-chantier` (section traces / cas d'école / incident). Sa convention, son anatomie, son marqueur de fraîcheur font autorité.
- **fait durable transverse** (resservira hors de ce chantier) → `memoire-gouvernance` (range à sa couche, dédoublonne).
- **cas multi-maisons** (ex. « en worktree partagé, ne jamais git pull sans vérifier la branche/le propriétaire » : à la fois chantier et durable transverse) → règle MAISON PRIMAIRE + lien secondaire, jamais une double écriture divergente (garde du conseiller A). La primaire = la couche où le réemploi est le plus large.
- **motif récurrent touchant une compétence** → flag « candidat skill-check » déposé dans la maison, jamais une modif directe.

Il ne possède aucun fichier de stockage en propre : il CONSOMME les maisons existantes via le réflexe d'écriture en mémoire (M9). C'est la garde « budget d'attention » et « élaguer sans rétrécir » : un réflexe de plus, zéro magasin de plus.

- **Test état-vs-mémoire, aux temps 1 et 4** (avant de graver puis avant de router vers une mémoire native) : une seule question, « quelle commande me redonne ce fait ? ». Une commande existe (état d'un nœud, d'un chantier, d'une parité) : on grave la COMMANDE, jamais le fait ; aucune commande : on grave le fait. `state/`, `handoffs/`, `signals/`, `lessons/` sont hors périmètre, l'état y est chez lui. Source : `doctrine/etat-vs-memoire.md` (ordre du 07/08/2026), garde mécanique `engine/memoire/etat_memoire_gate.py` (PreToolUse).
- **Filtre de masse mémoire** (`doctrine/maximes.md`, N3) : un état de worker, un livrable ou un bloc volumineux ne va jamais en note native ; fait durable court vers sa maison, bloc complet au dépôt (`handoffs/`, `state/`) et un pointeur. Corps : `skills/memoire-gouvernance`.

## Placement - always-on noyau vs compétence (le fork tranché ici)

Le réflexe a **deux moitiés**, et elles ne vivent pas au même endroit (anti-accrétion sur la couche always-on, qui a un budget d'attention strict) :

- **La GÂCHETTE** = un **sliver always-on** BINAIRE, greffé au chef d'orchestre / aux gardes permanentes, à côté de l'auto-incident (M7) et du réflexe d'écriture en mémoire (M9). Un seul réflexe : « trouvaille réutilisable, non-erreur, non-méthode → charge la machinerie ». Pas de classification sémantique dans la maxime (sinon gâchette active-classifieuse, coûteuse en ligne - point fort des conseillers C et D du council). Net-neutre ou plus petit, comme l'exige la garde BUDGET D'ATTENTION.
- **La MACHINERIE** (test d'admission, contrat en quatre temps, heuristique racine/symptôme, formats, frontières, routage) = ce **corps de compétence**. C'est ici que vit le détail, jamais dans la maxime. On ne charge le corps que quand la gâchette mord.

C'est le même patron que les autres disciplines mûres (CRV, bilan-de-raisonnement, capteur-de-contexte) : un déclencheur léger always-on qui pointe vers un corps riche.

**Garde du 10e homme (l'angle où le council entier pouvait se tromper).** Le panel a stress-testé l'architecture INTERNE sans questionner la prémisse : faut-il un réflexe always-on de PLUS ? Le risque réel = ce moteur devient la N-ième maxime qui se chevauche avec l'auto-incident (M7), le réflexe d'écriture en mémoire (M9) et le bilan, et le gain net serait d'ÉLARGIR l'auto-incident (M7) (de « erreur » à « erreur OU découverte notable ») plutôt que d'ajouter une garde. Verdict tranché : on garde la compétence SÉPARÉE, parce que (a) l'auto-incident (M7) ouvre un INCIDENT (lourd, orthogonal à une simple capture de trouvaille), et (b) la garde anti-accrétion du CRV interdit de greffer un réflexe automatique sur une discipline existante (l'écueil dont le CRV est né). MAIS la condition de validité est gravée ici : la gâchette DOIT rester un sliver minimal. Le jour où elle grossirait au point de classifier en ligne, la fusion dans un auto-incident (M7) élargi redeviendrait préférable. C'est le test de non-régression de ce placement. La décision finale d'ajouter un always-on au noyau engage le budget d'attention de l'écosystème : elle revient à l'humain (signal fork déposé). [CORRIGÉ le 07/12/2026 : tranché par l'humain le 27/06/2026, option A, always-on séparé ; la gâchette est câblée au noyau, N4 GRAVURE SYSTÉMATIQUE de `doctrine/maximes.md` (« Corps = skills/moteur-d-apprentissage-continu »), aucun fork n'est plus ouvert ; source : `signals/2026-06-27T063554Z-RESOLVES-SIG-2026-06-27T064200Z-placement-gachette-always-on-applied.md`]

## Frontières (carte anti-références-mortes, anti-doublon)

- **M7 auto-incident** : ERREURS. Ce moteur = DÉCOUVERTES (hors-erreur). **Sens unique formalisé (correction du council « sens unique avec l'auto-incident », P5)** : M7 PEUT appeler ce moteur en aval pour la seule trace réutilisable ; ce moteur ne PEUT JAMAIS rappeler M7 ni rouvrir un incident. L'incident reste propriété de M7 ; la trace réutilisable est propriété de ce moteur. Les deux coexistent sans fusion ni doublon (cas vécu : en corrigeant un bug on trouve un raccourci - M7 garde l'incident, ce moteur garde le raccourci). Ne pas fusionner.
- **M9 réflexe d'écriture** : intercepte ce que J'ÉCRIS DÉJÀ et le ROUTE à la bonne couche. **Ordre verrouillé (correction du council « ordre verrouillé avec le réflexe d'écriture », P4)** : ce moteur (amont) DÉCIDE qu'il faut capitaliser et produit l'objet canonique normalisé ; M9 (aval) le route physiquement. Ce moteur ne réimplémente pas le routage de M9, il lui passe un paquet prêt. Pas de double-routage ni de veto croisé : amont décide, aval place.
- **bilan-de-raisonnement** : INVOQUÉ, post-tâche, lit le RAISONNEMENT (méthode). Ce moteur = always-on, en cours de tâche, capitalise un FAIT technique. Distincts.
- **moisson-de-council** : la moisson est un CAPTEUR-SOURCE (council) qui TRIE et PROPOSE ; quand elle conclut graver, elle DÉLÈGUE la production de l'objet-trace canonique à ce moteur (temps 4). Ce moteur ne ré-implémente pas le tri par la racine de la moisson ; la moisson ne ré-implémente pas le format-trace CAPITALISÉ de ce moteur. Renvoi réciproque, zéro référence morte, zéro doublon.
- **skill-check** : audit à la demande des compétences. Ce moteur ne décide jamais une modif de compétence - il dépose un candidat (réservé aux motifs à vrai impact). Sœur, pas doublon.
- **droit-au-but** (protocole oneshot) : réflexe de TRIAGE qui décide, AVANT d'agir, exécuter / résoudre une inconnue / demander (au doute : LIRE, pas DEMANDER). Ce moteur capitalise APRÈS coup une trouvaille réutilisable ; droit-au-but tranche EN AMONT si le geste part en oneshot. Orthogonaux. La leçon SOURCE de droit-au-but (`lessons/2026-07-18-droit-au-but-confirmation-seeking-vs-lecture.md`) a d'ailleurs été capitalisée via ce moteur (contrat quatre-temps : graver → trancher racine → candidat → trace CAPITALISÉE). Sœur, pas doublon.
- **registre-de-chantier / memoire-gouvernance / journal-de-bord** : les MAISONS. Ce moteur dépose chez elles (via le réflexe d'écriture en mémoire, M9), ne réimplémente aucun stockage. journal-de-bord = logs bruts de conv (message par message) ; ce moteur = leçon exploitable triée. Distincts.
- **CRV** : vérifie un objet pré-prod (ponctuel). Ce moteur capitalise un événement (continu). Orthogonaux, jamais imbriqués.
- **Boucle fermée (verrou `engine/crv_gate.py` `check_close_the_loop`)** : une leçon qui capte un défaut de conduite récurrent porte une ligne `automatisme: CABLE <Gx|gate>`, `automatisme: COUVERT <Gx>` ou `automatisme: IMPOSSIBLE <raison net-négatif budget d'attention>`, et n'est close que si l'automatisme mord dans la même PR ; sinon CI rouge. Exemple : la leçon droit-au-but citée plus haut porte `automatisme: COUVERT G6`. Source : `CLAUDE.md`, BOUCLE FERMÉE (ordre du 11/07/2026).
- **Gravure-paire (verrou `engine/crv_gate.py` `check_gravure_pair`)** : une gravure de conduite sous `lessons/**` sans moitié compétence dans la même PR fait rougir la CI. Source : `CLAUDE.md`, BOUCLE FERMÉE, « LE SCEAU / GRAVURE-PAIRE » (18/07/2026) ; `doctrine/maximes.md`, N4.

## Garde de tête : la valeur est dans le réflexe garanti, jamais la cérémonie

Né du constat que la trace exploitable n'était garantie par rien. La valeur EST la garantie de capture + le tranchage racine/symptôme, pas un nouveau rituel. Donc : pas de dossier lourd par trouvaille (une ligne indexée suffit souvent) ; pas de magasin nouveau ; pas de ré-émission en aval. Toute évolution future RENFORCE le réflexe et son contrat, jamais ne l'enterre sous une strate qui le ferait régresser (leçon CRV : la valeur est dans la machinerie, jamais l'habillage). Dogfood : un changement de ce moteur passe par le CRV.

## Déclenchement

- **Always-on (gâchette binaire)** : via le chef d'orchestre, sur le réflexe « trouvaille réutilisable, non-erreur, non-méthode ». Le déclenchement est garanti par la couche always-on ; le test d'admission et la machinerie vivent dans ce corps.
- **Explicites** : 'capitalise ça', 'grave la leçon', 'trace exploitable'. Jamais si noyé dans un copier-coller : rester inerte. [SUPERSÉDÉ le 07/12/2026 pour « 'grave la leçon' » pris comme déclencheur unique de ce moteur : ne plus traiter tout « grave » ici en renvoyant la moitié compétence à plus tard ; le mot « grave » appelle la gâchette N4, qui AIGUILLE par la forme : un fait, une leçon, un diagnostic, un correctif restent à ce moteur ; un processus ou une capacité réutilisable part en compétence via skill-check ; une gravure de conduite exige la PAIRE {leçon + compétence} dans la même passe ; les trois déclencheurs restent en vigueur ; règle en vigueur : `doctrine/maximes.md`, N4 « discrimination de forme » (12/07/2026, sceau paire du 18/07/2026), verrou `engine/crv_gate.py` `check_gravure_pair`]
- **Départage avec skill-check sur le mot « grave »** (« grave ça », « grave cette leçon » sont aussi des déclencheurs de skill-check) : c'est la forme de ce qu'on grave qui tranche, selon N4 ci-dessus (`doctrine/maximes.md`, N4 ; au moindre doute sur la forme, N4 dit de demander). Ce moteur garde la moitié FAIT ; skill-check garde la moitié COMPÉTENCE.
- **NE se déclenche PAS sur** : une erreur (→ auto-incident, M7), une demande de rétro-analyse de méthode (→ bilan-de-raisonnement), un fait trivial/jetable, une LECTURE de trace déjà marquée `CAPITALISÉ`.

## Famille (registre Lignée) - POINT OUVERT, pas un acquis [CORRIGÉ le 07/12/2026 : point soldé, voir la fin de la section]

Dissidence du council retenue (conseiller D, appuyée par le président) : la famille **01 Gouvernance** n'est PAS évidente. La Gouvernance dicte les règles et le routage (skill-check audite la STRUCTURE du système) ; ce moteur, lui, capitalise des FAITS et des leçons - il ne gouverne rien. Candidats plus justes : une lignée **Mémoire** (aux côtés de memoire-gouvernance) ou **Outillage**. On INSCRIT donc la famille comme **point ouvert à trancher au council de flush**, pas comme une décision figée. Quoi qu'il en soit, ce moteur n'est PAS dans le delta v0.16 (= 4 nouvelles : rappel-archive, vigie, resolveur-de-captcha, huissier-de-livraison) ; il s'ajoutera à un flush ULTÉRIEUR, après validation l'humain + installation disque + tranchage famille. [CORRIGÉ le 07/12/2026 : récit historique, soldé le 27/06/2026 : le moteur est entré au registre au flush v0.17 dans la famille Gouvernance (Gouvernance 15 vers 16), après le GO de l'humain et l'installation ; source : `state/flush-lignee-v016.md`, section « +2 vivantes (50 -> 52) » ; l'édition courante du registre se LIT dans `state/lignee-version-stamp.json`, jamais tapée ici]
## Une leçon gravée qui ne se tire pas au bon moment ne vaut rien (08/08/2026)

Cas mesuré, session client. La note du chantier portait, gravé lors d'une
session **précédente**, le piège exact du sourcing Wikimedia Commons (tirer
l'original rend un 429 ; la voie qui marche est le champ `thumburl` de l'API).
La note a été **lue au geste 0**. Le piège a quand même été **repayé quarante
minutes plus tard**, en écrivant un tirage direct.

Ce n'est pas une leçon sur Commons. C'est une leçon sur le **chaînage entre la
mémoire et le geste** : la lecture d'ouverture charge le contexte, elle ne
s'interpose pas au moment de l'action. Entre les deux il y a eu quinze appels
d'outil et un changement de sujet. Le piège était à la bonne place dans la
mémoire et absent au bon moment dans l'action. Le coût est double, puisqu'on a
payé l'apprentissage **et** la rechute.

Conséquence pour ce moteur, qui décide de la FORME sous laquelle une leçon est
capitalisée :

- **Toute leçon qui se formule « penser à » est une leçon inachevée.** Il faut
  la reformuler en « il n'y a plus moyen d'oublier parce que… ».
- Préférer systématiquement le **mécanisme** à la **discipline**. Ici, la bonne
  contre-mesure n'était pas de mieux se souvenir : c'était de sortir la voie qui
  marche du texte de la note et d'en faire une **fonction de l'atelier**
  (`thumburl(titre, largeur)`), pour qu'il n'y ait plus d'adresse à taper à la
  main. Le second passage est alors passé seul.
- Quand une leçon reste disciplinaire faute de mécanisme disponible, l'écrire
  avec son **déclencheur nommable** au présent de l'action (« j'écris un appel
  réseau vers une source déjà utilisée sur ce chantier »), pas au passé du
  constat.
- Pour un défaut de CONDUITE récurrent, ce cas « faute de mécanisme » n'existe
  pas : une gâchette est toujours câblable, et la seule échappatoire est
  `automatisme: IMPOSSIBLE` pour un coût net en attention, claim auditable à la
  revue (`CLAUDE.md`, BOUCLE FERMÉE, ordre du 11/07/2026 ; verrou
  `engine/crv_gate.py` `check_close_the_loop`).

Recoupe `tri-handoff-fiabilite-reprise` : une règle de fiabilité ne mord que si
le mécanisme la rend infaillible.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)
- **Déclencheurs oraux.** « capitalise ça » (transcrit parfois « capitalisa », « capital y ça »), « grave la leçon », « garde la leçon », « retiens ça pour plus tard », « trace exploitable ».
- **La gâchette ne mord pas seule en vocal.** Aucun hook ne tourne : c'est ce corps, une fois chargé, qui porte le réflexe. Une trouvaille faite pendant une conversation vocale (un raccourci, un diagnostic) se capte dans le tour, sans attendre le retour à l'écrit.
- **Sortie parlée.** On ne lit pas l'objet canonique (DÉCOUVERTE → RACINE vs SYMPTÔME → GRAVURE → STATUT), ni le flag CAPITALISÉ, ni un chemin. La voix dit « c'est capitalisé » et la leçon en une phrase, sous la forme « si X, faire Y ».
- **Pas d'autorisation.** Capitaliser est le réflexe lui-même : jamais « tu veux que je le note ? ».
- **Travail de fond.** L'écriture de la trace (dédoublonnage, dépôt chez `registre-de-chantier` ou `memoire-gouvernance` via M9, le réflexe d'écriture en mémoire) part à un ouvrier côté machine (`spawn-cli-autonome`) qui écrit et pousse. Le puits terminal tient : l'ouvrier n'émet ni council, ni vérification, ni signal.
- **Attente.** Une trace qui n'est pas partie avant l'expiration de l'outil d'attente est perdue (seule la lecture reste) : lancer l'ouvrier, ou déposer la trace, d'abord.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
