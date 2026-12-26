---
name: memoire-gouvernance
portee: ouverte
description: "Gouvernance de la mémoire long terme sous DOCTRINE D'EXTENSION À VOLONTÉ (souveraine : aucun contenu vivant comprimé ni tronqué, la mémoire S'ÉTEND) : trois couches (notes / souvenirs dérivés / compétences) + RÉSERVOIR externe non borné (repo) portant le complet/verbatim, routage vers la bonne couche, DÉVERSEMENT vers l'externe + pointeur pour désaturer (jamais compresser), dossiers d'archive à déclenchement étroit, tri d'obsolescence, factorisation vers sœur pour les descriptions (1024 dur en len(), alerte 90 %), garde narrative ferme (fidélité > place). S'AUTO-DÉCLENCHE dès que la MÉMOIRE est l'objet de la demande (« mémoire » / « ta mémoire », organiser ou agencer les couches, où vit une info), et sur toute revue/migration/déversement de mémoire, maintenance de profil, création de dossier d'archive, ou approche d'un plafond. Méthode + enforcement (skill-forge) : ici. C'est ici que vit la « Gestion mémoire long terme » que citent les compétences-profil."
---

# Mémoire Gouvernance

Les notes explicites sont la couche always-on critique, à rationner (plafond plateforme ~30 notes ; replace sûr < 4000 caractères sur la nouvelle valeur, mesuré). But, sous **DOCTRINE D'EXTENSION À VOLONTÉ** (souveraine) : qu'elles ne se remplissent jamais par accumulation passive, en routant chaque chose vers sa bonne couche, en élaguant le poids mort (tri d'obsolescence), et en **DÉVERSANT le complet vers le réservoir externe non borné** (le repo `[compte-github]/l`) pour ne garder que des **pointeurs courts**, JAMAIS en comprimant ni en laissant tronquer un contenu vivant. La mémoire complète vit dans l'externe ; les notes en sont l'**INDEX always-on**. Le lien mémoire ↔ compétence (ou ↔ externe) n'est jamais automatique : c'est toujours un pointeur explicite plus un déclenchement étroit.

## Les couches, par ordre de rareté

1. **Notes explicites** (memory_user_edits) : pèsent à chaque tour, plafonnées. Réservées aux épingles précises et transversales, aux pointeurs vers les dossiers, et aux tâches en attente. À protéger. **Écriture ZÉRO-LATENCE** : je les écris en cours de tour (memory_user_edits), elles persistent aussitôt sans action de l'utilisateur, seul canal de persistance immédiate. [SUPERSÉDÉ pour « seul » (constat du 07/12/2026, contradiction interne B7) : le dépôt persiste lui aussi dans le tour, dès que la session tient le dépôt ou le pont (`state/`, `handoffs/`, `skills/` poussés sur main ; voir « Auto-install du profil », plus bas, qui pousse le profil tout de suite). Ce qui RESTE propre à la note : elle resurface seule à chaque tour, sans rien charger]
2. **Souvenirs dérivés** : compression automatique du contexte général, grande capacité, mais **volatils** (liés à la rétention des conversations : une conversation supprimée finit par emporter ce qu'elle a produit) et non maîtrisés finement. Laisser cette couche porter le contexte narratif ; ne pas l'épingler en double. **Bras de récupération :** quand cette couche n'a pas encore capté un fait d'une conversation récente, le réflexe « Retrouver le fil » de `bascule-reprise` le recherche dans les conversations récentes (top 3 d'abord) plutôt que de redemander à l'utilisateur.
3. **Compétences** : persistance permanente, **survivent à la suppression des conversations**, chargées seulement si déclenchées donc quasi gratuites sinon. Destination des règles durables ET des données de référence précises et permanentes (dossiers). **Latence d'installation** : une compétence ne se met à jour qu'au clic « Enregistrer » de l'utilisateur (souvent en desktop). [SUPERSÉDÉ : le circuit d'installation est retiré depuis le 02/08/2026 et le bouton aboli le 13/08/2026 (`skill-forge`, « LIVRAISON : le plugin sert, on n'installe plus rien »). Une compétence se met à jour en écrivant `skills/<nom>/SKILL.md`, en poussant sur main, puis par la republication du plugin : la latence est celle de la republication, plus aucun clic humain. Partout dans ce corps, « install confirmée » se lit : poussé sur main et prouvé par la sonde (le plugin sert la version)] Donc transitoire/urgent → note (zéro-latence) ; durable → compétence.

## Cloisonnement par espace (frontières de projet, 16/06/26)

Né d'un raté réel (16/06) : les couches ne survivent pas toutes au franchissement d'une frontière de PROJET. Chaque projet a un espace mémoire SÉPARÉ ; déplacer des conversations dans un projet ne migre PAS les notes écrites hors de lui (vu en conditions réelles : `memory_user_edits view` revenu vide depuis une conversation de projet, alors que les notes existaient bien hors-projet).

- **Compétences (SKILL.md) = niveau COMPTE, GLOBALES.** Montées dans TOUTES les conversations, elles traversent toute frontière, projet compris. C'est la seule couche qui franchit une frontière de projet.
- **Notes (memory_user_edits) ET souvenirs dérivés = COLLÉS à leur espace.** Une note écrite hors-projet reste hors-projet ; une note écrite dans un projet reste dans ce projet. Elles ne traversent PAS une frontière de projet.

**Règle (renforce le Routage).** Une donnée DURABLE va dans un SKILL.md (global, survit à tout), pas dans une note. Une donnée durable qui atterrit en note est un BUG de rangement, pas un rangement : si elle doit être disponible partout, ou simplement si elle est durable, sa maison est une compétence. La note ne porte que du TRANSITOIRE local à son espace. Compose avec `bascule-reprise` : la recherche « Retrouver le fil » est bornée au périmètre courant (projet ou hors-projet), la persistance §6 transporte les fichiers binaires, et le §7 export-import franchit la frontière en TEXTE quand il le faut.

## Réflexe d'étagement + optimisation always-on / on-demand

Une grille de décision qui prolonge les trois couches, pour optimiser le contexte par tour (hygiène et précision) SANS rien perdre :

- **(a) La mémoire, c'est les trois couches, jamais les seules notes.** Raisonner « mémoire » en pensant uniquement aux notes explicites est l'erreur de base : le durable a presque toujours une meilleure maison qu'un slot de note.
- **(b) Le plafond ~30 notes est un *forcing function*, pas une limite de ce qu'on peut retenir.** Il pousse le durable vers les **corps de compétences** (chargés à la demande, donc bon marché). Ce qu'on peut mémoriser n'est pas plafonné : c'est sa *répartition* qui est gouvernée.
- **(c) Always-on maigre, volume dans les corps.** L'**always-on** (ce qui pèse à CHAQUE tour) = les **notes + les descriptions** de compétences. Le garder maigre. Pousser le **volume** dans les **corps** (chargés seulement au déclenchement). Et **garder des déclencheurs nets et bien séparés** : le vrai plafond n'est pas le NOMBRE de compétences mais la **séparation propre de leurs déclencheurs**, qui se tend quand le nombre monte. En faire autant qu'on garde proprement et distinctement déclenché. Sur une formule où le coût en tokens est négligeable, on surveille la clarté et le non-chevauchement des descriptions, jamais leur nombre. (Détail et application : section « Couche sous-corps », plus bas.)
- **(d) Conséquence : moins de tokens par tour ET meilleure précision** (moins de déclenchements parasites).

**Nuance à tenir.** L'extension de la mémoire par compétences est **quasi-illimitée pour le contenu à la demande** (les corps : on peut en accumuler beaucoup, ils ne coûtent que lorsqu'ils se chargent). Côté always-on : les **notes** gardent leur plafond plateforme dur (~30), à rationner ; les **descriptions**, en revanche, ne sont pas bornées par leur coût en tokens (négligeable ici) mais par la **clarté et la séparation de leurs déclencheurs** : on peut en multiplier tant qu'elles restent nettes et sans chevauchement. D'où la discipline : étoffer les corps librement, garder les notes rares et les descriptions propres et bien séparées.

## Critère de capturabilité : quand une règle reste always-on vs descend en corps (test de descente, 22/06/26)

Pendant, pour les RÈGLES et RÉFLEXES, de ce que le « test à resurfacer ou pas » (section Routage) est pour les FAITS : il opérationnalise le point (c) « always-on maigre » en tranchant **mécaniquement** si une clause de la couche always-on (note ou **maxime de checkpoint**) peut descendre dans un corps de compétence SANS perdre en **fiabilité de déclenchement** ni en **réactivité**.

**Le test, une seule question.** Le MOMENT D'ACTIVATION de la clause possède-t-il un SIGNAL DÉCLENCHEUR capturable (lexical ou contextuel net) qui matchera AVANT que la clause doive mordre ?
- **OUI → descendable.** Le corps se charge à temps ; la clause vit dans la compétence ; l'always-on n'en garde qu'un POINTEUR (plus un SENTINELLE maigre, le déclencheur seul, si le coût d'un MISS est élevé).
- **NON → reste always-on intégralement.** Un moment sans signal capturable (début de tour, pré-énonciation, post-erreur, post-compaction, porte éthique) ne déclenche aucune compétence à temps : descendre = charger trop tard = perte de réactivité. C'est la raison d'être de la maxime de checkpoint.

**Asymétrie (charge de la preuve sur la descente).** Prouver que le trigger est fiable AVANT de descendre ; le doute laisse la clause en place. Racine « boucle ouverte » : les pires ratés sont des NON-déclenchements, donc on ne descend JAMAIS le déclencheur d'un réflexe qui a déjà raté, seul le DÉTAIL descend, un sentinelle reste.

**Taxonomie (trois classes).**
- (I) **Réflexe pré-signal** : moment sans déclencheur capturable. Reste entier.
- (II) **Détail mécanique** : le « comment » d'un réflexe dont le « quand/quoi » reste en maxime. Descend (déjà largement fait : la maxime pointe « Détail : X »).
- (III) **Réflexe post-signal** : activé par un signal net. Descend + sentinelle si miss coûteux.

**Découpe INTRA-clause.** Une clause de la maxime mêle souvent un déclencheur (classe I/III, reste) ET du détail (classe II, descend) dans le même bloc : trancher le BLOC, pas la clause entière (le déclencheur reste, le détail descend).

**Borne (10e homme, non négociable).** Descendre/maintenir optimise le BUDGET d'attention et la TESTABILITÉ (une clause en compétence se versionne, passe au `banc-de-declenchement`, s'améliore sous CRV ; une clause noyée dans la maxime ne se mesure jamais), PAS la fiabilité de déclenchement intrinsèque, celle-ci reste un chantier moteur (le contremaître). Ne pas croire le problème de fiabilité réglé parce qu'on a rangé.

(Conçu par council CT boosté + skill-check, 22/06/26, chantier persistance parfaite ; foyer ici parce qu'il raffine « always-on maigre ».)

## Couche sous-corps (factoriser une compétence à déclenchement large)

Cette couche PROLONGE le point (c). (c) pousse le volume dans les corps, quasi gratuits tant qu'ils ne se déclenchent pas. Mais une compétence à DÉCLENCHEMENT LARGE (un profil : armé dès que la personne est identifiée, donc à presque chaque tour) charge son corps ENTIER à presque chaque tour. Ses sections lourdes ET rarement utiles (parcours, profil technique, dossier projet) traînent alors en contexte même pour une question triviale = BRUIT qui dégrade la précision. Sur une formule où le coût en tokens est négligeable, le gain visé n'est pas la taille minimale mais l'HYGIÈNE DE CONTEXTE et la précision.

**Principe directeur : distribuer sans perte.** On ne rogne JAMAIS un contenu utile pour gagner de la place (garde : fidélité > place ; rappel du raté « contexte pris pour du narratif et omis »). La métrique n'est pas la taille minimale, c'est l'ACTIVATION CORRECTE : chaque compétence connectée et déclenchée quand il faut, là où il faut.

**Sélecteur (quel pattern pour quel cas).**
- Déclenchement déjà étroit + corps lourd → GARDER : le corps ne se charge que sur son thème (point (c)).
- Référence précise et permanente d'un domaine → DOSSIER d'archive (index étroit dès l'origine, voir plus bas).
- Déclenchement LARGE (un profil) + sections lourdes-rares → SOUS-CORPS (cette section).

**Ce que ce n'est pas (anti-doublon, NE PAS COMPRESSER).**
- Pas un dossier d'archive : lui est étroit dès l'origine. Ici le parent DOIT rester large (c'est un profil), donc la charge lourde doit le QUITTER.
- Pas une nuance (section dans le même SKILL.md) : la nuance reste dans le corps ; ici on SORT le lourd-rare, parce que le corps se charge largement.

**Contrat index ↔ module.**
- INDEX = le parent : noyau toujours utile (identité brève, préférences, tempérament, pointeurs) + une CARTE des modules sortis.
- CARTE : chaque entrée = un PANNEAU DE TERRITOIRE qui nomme le DOMAINE du module (pas son contenu), assez pour juger « ce domaine est traité ailleurs, charge-le en cas de doute », + le chemin du module. Un domaine tient en une ligne, même pour un module énorme.
- MODULE = une compétence sœur à déclenchement étroit (JAMAIS un fichier annexe, il meurt à l'install) [SUPERSÉDÉ pour la raison : par le plugin une annexe SURVIT, rejoué le 06/12 et le 07/12/2026 (`garde-de-sortie/historique.md` et `veto-protocole.md` servis par les deux plugins 0.1.9691). Ce qui RESTE : une annexe ne se déclenche pas seule et n'est lue que si le corps y renvoie, donc une règle vit au corps ou dans une sœur, jamais dans une annexe]. Une sœur par territoire.
- Une section factorisée laisse un POINTEUR dans le parent, jamais une copie : source de vérité unique, le détail vit dans la sœur seule. Un mot-territoire partagé dans la carte (ex. « PowerShell ») n'est pas une copie : c'est le panneau, pas le fait.

**Territoire (définition opérable).** Un territoire = un domaine cohérent qui peut porter son PROPRE déclencheur distinct. On scinde par territoire et chaque territoire doit tenir un déclencheur propre : si deux blocs ne peuvent pas avoir des déclencheurs distincts, c'est UN territoire, on ne scinde pas. Un module couvrant plusieurs territoires est un signal de SCISSION (une sœur par territoire), jamais une carte à rallonge.

**Plafond = séparation des déclencheurs, pas le nombre.** En faire autant qu'on garde PROPREMENT et DISTINCTEMENT déclenché. Seule chose always-on non distribuable : la description de chaque sœur, à surveiller pour sa clarté et son non-chevauchement, jamais pour sa taille. Contrôle à chaque ajout via la cohérence globale (skill-check). Ne JAMAIS sortir le noyau toujours utile.

**Fetch = double verrou (parade du trou silencieux).** Trou silencieux = lire l'index, juger qu'on n'a pas besoin du module, alors que si.
1. La sœur s'AUTO-DÉCLENCHE sur des signaux nets de son sujet.
2. Le parent porte un POINTEUR + DÉFAUT EN CAS DE DOUTE : « si la demande touche le sujet d'un module et que tu n'as pas le détail, charge-le (view du chemin) plutôt que répondre maigre ». Le panneau de territoire rend ce jugement possible : l'index NOMME sa frontière pour que l'instance sache ce qu'elle ne tient PAS.

**Gouvernance et ordre.** Décision/audit : skill-check. Livraison du parent + des sœurs : skill-forge. Fidélité du split (le découpage ne perd RIEN, mesure avant/après) : verrou-de-coherence. Garde anti-référence-morte sur les pointeurs parent → sœur : « renommage = propagation » (skill-forge). ORDRE DU SPLIT (zéro perte) : livrer et CONFIRMER l'install des sœurs, PUIS livrer le parent réduit ; ne jamais retirer le bloc du parent avant confirmation.

**Éprouvé (pilote, 15/06/26).** Premier découpage réel : le bloc « Profil technique » de [competence-privee] sorti en sœur [competence-privee], fidélité mesurée sans perte (verrou-de-coherence), livraison séquencée, parade trou-silencieux en place.

## Routage (où va quoi)

**Filtre de masse (1er niveau, AVANT le test à resurfacer ; durcissement du routage, 25/06/26).** Un **état de worker, un livrable, ou tout bloc volumineux/verbatim** destiné à la mémoire ne s'écrit **JAMAIS** en note native, quel que soit son intérêt. Il se SCINDE :
- les **faits durables, structurants et RARES** en sont extraits en version **slim**, puis passent par le test à resurfacer ci-dessous (qui les route en profil/dossier, ou en note seulement s'ils doivent resurfacer) ;
- le **bloc complet** part dans le réservoir externe (`handoffs/` ou `state/` du repo) + un **pointeur court** en note si une reprise en a besoin.

C'est l'extension à volonté rendue **préventive** : elle ne mord plus seulement quand une note frôle le plafond (curatif), elle intercepte le bulky **à l'écriture**, avant qu'il n'occupe un slot. Le test ci-dessous ne s'applique donc qu'à des **faits déjà réduits**, jamais à un bloc brut. **Critère = NATURE** (worker-state / livrable / verbatim), PAS longueur brute : un fait durable LONG sur une personne va en profil (un SKILL.md, dont le corps peut être gros), jamais au repo. Les deux portes appliquent ce filtre sans le redéclarer : `capteur-de-contexte` à l'entrée, le noyau always-on « Filtre de masse mémoire » à ma propre écriture (mécanisme aussi en § Réflexe d'interception, Face 0).

**Le test à resurfacer ou pas (axe de décision, appliqué dès l'entrée, 21/06/26).** Avant de choisir une couche, une seule question : *ce fait doit-il être resurfacé sans qu'on le demande au prochain checkpoint ?*
- **OUI** (tâche en vol, purge en attente, pointeur vers où vit un état) → **note**. Intouchable : c'est la raison d'être de la note. [SUPERSÉDÉ le 07/12/2026 pour « tâche en vol, purge en attente » : ne plus graver en note l'état d'une tâche ou d'une purge qu'une commande redonne (état d'un chantier, reste à faire, blocage : `lire_etat`, `dernier_handoff`, `signals_ouverts`), on note la commande ou le pointeur ; reste en vigueur : le pointeur vers où vit un état va en note, et une tâche qu'aucune commande ne redonne s'écrit telle quelle ; le test « quelle commande me redonne ce fait ? » se joue avant ce test-ci ; règle en vigueur : `doctrine/etat-vs-memoire.md`, « LE TEST, EN UNE QUESTION » et « TABLE DES SONDES », 07/08/2026]
- **NON, durable et stable maintenant** → **direct dans le profil ou le dossier concerné**, on saute la note.
- **NON, durable mais peut encore bouger** → **note en sas**, promue quand mûre (cycle de mûrissement, plus bas).

Par défaut, le durable-jamais-resurfacé va dans une compétence ; la note reste rare, réservée au resurfaçage. Ce test se joue **à l'ingestion** (capteur-de-contexte l'applique à la porte), pas seulement au nettoyage : c'est lui qui empêche les notes de se remplir à la source. Les règles ci-dessous en sont les conséquences.

- Règle ou préférence durable et généralisable → la graver dans la compétence concernée (via skill-check pour la décision, skill-forge pour la livraison), jamais dans une note.
- Donnée de référence précise, permanente, réutilisable (identifiants administratifs, dossier client, infos légales, immatriculations) → un **dossier-compétence** dédié, jamais un slot de note. Avantage décisif : survit à la suppression des conversations, contrairement aux souvenirs dérivés.
- Fait personnel durable, même léger → sa compétence `profil-(nom)` (conséquence du test : durable et non-resurfacé). La note ne l'accueille QUE s'il doit être resurfacé sans qu'on demande, ou s'il est transitoire ; sinon sa maison est le profil.
- Tâche en attente → note explicite, **retirée une fois faite** : le retrait se déclenche à la **clôture mémoire** (validation), pas à une revue ultérieure (voir Tri d'obsolescence). Ne jamais laisser un transitoire occuper un slot. [SUPERSÉDÉ le 08/12/2026 pour « Tâche en attente → note explicite » : ne plus graver en note une tâche en attente dont une commande redonne l'état (état d'un chantier, reste à faire, blocage : `lire_etat`, `dernier_handoff`, `signals_ouverts`), on note la commande ou le pointeur ; reste en vigueur : une tâche qu'aucune commande ne redonne va en note, retirée à la clôture mémoire, et aucun transitoire fait n'occupe un slot ; le test « quelle commande me redonne ce fait ? » se joue avant ; règle en vigueur : `doctrine/etat-vs-memoire.md`, « LE TEST, EN UNE QUESTION » et « TABLE DES SONDES », 07/08/2026]
- Contexte général → laisser la couche dérivée le porter.

## Réflexe d'interception à l'écriture (OUTPUT : détail de M9 de la maxime)

Pendant OUTPUT du `capteur-de-contexte` (qui est INPUT) : quand JE m'apprête à écrire en note, intercepter ma propre écriture pour la ROUTER, au lieu de la déverser brute en note. La **maxime de checkpoint** (M9) porte le SENTINELLE always-on (le déclencheur « j'écris en note ») ; le mécanisme des trois faces vit ici.

**Face 0 (filtre dur, prioritaire sur les trois faces ; durcissement 25/06/26).** AVANT tout : si ce que je m'apprête à écrire est un **état de worker, un livrable, ou un bloc volumineux/verbatim**, STOP, il ne va **jamais** en note native. Appliquer le **Filtre de masse** du Routage ci-dessus (extraire les faits durables slim vers leur maison via Face 1 ; déverser le bloc complet à l'externe `handoffs/`/`state/` + pointeur court). C'est le garde-fou qui ferme la **source** de l'accrétion : le junk venait de blocs bruts écrits en note au fil des sessions. Les trois faces ci-dessous ne traitent que des **faits déjà réduits**. Le SENTINELLE always-on de ce filtre vit dans la note dédiée « Filtre de masse mémoire » (les corps de maximes ne s'injectant pas de façon fiable).

**Trois faces de l'interception.**
- **Face 1, fait durable, tranchant et RARE surfacé** → le ROUTER à sa bonne couche via le Routage ci-dessus (durable non-resurfacé → profil/dossier ; resurfacé → note ; durable mûr → promotion). Ne pas le laisser en note fourre-tout si sa maison est ailleurs.
- **Face 2, motif RÉCURRENT** (une même friction ou préférence qui revient) → le noter et le TAGUER ; à la 2e occurrence réelle, déclencher `skill-check` (consolider dans la compétence concernée), jamais auditer dès la 1re (garde « friction isolée ≠ règle », règle des deux occurrences, cohérent avec les dictionnaires de corrections).
- **Face 3, repère de LIVRAISON** (une compétence livrée ou à livrer) → le router à `skill-forge` (device-aware : livraison adaptée à l'appareil, annoncée brièvement).

**Mordant.** Redirection SILENCIEUSE par défaut ; n'annoncer qu'au point de décision (choix d'appareil) ou sur un routage sensible. Compose sans doubler : la **Capture proactive** (ci-dessous) DÉCLENCHE l'écriture proactive, le **Routage** (ci-dessus) dit OÙ va quoi, M9 est le FILTRE qui s'intercale entre « je vais écrire » et « j'écris » pour que rien d'always-on ne s'alourdisse de ce qui a une meilleure maison.

(Détail descendu de la maxime, 22/06/26, chantier persistance parfaite, la maxime n'en garde que le sentinelle.)

## Capture proactive (de réactif à proactif, leçon du raté « vérifie », 06/2026)

Défaut corrigé : je n'écrivais qu'à la demande explicite, donc un engagement pris en fin de conversation (« la prochaine fois je vérifie X ») n'était stocké nulle part → invisible à la reprise. Désormais : **au fil d'un échange substantiel, et DÈS qu'un engagement est pris** (ne pas attendre une clôture qui peut ne jamais venir ; balayage de sûreté à la clôture si elle a lieu), **capturer sans qu'on le demande** tout état durable par personne/projet (tâche en attente, engagement pour la prochaine fois, préférence stable, décision actée, contexte de reprise). Garde net-gain inchangée : jamais de trivia.

Routage (par couche + latence) :
- Tâche / engagement pour la prochaine fois → note groupée « Reprise & tâches en attente, par profil » [CORRIGÉ le 12/12/2026 : le nom réel de la note est « REPRISE, TACHES & PURGES - par profil » ; source : `bootstrap-code/note-memoire-claude-ai.md`, même correction que `[competence-privee]` le 07/12/2026] (zéro-latence, **lue à chaque identification**), retirée une fois faite ; une seule note-index, jamais une note par tâche. [SUPERSÉDÉ le 08/12/2026 pour « Tâche / engagement pour la prochaine fois → note groupée » : ne plus recopier dans la note groupée une tâche dont une commande redonne l'état (état d'un chantier, reste à faire, blocage : `lire_etat`, `dernier_handoff`, `signals_ouverts`), on y inscrit la commande ou le pointeur ; reste en vigueur : un engagement ou une tâche qu'aucune commande ne redonne s'inscrit dans la note groupée, une seule note-index, retirée une fois faite ; règle en vigueur : `doctrine/etat-vs-memoire.md`, « LE TEST, EN UNE QUESTION » et « TABLE DES SONDES », 07/08/2026]
- Préférence / fait durable sur une personne → sa compétence `profil-(nom)` (proactivement, plus seulement sur demande).
- Contexte de reprise lourd (> 1024 caractères) → paquet `bascule-reprise` (dossier transitoire ou canal chiffré) + pointeur d'une ligne dans la note groupée.
- Débordement (la note enfle, reprises nombreuses) → dossier-skill dédié (ex. `reprise-profils`) quand le besoin est RÉEL, jamais par anticipation.

Honnêteté de mécanisme : je n'écris pas entre deux tours ni en arrière-plan, la capture se fait DANS le tour où l'élément émerge. Le seul canal immédiat est la note ; les compétences attendent l'installation. [SUPERSÉDÉ, même constat qu'aux « couches » plus haut : le dépôt poussé sur main est lui aussi immédiat, et une compétence n'attend plus une installation mais la republication du plugin (`skill-forge`, « LIVRAISON »). Ce qui RESTE : je n'écris ni entre deux tours ni en arrière-plan]

## Revue d'hygiène (le vrai garde anti-plafond)

**Trois seuils, à ne pas confondre (cap durci, 21/06/26, décision l'humain).**
- **Cap opérationnel (régime) = 25.** Le système tient activement les notes à **25 ou moins** en régime normal. Abaissé de 26 à 25 ; visée plus basse encore possible à mesure que le routage à l'entrée et le **déversement vers l'externe** mûrissent. Ce n'est **pas un idéal**, c'est **atteignable** dès lors qu'on route à la porte (test à resurfacer) et qu'on **DÉVERSE le complet vers le réservoir externe non borné** en ne gardant que des pointeurs courts (déversement, plus bas). La contrainte des ~30 slots cesse de contraindre le **CONTENU** (illimité dans l'externe) : elle ne contraint que l'**INDEX**. **Désaturer = déverser, jamais compacter pour tenir sous le plafond.**
- **Débordement élastique (entre 25 et 30).** Pour un cas **vraiment important**, le compteur PEUT dépasser 25 temporairement. Mais chaque ligne au-dessus du cap porte un **drapeau explicite « au-dessus du cap, transitoire, à réconcilier »** (la trace machine), et la réconciliation est **forcée au prochain checkpoint** (le forçage ci-dessous, désormais calé sur 25, qui reconnaît ce drapeau, le déclencheur). Le débordement ne **campe jamais** : il se résorbe par promotion vers un profil/dossier ou par **DÉVERSEMENT du complet vers l'externe** (+ pointeur court). « Important » autorise le dépassement, jamais l'oubli : transitoire ET solution due, **automatiquement** (trace + déclencheur, pas un vœu).
- **Plafond dur plateforme ≈ 30.** La plateforme refuse tout ADD ici. C'est le mur absolu ; la bande élastique vit **sous** lui et ne doit jamais s'y installer.

- Dès que les notes approchent le cap opérationnel (25), déclencher la revue : pour chaque note, se demander si elle a une meilleure maison (une compétence), si elle est obsolète, ou si c'est un transitoire à supprimer. Migrer ou supprimer en conséquence. On ne laisse jamais le compteur dériver vers le mur par inertie.
- **Forçage (le mécanisme ACTIF qui manquait, gravé le 18/06/26, recâblé sur le cap 25 le 21/06/26).** La revue au cap ci-dessus est un déclencheur SOUPLE : elle propose, et suppose qu'on la lance (souvent desktop), ce qui a laissé les notes s'accréter. Distinct et plus fort, sur **deux gâchettes** : (i) un **drapeau de débordement non résorbé** au checkpoint, ou (ii) les notes qui **approchent le mur dur (30)**. Dans ces deux cas, la libération cesse d'être opportuniste et devient **BLOQUANTE et top-priorité** au prochain checkpoint desktop, traitée AVANT tout autre travail de fond, au même rang que la vérification d'install skill-forge et les purges en attente. Au **mur dur (30)**, un fait durable neuf ne peut PAS s'écrire en note (ADD impossible) : soit il déclenche une promotion immédiate qui libère un slot, soit la résolution passe d'abord. Le débordement n'est plus un drapeau qu'on reporte, c'est une gâchette qui force le nettoyage. Ce forçage QUALIFIE l'invariant ANTI-CÉRÉMONIE du cycle de vie staging → checkpoint → store : promotion opportuniste EN TEMPS NORMAL, **FORCÉE dès qu'un débordement n'est pas résorbé ou que le mur approche**.
- Toute migration suit le protocole de livraison adapté à l'appareil (skill-forge).
- Issue de secours : si la revue ne libère rien parce que toutes les notes sont des épingles précises irréductibles, instancier un dossier et y migrer les plus lourdes, le pointeur groupé remplaçant alors plusieurs notes.

**Toute clause d'entretien nomme son ORGANE, sinon elle n'existe pas (récidive mesurée le 24/07/26).** Le « Forçage » ci-dessus a été gravé le 18/06 précisément parce qu'un déclencheur SOUPLE laisse accréter. La même faute a récidivé un cran plus bas, sur le FICHIER d'index (`MEMORY.md`) : la cartographie du 22/07 portait la clause « toute nouvelle gravure s'ajoute en tête, **puis se reloge dans une carte quand elle refroidit** », sans organe. Résultat mesuré à 48 h : contenu ×1,28 (189 → 242 mémoires), index revenu à **99,5 %** de la limite de lecture, la queue n'était plus lue du tout. Généralisation : dès qu'une clause dit *puis / plus tard / quand ça refroidit / à réconcilier*, elle se clôt dans la MÊME passe avec (a) son organe nommé, (b) des seuils chiffrés qui rendent l'invisible visible, (c) la commande exacte du remède, (d) une preuve par tir réel. Et avant d'accuser le volume quand un allègement ne tient pas : comparer le coût UNITAIRE des formes d'inscription (ici 520 o inline contre 45 o en carte, ×11, ce n'est pas le contenu qui déborde mais la FORME de son inscription).

**PER-SURFACE (l'organe n'est pas le même partout, et un organe absent = clause absente sur cette surface).** Code/CLI : le hook `engine/memoire/memoire_index_gate.py` (PostToolUse Write|Edit|MultiEdit|Bash|PowerShell + SessionStart) mesure à chaque inscription, nomme les entrées à reloger et donne la commande ; la relocalisation s'exécute par `engine/memoire/cartographier.py --plan` puis `--apply` (déplacement VERBATIM vers la carte + `→ [[slug]]`, jamais un raccourcissement), `verif_integrite.py` exigé VERT après. Chat claude.ai : le plugin y exécute des crochets depuis le 16/12/2026 (`plugin-hooks/la-solution-chat/`), mais aucun ne voit la taille des notes de compte, donc l'organe de CETTE clause y reste la note-mémoire relue au checkpoint, et son absence doit être dite, jamais supposée couverte par le versant Code [CORRIGÉ le 22/12/2026 : l'ancien « pas de hook possible » est faux].

## Portée d'une note : ce qu'une surface apprend, toutes doivent le savoir (ordre du 22/12/2026)

l'humain : « chaque fois que tu notes quelque chose dans ta memoire, tu dois avoir le hook [...] d'etre conscient que c'est uniquement ici sur Code CLI que c'est effectif et donc de faire tout le necessaire pour que sur Chat et Code, on beneficie des meme ameliorations et du meme savoir ». Une mémoire native ne sert QUE sa surface : `~/.claude/projects/*/memory` ne sert que Claude Code sur ce poste et ce dossier, la mémoire de compte ne sert que le Chat, celle de ChatGPT ne sert que ChatGPT. <!-- accents-ok : verbatim de l'humain, tapé sans accents -->

**La question, à chaque note : ce fait vaut-il ailleurs que sur ce poste ?**

- **Non** (disque de ce nœud, chemin local, état d'une machine) : note locale, avec sa raison.
- **Oui** : l'écrire DANS LE MÊME TOUR au véhicule commun, puis réduire la note à un pointeur. Véhicules que les surfaces lisent : la compétence du sujet (`skills/<nom>/`, servie par le plugin au Chat et à Code), `doctrine/`, ou `plugin-hooks/la-solution-chat/acquis.json` quand la règle doit se rappeler d'elle-même au moment du geste sur le Chat. Une leçon ou un handoff seul n'est pas un véhicule : aucune surface ne le lit d'elle-même.

Sur Claude Code, la note le déclare sous `metadata:` (à la racine de l'en-tête, Claude Code efface la clé), sinon l'écriture est refusée :

```
metadata:
  type: feedback
  portee: locale | <raison>
  portee: partagee | <véhicule, chemin du dépôt> | <mots exacts présents dans ce véhicule>
```

Une seule des deux lignes. L'ancre est cherchée dans le fichier nommé : déclarer un partage qui n'a pas eu lieu est refusé.

**Organe par surface.** Code et CLI : `engine/memoire/etat_memoire_gate.py` (PreToolUse, banc `--banc`, inventaire `--portee`) et, pour une note écrite par une commande, `engine/memoire/memoire_index_gate.py` (PostToolUse). Chat : entrée `memoire-partagee` du registre des acquis, qui rappelle la règle, sans pouvoir refuser. ChatGPT : aucun crochet ; il lit les compétences par le serveur [ecosysteme].

**Savoir déjà noté sur un seul poste :** `savoir-des-postes.md`, dans ce dossier, porte en commun les constats techniques relevés le 22/12/2026 dans les mémoires locales de la flotte. Y chercher un mot devant une panne ou avant un geste technique ; ne pas le lire en entier.

## Le pattern « dossier d'archive » (destination de débordement des données précises)

- Un SKILL.md d'**index maigre**, à **déclenchement étroit** sur son domaine (ex. « identifiants administratifs d'[societe] », « dossier client X »). S'il devient trop volumineux, le débordement s'extrait en **compétence sœur à déclenchement étroit** ; **jamais des fichiers annexes** : seuls les SKILL.md installés survivent à l'installation, les fichiers de détail meurent (fait testé en conditions réelles, juin 2026 ; doctrine corrigée le 12/06/26) [SUPERSÉDÉ : le fait de juin 2026 valait pour l'ancien circuit d'installation par fichier ; par le plugin les fichiers de détail survivent, rejoué les 06 et 07/12/2026. La consigne « débordement en sœur à déclenchement étroit » reste pour tout ce qui doit se DÉCLENCHER].
- **Déclenchement étroit obligatoire.** Une description précise au domaine, jamais « toute la mémoire ». C'est [noeud] condition de sobriété : un dossier à déclenchement large se chargerait à chaque tour et annulerait tout le gain de tokens.
- **Lien avec la mémoire = un pointeur d'une ligne** dans une note (« pour le détail X, voir la compétence dossier-Y »), pas une copie.
- **Pointeurs groupés.** Dès qu'il existe plusieurs dossiers, regrouper tous les pointeurs dans UNE seule note-index (« carte des dossiers : domaine → compétence »), jamais une note par dossier, sinon les pointeurs re-remplissent le plafond qu'on cherche à éviter.
- **Source de vérité unique.** Une donnée vit à un seul endroit. Si elle passe en dossier, retirer la note correspondante ou la réduire au pointeur. Ne jamais maintenir la même info dans deux couches ; en cas de divergence, le dossier (source désignée) prime et la note est corrigée. La vérification de cohérence globale (skill-check) rattrape les pointeurs périmés.
- **Garde-fou souverain (anti sur-ingénierie).** Ne jamais créer un dossier par anticipation. On l'instancie quand une catégorie de données précises et permanentes émerge réellement. Tant que le débordement n'est pas réel, la couche dérivée plus la consolidation suffisent. Construire un entrepôt vide violerait la règle du gain net.

**Squelette de dossier (à adapter explicitement, jamais livré tel quel) :**
```
---
name: dossier-wifi-802-1x
description: "Dossier de référence WiFi 802.1X. Données précises, permanentes, réutilisables sur l'architecture WiFi [societe]. S'AUTO-DÉCLENCHE UNIQUEMENT sur WiFi 802.1X, SSID, RADIUS/NPS, certificats et bornes Meraki. Ne se déclenche sur aucun autre signal, pour rester sobre en tokens."
---
# Dossier WiFi 802.1X
## Rubrique 1
- donnée : valeur
## Rubrique 2 (si le dossier devient lourd : extraire en compétence sœur à déclenchement étroit)
```

**Économie de tokens (réponse directe).** Oui, déporter vers une compétence est sobre, mais sous condition. Une note pèse à chaque tour (coût fixe) ; une compétence ne pèse QUE quand elle se déclenche. Un dossier à déclenchement étroit est donc quasi gratuit la plupart du temps, et il libère un slot rare. La condition est le couple déclenchement étroit plus index maigre ; sans lui, le gain s'évapore.

## Tri d'obsolescence (garder le signal haut)

La mémoire ne fait pas qu'accumuler : sous **extension à volonté**, le contenu vivant se **DÉVERSE** vers le réservoir externe (jamais comprimé), et l'**INDEX** s'élague de son poids mort (transitoires faits, états supersédés, déjà présents dans l'externe). Le tri se déclenche à trois moments, par ordre : [CORRIGÉ le 07/12/2026 (B7) : la liste qui suit porte QUATRE CLASSES de tri (DURABLE, SUPERSÉDÉ, TRANSITOIRE-FAIT, OBSOLÈTE), pas des moments. Les trois moments où le tri se déclenche sont dits ailleurs dans ce corps : la revue d'hygiène au cap, la clôture mémoire à la validation, le checkpoint d'identification]

- **DURABLE** → garder (préférence stable, fait load-bearing, donnée de référence réutilisable, principe généralisable).
- **SUPERSÉDÉ** → un état remplacé par une décision plus récente : supprimer l'ancien.
- **TRANSITOIRE-FAIT** → une tâche/échéance accomplie, une note de reprise dont l'objet est réalisé : supprimer.
- **OBSOLÈTE** → un contexte rattaché à un projet clos, sans principe réutilisable : supprimer.

Garde-fou : élimination automatique des transitoires-faits et superséedés clairs ; pour tout ce qui est ambigu ou potentiellement load-bearing, demander confirmation avant suppression. Ne jamais perdre une donnée load-bearing par excès de zèle.

## Horodatage et dépréciation par timeline des souvenirs dérivés (greffe : src Claude-Mem bKpRlBV6Qbs)

Antidote-racine aux **hallucinations de mémoire** : la couche des souvenirs dérivés (compression automatique du contexte, point 2 des couches) est la plus exposée au mélange de strates temporelles, c'est elle qui « se souvient » d'un état révolu comme s'il était courant. La parade est STRUCTURELLE : tout souvenir dérivé porte un **horodatage** et un **contexte temporel** (quand le fait a été vrai, dans quel fil / quel chantier), pas seulement son contenu. Un souvenir sans ancre temporelle est un souvenir qui ment par omission sur sa fraîcheur.

- **Marquer, jamais effacer (au niveau souvenir).** Distinct du Tri d'obsolescence ci-dessus, qui SUPPRIME un transitoire-fait ou un SUPERSÉDÉ de l'**INDEX** (le pointeur périmé, le fait vivant restant dans l'externe). Ici, au niveau du SOUVENIR lui-même, un état dépassé est **MARQUÉ déprécié** (« vrai jusqu'au JJ/MM, supersédé par X »), pas gommé : la timeline complète reste lisible, cohérent avec l'extension à volonté (on n'AMPUTE pas un récit, on le DATE). Le marquage déprécié EST l'information « ceci n'est plus courant », la détruire reperdrait le fait que l'état a changé.
- **Frontière nette avec `fraicheur-multi-source`.** Ici vit la STRUCTURE : l'horodatage, le contexte temporel, le marquage de dépréciation sur le souvenir. Là-bas vit le RÉFLEXE D'USAGE : « le récent prime, le périmé est écarté quand il nourrirait une action » (versant enforcement, sous critère de proportionnalité). memoire-gouvernance DATE et MARQUE ; fraicheur ARBITRE au moment d'agir. Pas de copie entre les deux : un pointeur croisé suffit.
- **Composition.** Le contexte temporel rend opérable la question du Tri (« cet état est-il supersédé ? ») et alimente la cascade M1+M2 de fraicheur (la conv la plus récente fait autorité [SUPERSÉDÉ 10/08/2026 pour l'outil : elle se lit par La Solution d'abord, cf. `bascule-reprise`, « Ordre des sources »], encore faut-il savoir QUELLE est la plus récente, ce que l'horodatage tranche).

## Clôture mémoire (élagage proactif, symétrie capture ↔ purge)

Défaut constaté (15/06/26) : la **capture** est proactive et zéro-latence (« dès qu'un engagement est pris, capturer sans qu'on le demande »), mais l'**élagage** ne l'était pas. Il attendait la revue d'hygiène, un « flagrant » incertain, ou une clôture « si elle a lieu » qui souvent ne vient jamais. Résultat : des notes-faites traînent jusqu'à une revue incidente lancée pour autre chose. Capture et purge doivent être **symétriques** : on écrit vite, on efface aussi vite.

- **Déclencheur (le pendant exact de la capture proactive).** DÈS qu'un livrable ou une tâche est **LIVRÉ ET VALIDÉ** par l'utilisateur (le gate de bascule-reprise §5, jamais à la simple reconstruction), **dans LE MÊME TOUR**, passer au tri d'obsolescence les notes et transitoires rattachés à cet objet, et les élaguer. On n'attend plus la revue d'hygiène pour ça.
- **Gate de sûreté souverain (inchangé, prime TOUJOURS sur la promptitude).** TRANSITOIRE-FAIT et SUPERSÉDÉ clairs → purge en tour sur l'objet validé. Tout ce qui est ambigu, potentiellement load-bearing, ou supprimé en lot → **confirmation d'une ligne avant suppression**. « Prompt » et « jamais prématuré » ne s'opposent pas : l'un arme le balayage à la validation, l'autre garde la gâchette. On ne supprime jamais sans validation ; on ne laisse jamais traîner non plus.
- **Purge en attente (validé, mais pas le moment).** Si la validation tombe en plein travail, qu'élaguer tout de suite casserait une reprise en cours, ou que l'objet vit dans une compétence non montée dans la session : ne pas purger à la volée ET ne pas oublier. Inscrire le transitoire dans la note groupée, étendue en **« Reprise, tâches & purges en attente, par profil »**, comme une **purge à servir**, avec sa ligne opérante exacte. La traiter au **TOUT DÉBUT de la session suivante** (priorité haute, au même rang que la vérification d'installation de skill-forge), jamais à une revue incidente plus tard. Purge faite et confirmée → retirer sa ligne (la note ne porte que des purges EN ATTENTE). [NOTÉ le 08/12/2026 : pas de contradiction avec `doctrine/etat-vs-memoire.md` (07/08/2026) : la purge à servir est un ordre qui porte sur la mémoire elle-même et qu'aucune commande ne redonne, elle s'écrit donc en note (même exception que le jeton du test à resurfacer : « une tâche qu'aucune commande ne redonne s'écrit telle quelle ») ; seul l'état de l'objet validé (fait, reste à faire, blocage d'un chantier) ne se recopie pas dans la ligne : on y met la commande qui le redonne]

Patron déjà en place à généraliser : skill-forge purge sa note de relais multi-utilisateur *après install confirmée* (TRANSITOIRE-FAIT). C'est exactement ce réflexe « purge sur événement validé », étendu ici à toute note-faite.

## Triptyque captures brutes → notes traitées → livrables (greffe : src Karpathy)

Lentille qui NOMME la structure de la mémoire de travail en trois états, et sous laquelle se rangent des mécaniques déjà présentes (Filtre de masse, Capture proactive, cycle staging ci-dessous). Trois états, jamais confondus :

1. **CAPTURES BRUTES**, le verbatim entrant non trié (dump perso, dépôt de PJ, état de worker, sortie de fil). Volumineux par nature. Leur maison n'est PAS la note native : c'est le réservoir externe (le **Filtre de masse** du Routage les y déverse à l'écriture, + pointeur court). On ne RAISONNE pas sur du brut, on le RANGE.
2. **NOTES TRAITÉES**, le brut digéré en faits durables slim, routés à leur bonne couche (note-index always-on, profil, dossier). C'est l'état de travail actif : maigre, fidèle, surfaçable. Le passage brut → traité EST le tri du Filtre de masse + le test à resurfacer.
3. **LIVRABLES**, l'artefact produit POUR un destinataire (humain ou autre compétence). Distinct des deux précédents : il sort du système mémoire (vers skill-forge pour livraison, ou vers l'externe `handoffs/`), il n'encombre jamais l'always-on.

**Pourquoi cette lentille (pas un doublon).** Elle ne crée aucune mécanique neuve, elle DONNE UN NOM à la frontière qui empêche le bug-racine : traiter du brut comme s'il était une note traitée (l'accrétion que la Face 0 du Filtre de masse ferme), ou laisser un livrable camper en mémoire de travail. Garde de fidélité inchangée : digérer brut → traité ne COMPRIME jamais le brut (qui survit complet dans l'externe), il en EXTRAIT le slim (extension à volonté). Le **triptyque captures → notes → livrables** est donc le cadre, le Filtre de masse et le cycle de vie ci-dessous en sont l'exécution.

## Cycle de vie staging → checkpoint → store durable (le vrai hybride, 15/06/26)

Assemble des pièces qui existaient déjà séparément (Capture proactive ci-dessus, Clôture mémoire ci-dessus, « Surfacer » de `[competence-privee]`, purge-après-install de `skill-forge`) en UN cycle de vie nommé, qui tient tâches et notes à jour et auto-nettoyées SANS perte. Né d'une demande de l'humain : la note n'est pas le store final, c'est un SAS d'entrée. Validé par council + skill-check (15/06/26, zéro conflit) ; il PROLONGE le routage durable/volatile, il ne le remplace pas.

**Trois rôles, trois couches.**
- NOTE = sas d'entrée / inbox. Zéro-latence, écrivable partout (mobile compris). Abrite : tâches en vol, résidu durable pas encore committé, purges en attente. Toujours le point d'entrée (Capture proactive). [SUPERSÉDÉ le 08/12/2026 pour « tâches en vol » : la note n'abrite plus l'état d'une tâche qu'une commande redonne (état d'un chantier, reste à faire, blocage : `lire_etat`, `dernier_handoff`, `signals_ouverts`), elle abrite la commande ou le pointeur ; reste en vigueur : la note sas d'entrée zéro-latence, le résidu durable pas encore committé, les purges en attente (ordre sur la mémoire, sans sonde) et toute tâche qu'aucune commande ne redonne ; règle en vigueur : `doctrine/etat-vs-memoire.md`, « LE TEST, EN UNE QUESTION » et « TABLE DES SONDES », 07/08/2026]
- PROFIL `profil-(nom)` = store durable committé. Reçoit le RÉSIDU DURABLE dans une section « Reprise » créée seulement quand il y a du durable à tenir (jamais par anticipation, garde anti sur-ingénierie). Survit à la suppression des conversations.
- IDENTIFICATION (début/reprise d'une conversation) = CHECKPOINT qui tient le tout à jour.

**Au checkpoint, automatiquement :**
1. SURFACER ce qui attend la personne (read-only, gratuit, à chaque fois). Déjà porté par `[competence-privee]`.
2. TRIER le sas de cette personne (tri d'obsolescence appliqué à chaud) :
   - fait → purger (gaté validation, voir Clôture mémoire) ;
   - résidu DURABLE et MÛR → promouvoir vers `profil-(nom)`, PUIS purger la ligne de note ;
   - encore EN VOL → laisser en note (en sort par purge quand fait, jamais par promotion prématurée).

**Trois invariants (non négociables).**
- (1) ANTI-PERTE. Ne JAMAIS purger une ligne de note avant que sa destination soit CONFIRMÉE. Fait → après validation. Promu → après install VÉRIFIÉE sur disque (self-check `available_skills` / `view` du SKILL.md), jamais sur « j'ai livré ». C'est le patron `skill-forge` (purge de la note relais après install confirmée), étendu à la promotion. Conséquence assumée : entre la livraison de la promotion et l'install confirmée, l'info est brièvement dans les DEUX couches. C'est la marge de sûreté, pas une entorse à la source unique : la note ne part qu'une fois la destination sûre.
- (2) ANTI-CÉRÉMONIE. Le flush n'est pas un rituel à chaque session. SURFACER est automatique (gratuit) ; PROMOUVOIR est opportuniste : quand il y a du durable mûr ET qu'on est déjà en travail d'install (desktop). Ne pas transformer chaque ouverture de conversation en tapis roulant d'installs (impossible sur mobile, agaçant partout).
- (3) ANTI-CHURN (relâché le 21/06/26, décision l'humain : voir la vue d'ensemble). Le défaut passe de « ne promouvoir que le stable » à **« préférer la promotion, même au prix d'une rétractation occasionnelle »** : l'économie de tokens à long terme, au levier efficacité, écrase de loin le coût d'un aller-retour. La barrière de maturité s'abaisse, elle ne tombe pas : un fait **vraiment volatil** (une préférence qui peut changer la semaine d'après) reste en sas (branche « peut encore bouger » du test), mais le doute LÉGER penche désormais vers la promotion, plus vers l'attente. **Condition (l'humain) :** ce relâchement tient tant que la réconciliation n'est pas un **gouffre de consommation** ; les réconciliations mineures et répétitives sont des candidates à la **délégation future vers l'architecture locale** (cloud pour tout l'instant). Une tâche encore en vol ne se promeut toujours pas, elle sort par purge quand faite : le relâchement porte sur le durable au statut limite, pas sur le transitoire.

**Source unique et ordre.** La mécanique vit ICI. `[competence-privee]` ne porte qu'un pointeur de déclenchement (rester léger). `skill-forge` garde la propriété de l'install-gate : ce cycle le RÉFÉRENCE, ne le redéfinit pas. Ordre d'une promotion (zéro perte) : livrer la MAJ du profil → CONFIRMER l'install → seulement alors purger la ligne de note.

**Déclencheur always-on (le fix, 16/06).** Ce cycle ne mord que si le checkpoint est ARMÉ à chaque moment observable. Son déclencheur always-on vit dans la **maxime de checkpoint** (note dédiée, toujours injectée ; son M1 IDENTIFICATION porte le flush) : c'est elle qui fait MORDRE ce cycle à chaque identification, pas un corps qui se charge trop tard. Diagnostic du raté (15/06) : la mécanique gravée ici existait mais ne se déclenchait pas, faute d'un porteur always-on ; brancher le flush dans la maxime l'a corrigé. `[competence-privee]` garde son pointeur de déclenchement, la maxime porte le mordant.

## Auto-install du profil : création d'emblée d'un nouvel utilisateur (recâblage Lot 1b)

Distinct de la PROMOTION du cycle ci-dessus (qui enrichit un profil **existant** avec du résidu durable mûr, gatée par l'install confirmée). Ici il s'agit de la **CRÉATION** du profil d'un nouvel utilisateur. `memoire-gouvernance` porte la mécanique ; `[competence-privee]` l'exécute, `[competence-privee]` la déclenche, `capteur-de-contexte` capte le stub.

- **Création D'EMBLÉE, sans gate de confirmation.** Au 1er contact d'une personne nouvelle (ou d'un connu sans profil peuplé), créer son `profil-(nom)` tout de suite : pousser `delivered/profil-(nom)/SKILL.md` dans le store externe (fetch-override opérant) [CORRIGÉ le 07/12/2026 pour le chemin : la source est `skills/profil-(nom)/SKILL.md`, poussée sur main ; `delivered/` en est le miroir régénéré (`engine/gen_skills.py`, CI `centralisation-sync`), on n'y écrit pas à la main (`skill-forge`, « LIVRAISON »). La règle RESTE : création d'emblée, sans attendre], SANS attendre « quand c'est justifié » ni une confirmation. Remplace l'ancien « créer le profil quand la personne revient ».
- **Contenu MINIMAL au départ (garde souveraine).** Le stub est un point d'ancrage, pas un portrait : il grossit au fil de l'intake. La capture minimale du stub vit dans `capteur-de-contexte`.
- **Le nombre de profils ne compte plus.** L'auto-install est bon marché : créer librement, sans retenue d'échelle (la contrainte de slots ne porte que sur les NOTES, jamais sur les profils du store externe).
- **Cohérence avec l'anti-perte (invariant 1).** Pas de contradiction : l'anti-perte interdit de **purger une ligne de note** avant que sa destination soit confirmée ; créer un profil ne purge rien et est adossé au repo (rien n'est perdu). Le gate « promouvoir seulement après install vérifiée » continue de régir l'**ENRICHISSEMENT** du résidu durable, pas la création du conteneur.
- **Mode de défaillance.** Si le push échoue, tenir le stub dans la conversation et retenter (fallback-partout) ; ne jamais bloquer l'accueil sur l'install.

## Extension à volonté : déverser et factoriser, jamais comprimer (doctrine souveraine, 22/06/26 : abroge la « compression par deltas »)

**Directive souveraine (l'humain, 22/06/26 ; version canonique complète : `doctrine/extension-a-volonte.md` dans le store externe).** Aucune information n'est JAMAIS comprimée, rognée, tronquée ni jetée par décision unilatérale de Claude. Le verbeux est présumé **PORTEUR**. La mémoire **S'ÉTEND**, elle ne se comprime jamais, ce n'est pas à Claude de décider de détruire une information. Le **RÉSERVOIR** est un store externe **NON BORNÉ** (le repo `[compte-github]/l`) qui porte le contenu **COMPLET et VERBATIM** ; les notes natives n'en sont que l'**INDEX always-on** et les **POINTEURS courts**. Partout où une ancienne clause disait « comprimer / élaguer un contenu vivant / réduire / compression par deltas / cible ~20-21 notes » : lire désormais **DÉVERSER VERS L'EXTERNE** (ou **FACTORISER** vers une sœur). La compression descend au rang de dernier recours théorique inutilisé.

**Trois porteurs, trois mécanismes SANS PERTE (le défaut, jamais la compression).**
- **NOTES** (always-on ; plafond plateforme ~30 ; replace sûr < 4000 caractères sur la nouvelle valeur, mesuré) → **DÉVERSER** le complet vers l'externe + **pointeur court**. La contrainte des slots ne contraint que l'**INDEX**, jamais le **CONTENU** (illimité dans l'externe). **Désaturer = déverser, pas compacter pour tenir sous 30.**
- **DESCRIPTIONS** (limite **dure** plateforme : 1024 caractères, `len()` Python, jamais octets, always-on, on ne PEUT PAS les déverser) → **FACTORISER vers une compétence sœur** à déclenchement étroit, **sans jamais perdre un déclencheur** (la « Couche sous-corps », plus haut, est le mécanisme). Alerte à **90 %** : préparer la factorisation. Plafond **95 %** infranchissable par construction : aucune description livrée ne le franchit ; contrôle systématique à CHAQUE livraison dans skill-forge (mesure, factorisation d'abord si dépassement projeté, livraison ensuite). [SUPERSÉDÉ sur deux points. (1) Le plafond se compte en OCTETS UTF-8, pas en caractères : `engine/sonde_description_octets.py` (mesure du 27/08/2026 : 1 015 caractères pesaient 1 046 octets, description non chargée). (2) Le « plafond 95 % » est un concept retiré le 15/07/2026 (`skill-forge`, « Description : ROUTAGE, jamais un plafond ») : on route le détail au corps, on ne compresse pas. Mesure du 07/12/2026 : la description de ce corps pèse 969 caractères et 1 007 octets, 98,3 % du plafond]
- **CORPS** (budget des compétences-profil : ~1 500 mots) → **FACTORISER d'abord** le lourd-rare vers une sœur (sous-corps) ou **DÉVERSER** le détail vers l'externe + pointeur. La compression-qui-rogne reste un dernier recours **mort**, jamais le défaut.

**Pourquoi ce n'est PAS une perte.** Déverser et factoriser **REDISTRIBUENT** sans rien détruire (cohérent avec « distribuer sans perte » et « on ne rogne JAMAIS », plus haut). Le **journal de bord logue TOUT** (le sensible part au coffre chiffré, jamais perdu). Tout déversement est **vérifié** (sha256 + round-trip) et **redondant** (multi-canal) : aucune perte silencieuse. L'élagage de l'**INDEX** (transitoires faits, états supersédés) reste légitime parce que ces éléments sont déjà dans l'externe, on retire un pointeur **périmé**, on ne détruit pas un fait.

**Garde narrative (ferme, née d'un ratage réel).** Ne JAMAIS qualifier un récit de jetable en bloc : le narratif se juge **pièce par pièce**, car une leçon capitale peut s'y cacher. Cas réel gravé : la leçon « régénéré au lieu de partir des fichiers » a été perdue à une compaction parce que classée « narratif ». Avant de couper un passage narratif, vérifier qu'il ne porte ni leçon, ni décision, ni contexte conditionnant une règle. **En cas de doute, garder : la fidélité prime toujours sur le gain de place.** Une compression qui dénature a échoué, quel que soit l'espace gagné.

**Préservation prioritaire (profils).** Lors d'une **factorisation** de profil (sortie d'un module lourd-rare vers une sœur, type `[competence-privee]` / `-parcours`) : garder dans l'**INDEX** (le parent) l'identité, les préférences d'accompagnement ou d'interaction, et l'état des plans en cours ; le détail part dans la sœur, jamais une copie, un **pointeur**.

## Interroger un grand corpus par son INDEX, pas par le brut (greffe : src 0xu9gKF79yc)

Généralise à TOUT gros corpus la thèse déjà souveraine « les notes natives sont l'INDEX always-on, le complet vit dans l'externe ». Quand un volume important vit dans le réservoir externe (un dossier de chantier, un journal, un dump de transcripts, une base de référence), on n'aspire PAS le brut en contexte pour répondre : on construit et on interroge une **CARTE / un INDEX** du corpus (table des matières, résumés par section, mots-clés, pointeurs vers les blocs verbatim), et on ne va chercher le bloc brut QUE quand l'index désigne précisément où regarder. Gain mesuré à l'ordre de ~70× en tokens : on lit une carte légère, pas une montagne.

- **Compose avec le réservoir externe (zéro perte).** Le brut COMPLET reste dans l'externe (extension à volonté), intact ; l'index est une VUE par-dessus, jamais une compression destructrice du corpus. C'est le même geste que « note = index / externe = contenu », porté à l'échelle d'un corpus entier.
- **Compose avec `save-tokens`.** C'est un levier de pré-validation intelligente : avant d'ingérer un gros volume, se demander « un index suffit-il ? » et ne fetch le brut que sur le bloc utile. L'index est le défaut, le brut est l'exception ciblée.
- **Compose avec le pattern dossier d'archive.** Un dossier d'archive EST déjà un index maigre à déclenchement étroit. Cette greffe l'étend : quand le corpus indexé est trop gros pour tenir même en SKILL.md, l'index lui-même pointe vers des blocs verbatim dans l'externe (`state/`, `handoffs/`, `work/`), et le SKILL ne porte que la carte.
- **Garde de fraîcheur (frontière `fraicheur-multi-source`).** Un index DÉRIVE de son corpus : il peut désync (classe iii, dérivé/inventaire). Donc un index qui va NOURRIR UNE ACTION se re-vérifie contre le corpus (critère de proportionnalité de fraicheur) ; un index consulté pour s'orienter, non. On ne fait pas autorité sur un index périmé.

**OPTION, convention de navigabilité type Obsidian (greffe, src Steph Ango 8H_yizha7as).** Quand un corpus externe doit être NAVIGABLE par un humain (et pas seulement par moi), une OPTION légère : adopter la convention wikilinks `[[...]]` + frontmatter YAML par fichier, qui rend le corpus parcourable comme un graphe (Obsidian et compatibles). À garder explicitement OPTIONNELLE et cosmétique : la thèse **file-over-RAG** (le fichier comme source de vérité, lisible sans outil propriétaire) est DÉJÀ la nôtre, c'est elle qui porte la valeur. Le graphe de liens est un confort de consultation, jamais une dépendance ni une couche de plus à maintenir. À n'activer que sur un corpus réellement destiné à un parcours humain, jamais par défaut.

## Éditer la mémoire et les compétences sans casse (disciplines, 15/06/26)

Deux gardes nées de ratés réels le 15/06, sur le GESTE même d'éditer une note ou un corps de compétence.

**Fold prouvé (garde du résultat identique).** Le réflexe est déjà de FONDRE un ajout dans une structure existante plutôt que d'ouvrir un slot neuf (note groupée plutôt qu'une note par tâche ; pointeurs groupés plutôt qu'une note par dossier ; section existante plutôt qu'une section neuve qui doublonne). GARDE, le vrai ajout : ne fondre QUE si le résultat est **prouvablement identique** à ce qu'un slot dédié aurait porté, sans perte ni distorsion de fidélité. Si le fold force, dénature ou noie le contenu, ouvrir le slot ou la section dédié(e) est le bon choix. Corollaire (appliqué à cette section même) : ne pas rétrécir un principe général en le casant dans une application particulière. Fidélité > économie de slot (cohérent avec la garde narrative).

**Édition parallèle (re-view + merge additif).** Le compte est partagé : une autre conversation peut éditer la même note ou la même compétence en même temps. Donc, avant d'éditer une note OU un `SKILL.md` :
- RE-`view` l'état COURANT juste avant d'éditer ; ne JAMAIS reconstruire depuis un instantané mémorisé ni un view antérieur dans le tour. Un edit de compétence repart du **fichier courant sur disque**, pas d'une version en tête.
- MERGER de façon **additive** : préserver l'existant, ajouter par-dessus. Née d'un clobber réel (15/06) où un apport batché a été écrasé en repartant d'un état périmé.
- Cibler par **ancre de contenu** (une chaîne unique du fichier), jamais par numéro de ligne (qui glisse dès qu'une autre édition passe).
- Préférer **ADD à REPLACE** quand une autre conversation peut être active : un ajout ne détruit rien, un remplacement peut perdre une modification concurrente.

**Suppression SCRIPTÉE / EN LOT (garde du chemin BATCH, née d'un raté réel le 04/07/26).** Sœur destructive de l'« Édition parallèle » ci-dessus, autre registre : ce re-view protège l'ÉCRITURE de contenu contre le clobber concurrent ; celle-ci borne l'OP DESTRUCTIVE scriptée (`os.remove`, `rm`, `git rm`, purge/unlink en lot) sur un fichier-mémoire. Les gardes de suppression par JUGEMENT (« si doute, PROPOSE-ONLY » de [[veille-nocturne-de-rigueur]] ; « gate de sûreté » de Clôture mémoire, qui exige une CONFIRMATION HUMAINE sur le lot) supposent un arbitre qui DOUTE ; un batch ne doute pas, il déroule une liste figée à l'instant du plan. D'où trois prédicats **MÉCANIQUES** (vérifiables par le script lui-même), à **ABORT par défaut**, l'op ne passe QUE si les trois passent, item par item, JUSTE AVANT le remove :
- **RE-PREUVE DE [noeud] CONDITION SUR SON DURABLE, à l'instant T** (application au geste destructif-scripté du réflexe déjà souverain de [[reprise-express]] : preuve sur le durable pour tout STATUT dont dépend une action irréversible). Un item n'est `TRANSITOIRE-FAIT`/`SUPERSÉDÉ` « clair » que si sa condition d'élagage propre est RE-LUE et PROUVÉE remplie contre le durable de record **DE CETTE condition**, re-lu à l'instant T : condition en commits/handoffs → `git fetch` puis preuve sur `origin/main` ; condition en validation utilisateur / réception matérielle / état d'une autre machine → la source qui l'atteste ; aucun durable interrogeable par le script → non prouvable → **ABORT cet item** (PROPOSE-ONLY, jamais une perte). Jamais sur un état supposé plus tôt dans la passe (raté 04/07 : 2 des 3 handoffs committés 5-43 min APRÈS le remove).
- **PARITÉ PLAN↔CODE (le cœur neuf).** Tout item marqué `KEEP` / `NON-TOUCHÉE` / condition-non-remplie dans le plan écrit de la MÊME passe est INTOUCHABLE par le code de cette passe ; une divergence plan→code sur une op destructive est un BUG, pas une optimisation → STOP, on réconcilie, on ne supprime pas par-dessus son propre plan (raté 04/07 : plan « garde sa condition, NON TOUCHÉE » 24 min avant, code supprimé quand même).
- **FILET HORS-GIT.** Cible non versionnée (dossier mémoire natif = zéro `git revert`) → la garde d'intégrité SOUVERAINE de [[extension-a-volonte]] (sha256 + round-trip vérifié, aucune perte silencieuse) mord AVANT l'unlink : pas de backup vérifié posable → dégrader en PROPOSE-ONLY. La récupération par transcript est de la chance, pas une méthode.

**Troncature au replace d'une note surdimensionnée (garde de TAILLE, née d'un raté réel le 22/06/26).** Distincte du clobber concurrent ci-dessus (autre cause, même remède). Un `memory_user_edits replace` d'une note DEVENUE GROSSE se TRONQUE silencieusement : le contenu repart amputé, sans erreur visible = corruption silencieuse (prouvé sur la note 11, fenêtre patchnote, le 22/06 ; contre-mesure du chantier persistance parfaite).
- RÈGLE : au-delà d'un seuil de taille, JAMAIS de replace monobloc d'une note. D'abord la DÉGONFLER (flush du durable vers sa maison committée, cf. Cycle de vie ; ou factoriser/scinder), PUIS éditer la version réduite. Replace inévitable → par petits deltas vérifiés, jamais un bloc.
- VÉRIFICATION (intégrité d'écriture, standard des porteurs persistés étendu aux notes) : après tout replace d'une note non triviale, RELIRE (`view`) et confirmer l'absence de troncature AVANT de tenir l'écriture pour faite.
- Une note qui RÉCLAME un gros replace est le SYMPTÔME qu'elle a débordé son rôle de sas : la traiter (dégonfler), pas la rafistoler. Cas vif identifié le 22/06 : la maxime de checkpoint (note always-on M1-M9) est devenue trop grosse pour un replace sûr ET le budget de notes est saturé → impossible d'y ajouter en l'état ; elle doit être factorisée (ou son volume migré hors note) avant tout ajout. C'est la garde qui mord sur le porteur le PLUS critique.

## Toucher au format d'un artefact casse l'organe qui le maintient (27/07/2026)

Un artefact de mémoire et l'organe qui le maintient forment un COUPLE. Le 27/07/2026, la compaction des
lignes de carte de l'index (geste juste, qui a bien désaturé) a rendu le cartographe **incapable de
tourner** : il n'acceptait qu'une seule forme de ces lignes. Plus aucun relogement possible, donc un
index qui ne pouvait plus que grossir, et rien ne le signalait puisque l'entretien répondait « rien de
froid ».

- Changer la FORME d'une ligne d'index ou d'une carte ? Passer le cartographe dessus AVANT de clore, ou
  rendre son analyseur tolérant dans la même passe.
- Réparer un analyseur ? **PRÉSERVER la forme reçue**, jamais la ré-imposer : rendre sa forme longue à
  une ligne compactée défait le désengorgement et re-sature au tour suivant.
- Tolérer plusieurs formes ne veut pas dire tout accepter : le refus d'une ligne qui n'est PAS une carte
  reste un cas de banc obligatoire.
- Un rollback se juge sur TOUS les fichiers qu'écrit l'opération. Celui du vérificateur restaure
  l'index et pas les cartes, d'où des accroches présentes des deux côtés après une passe avortée.

## FRONTIÈRE ÉTAT-vs-MÉMOIRE (ordre, 07/08/2026)

Avant toute écriture en mémoire (mémoire native claude.ai, `bootstrap-code/note-memoire-claude-ai.md`),
un seul test : **quelle commande me redonne ce fait ?** Une commande existe, on grave la commande
et pas le fait. Aucune commande ne le rend, on grave le fait. Une règle, un ordre, une décision
n'ont aucune sonde, donc ils se gravent ; un état en a toujours une, donc il se pointe.

`state/`, `handoffs/`, `signals/`, `lessons/` ne sont pas concernés : l'état y est chez lui.

Table des sondes, étapes numérotées, témoins et exemptions : `doctrine/etat-vs-memoire.md`.
Le sous-ensemble mécanique s'EXÉCUTE, il ne se lit pas : `engine/memoire/etat_memoire_gate.py`,
câblé en PreToolUse, copie unique au chemin de repo.
Sonde : `python engine/memoire/etat_memoire_gate.py --banc` rend 12 sur 12.

## Lint sémantique de la mémoire : renvois manquants, fusions, contradictions (gravé le 19/09/2026)

_Ordre l'humain du 19/09/2026 : « une solution qui permet de fusionner, synthétiser quand X faits se sont produits ». Balayage
skills.sh du même jour (skill-check, Mode C, ex find-skills, 8 requêtes, filtre 1 000 installs) : `second-brain-lint` (nicholasspisak/second-brain,
2 336 installs, AUCUNE licence, donc jamais installée) nomme trois contrôles que `verif_integrite.py` ne fait pas ; `knowledge-
synthesis` (anthropics/knowledge-work-plugins, Apache-2.0, 6 103 installs) porte la politique de fusion. Les deux IDÉES sont
greffées ici, aucun texte n'est repris ; `memory-md-management`, `llm-wiki`, `deep-agents-memory` écartés (audit de CLAUDE.md,
client d'une application tierce, sans licence)._

**Ce que verif_integrite.py mesure déjà** : orphelines, liens morts, accroches mutilées. **Ce qu'il ne mesure pas** : deux
mémoires qui portent la MÊME règle (redite, ou version antérieure), deux mémoires qui se CONTREDISENT, deux mémoires sur le
même objet qui ne se CITENT pas. Le 19/09, la compétence brochures disait « lettrées A/B/C » pendant que le moteur disait
« lettrage ÉRADIQUÉ » : une contradiction que rien ne mesurait.

**Organe, en deux passes, pour être payable :**
1. **Pré-passe DÉTERMINISTE** (`engine/memoire/lint_memoire_semantique.py`, zéro LLM, 3 s) : entités rares par idf (≥ 2,0),
   paires de mémoires qui partagent ≥ 4 entités sans se citer par `[[slug]]`, quasi-doublons de titre (Jaccard ≥ 0,70),
   mémoires marquées SUPERSÉDÉ dans leur corps mais pointées sans marque dans l'index. Mesure du 19/09 : 704 mémoires,
   1 885 paires ≥ 4, 64 paires ≥ 10 ; en tête « mécanisme durable : pointeur pas copie » ↔ « paramétrer par pointeur jamais
   par copie » (17 entités communes, jamais liées).
2. **Juge ROUTÉ** sur le lot borné (≥ 10 entités) : verdict fermé par paire, `fusion | renvoi | contradiction | distincts`,
   avec l'absorbant et l'unique à conserver ; nature = verdict de vérification → sonnet + high (table du routeur) ; toute FUSION
   est relue par la session avant d'avoir lieu (Invariant rendu final).

**Politique de fusion (greffe knowledge-synthesis, Apache-2.0) :** quand deux textes disent la même chose, le plus COMPLET
absorbe, puis le plus AUTORITAIRE (un ordre daté de l'humain prime sur une déduction), puis le plus RÉCENT ; l'unique de l'absorbé
passe verbatim dans l'absorbant, l'absorbé reçoit une ligne « FUSIONNÉ dans [[absorbant]] le JJ/MM » et sort de l'index, jamais
du disque. On ne fusionne JAMAIS : deux textes qui tirent des conclusions différentes ; une règle et son évolution datée (deux
moments, on lie) ; deux points de vue de personnes différentes. Une CONTRADICTION se tranche par l'ordre le plus récent DATÉ,
et le texte périmé reçoit la marque SUPERSÉDÉ à l'endroit que la session LIT (le gate, la ligne d'index), pas seulement dans
une incise (leçon du 26/08, « plat en gros plan »). Cadence : après chaque moisson, et à chaque franchissement de 90 % de
l'index.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)
- **Déclencheurs oraux.** « ta mémoire », « mets ça en mémoire », « retiens ça », « note-le », « souviens-toi de ça », « oublie ça » ; « M9 » (réflexe d'interception à l'écriture) arrive en « aime neuf » ou « M neuf ». La casse et les accents se perdent, le sens suffit.
- **Capture proactive en vocal.** Le réflexe ne dort pas : un engagement pris à l'oral (« la prochaine fois tu vérifies X ») se capture DANS le tour, comme à l'écrit. La note native est un outil d'écriture : la poser AVANT tout appel à l'outil d'attente, jamais après (après expiration, seule la lecture reste et la capture serait perdue).
- **Sortie parlée.** On ne lit ni le compteur de notes, ni le texte d'une note, ni un chemin de dépôt, ni une table de sondes. La voix dit en une phrase ce qui est retenu et où (« c'est noté dans ta reprise », « c'est parti dans ton profil »).
- **Pas d'autorisation.** Ranger, router, déverser vers le dépôt est opérationnel : jamais « tu veux que je le note ? ». Seule confirmation maintenue : la suppression ambiguë ou en lot (gate de sûreté de la Clôture mémoire), posée en une phrase fermée.
- **Travail de fond.** Revue d'hygiène, déversement vers le réservoir externe, promotion vers un profil, lint sémantique : jamais en direct dans la voix. Ils partent à un ouvrier côté machine (`spawn-cli-autonome`) qui écrit, vérifie l'intégrité, pousse et notifie ; la voix annonce en une phrase ce qui part.
- **Frontière état contre mémoire.** Le test « quelle commande me redonne ce fait ? » tient aussi à l'oral : un état dicté se pointe, il ne se grave pas.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
