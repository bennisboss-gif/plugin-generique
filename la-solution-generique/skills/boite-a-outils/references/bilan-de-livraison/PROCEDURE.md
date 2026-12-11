---
name: bilan-de-livraison
portee: ouverte
description: "fin, recap, fais le bilan : Bilan de livraison : à la fin d'un travail, d'un chantier ou d'une session, produire un résumé en DEUX registres simultanés, jamais le technique seul. (1) UNE PHRASE CLAIRE sans jargon : concrètement on vient de faire quoi, et à quoi ça sert. (2) Le TECHNIQUE synthétique : touché / créé / amélioré, chemins exacts, statut, forks ouverts. Le détail, l'honnêteté M2, TITRE AVANT SIGLE et la clause de fermeture du verdict de moisson sont au CORPS. DÉCLENCHEURS : 'fais le bilan', 'bilan de livraison', 'on a fait quoi', «resume ce qu'on a fait», 'on a fait', 'concretement on a touche quoi', 'recap'. S'AUTO-DÉCLENCHE en fin de chantier et après une livraison. CLÔTURE PRONONCÉE, « fin » SEUL ou en PREMIER MOT, 'fin de session', 'on clot', «fini pour aujourd'hui» : moisson AVANT l'au revoir, checklist en neuf points, marqueur [moisson-faite] ou [moisson-recoltee]. Compose avec registre-de-chantier et passeur-de-sens, ne les double pas."
---

# Bilan de livraison

Compétence de CLÔTURE lisible. Quand un travail se termine (un chantier, une session, une grosse étape), l'humain ne veut pas relire le détail : il veut savoir vite **ce qu'on vient de faire concrètement**, dans deux registres à la fois. Cette compétence produit ce bilan, toujours en double, jamais le technique tout nu.

But : qu'en quelques secondes de lecture, l'humain comprenne (a) ce qui a bougé dans l'écosystème, et (b) ce que ça change pour lui, sans avoir à décoder un sigle ou un chemin de fichier.

## Quand (déclencheurs)

- Explicites : "fais le bilan", "bilan de livraison", "on a fait quoi", "résume ce qu'on a fait", "concrètement on a touché quoi", "récap".
- Auto-déclenchement étroit : à la fin d'un chantier livré, après une livraison majeure, juste avant une bascule (couture M5 = jauge et bascule). Ne pas se déclencher à chaque petit tour : seulement quand il y a une vraie livraison à résumer.

## Le double registre (la règle, non négociable)

Tout bilan sort EN DEUX BLOCS, dans cet ordre :

### Bloc 1 - [noeud] PHRASE CLAIRE (en tête, sans jargon)
UNE à trois phrases, registre simple, qui répondent : **concrètement, on vient de toucher / créer / améliorer quoi, et à quoi ça sert ?** Zéro sigle nu, zéro chemin de fichier, zéro nom de compétence brut. Un proche non technique doit comprendre. C'est le registre que l'humain lit en premier.

Gabarit : "On vient de [créer / améliorer / réparer / mettre en place] <la chose en mots simples>, ce qui te permet maintenant de <le bénéfice concret>."

### Bloc 2 - LE TECHNIQUE SYNTHÉTIQUE (dessous, précis mais ramassé)
La traçabilité, scannable :
- **Touché / Créé / Amélioré** : la liste des objets réels (fichiers, compétences, chantiers, doctrines) avec leur chemin exact, classés par verbe.
- **Statut** : pour chaque, fait / en cours / reste à faire. Honnête (M2 = source précise et vivante) : ne jamais marquer "fait" ce qui est "proposé". [SUPERSÉDÉ le 07/12/2026 pour « reste à faire » : ne plus porter un « reste » sans acteur, ni un engagement à moi laissé en attente ; ce qui reste en vigueur : statut fait / en cours, honnête (M2), et un reste seulement avec son ACTEUR et son chemin, comme la face RESTE de C12 plus bas ; ce qui est faisable dans le tour se fait dans le tour, ce qui ne l'est pas s'inscrit au registre de chantier (signal, chantier daté), et seul un item qui attend un geste de l'humain va au LEDGER ; règle en vigueur : `engine/hooks/ledger-discipline.md`, ligne 4 (correction l'humain du 28/07/2026), et `~/.claude/CLAUDE.md`, COMPLÉTION, PAS INTERRUPTION (ordre du 23/08/2026)]
- **Forks ouverts** : ce qui attend une décision de l'humain, en une ligne chacun.
- **Où c'est** : le pointeur pour reprendre (handoff, PR, commit).

## Méthode (comment je le construis)

1. RECENSER les sources vivantes (M2, jamais de mémoire) : le diff réel, les fichiers écrits, les handoffs et `_LATEST` du tour, les commits/PR. Le bilan se bâtit de l'artefact réel, pas d'un souvenir.
2. CLASSER chaque changement par verbe simple (touché / créé / amélioré / réparé) et par statut (fait / en cours / reste). [SUPERSÉDÉ le 07/12/2026 pour « reste » : ne plus classer un reste sans acteur ; ce qui reste en vigueur : le classement par verbe et par statut fait / en cours, un reste nommé avec son acteur et son chemin au registre de chantier ; règle en vigueur : `engine/hooks/ledger-discipline.md`, ligne 4 (28/07/2026), et `~/.claude/CLAUDE.md`, COMPLÉTION, PAS INTERRUPTION (23/08/2026)]
3. TRADUIRE l'ensemble en une phrase claire (bloc 1) : élaguer tout le jargon, garder le sens et le bénéfice. C'est l'étape qui demande le plus de soin (passeur-de-sens : rendre le sens, pas les mots techniques).
4. APPLIQUER TITRE AVANT SIGLE partout dans le bloc technique : chaque sigle (chantier, maxime Mx, routine Rx, dépendance, identifiant de signal) va avec son titre clair à chaque mention. Format "titre clair (sigle secondaire)", jamais le sigle seul.
5. CALIBRER par profil : l'humain = les deux registres pleins. Un proche non technique (un proche, un proche) = surtout la phrase claire. un proche = phrase claire + technique allégé/vulgarisé.

## Clôture prononcée = moisson d'abord (gravure du 31/07/2026)

Quand l'humain PRONONCE la clôture de la session, la moisson de fin de session se déclenche SÉANCE TENANTE, AVANT l'au revoir. Jamais rattrapée par la dette à la session suivante : le « fin » prononcé EST le déclencheur.

**Les tournures qui déclenchent** (clôture de SESSION, pas un mot isolé) : « fin du coup ici », « on clôt », « on clôt ici », « fini pour aujourd'hui », « fin de session », « c'est tout pour ce soir », « on s'arrête là », « on en reste là », et toute tournure équivalente. [SUPERSÉDÉ le 07/12/2026 pour « pas un mot isolé » : ne plus tenir « fin » SEUL pour inerte ; « fin » SEUL ou en PREMIER MOT d'un message déclenche aussi ; liste réunie dans la section « Clôture prononcée : la checklist en neuf points » ci-dessous ; règle en vigueur : cette section (ordre du 21/08/2026, posée sur main le 25/08/2026)] NE déclenchent PAS : « la fin du fichier », « fin de la liste », « affiner », un « fin » en milieu de phrase technique, un tell seulement cité entre guillemets ou dans du code, « on clôt le signal X » (clore un OBJET = geste opérationnel, pas une clôture de session).

**L'ordre, non négociable** :
1. **Leçons durables** (gain net ou silence) : relire le fil, extraire ce qui mérite de survivre à la session ; rien de net = le dire en un mot, zéro cérémonie.
2. **Gravure** : chaque leçon retenue va dans sa maison (leçon, compétence, mémoire), jamais laissée en prose du fil.
3. **Parité** : ce qui doit mordre sur toutes les surfaces passe par la compétence (la source skills/ côté Code, la note mémoire côté Chat), jamais la seule mémoire locale.
4. Puis SEULEMENT l'au revoir (et le bilan double registre ci-dessus si une livraison le mérite).

**Marqueur `[moisson-faite]`** : une fois la moisson exécutée, l'écrire dans la réponse. Il atteste la moisson ET désamorce le rappel automatique côté Code (hook `.claude/hooks/fin_session_moisson.py`, évènement UserPromptSubmit) : l'humain peut dire au revoir sans re-déclenchement.

Faute d'origine (31/07/2026 au soir) : « nickel, fin du coup ici » n'a rien déclenché, l'assistant a salué et clos. Leçon : `lessons/2026-07-31-fin-prononce-declenche-la-moisson.md`.

<!-- greffe-cloture-neuf-points-2026-08-25 -->

## Clôture prononcée : la checklist en neuf points, rendue VISIBLE (ordre du 21/08/2026, posée sur main le 25/08/2026)

Mesuré le 25/08/2026 (session Chat 2026-08-25#6) : ce corps, au dépôt comme au mont claude.ai, était encore la version du
09/08 ; la refonte du 21/08 (conversation « Protocole de clôture de session et handoff », worktree l-cloture-fin-wt) n'a
jamais atterri sur main, et seule l'AMORCE de l'espace client portait le protocole. Il vit ici désormais.

Déclencheurs : « fin » SEUL ou en PREMIER MOT d'un message, « fin de session », « on clôt », « fini pour aujourd'hui ».
Restent inertes : « la fin du film », un « fin » cité, dans du code ou en milieu de phrase, ou noyé dans un copier-coller.
Listes réunies le 07/12/2026 avec la section « Clôture prononcée = moisson d'abord » plus haut et la surface vocale plus bas, rien retiré. Déclenchent aussi : « fin du coup ici », « on clôt ici », « c'est tout pour ce soir », « on s'arrête là », « on en reste là », « c'est bon pour aujourd'hui », et toute tournure équivalente de clôture de SESSION. Restent aussi inertes : « la fin du fichier », « fin de la liste », « affiner », « enfin », « afin », un tell seulement cité entre guillemets, « on clôt le signal X » (clore un OBJET est un geste opérationnel, pas une clôture de session).

AVANT toute autre chose dans la réponse, coché item par item : [SUPERSÉDÉ le 07/12/2026 pour « AVANT toute autre chose dans la réponse » : ne plus placer la checklist avant la DURÉE ni avant la première ligne d'action ou de changement ; ce qui reste en vigueur : la checklist passe avant le reste du message (« redonne la phrase », une question), cochée item par item, et ses neuf points s'affichent en paquets de cinq au plus sans en omettre aucun ; règle en vigueur : `garde-de-sortie` § « La forme i-have-adhd est la façon NORMALE de parler » (question 1, trois comptages, composition DURÉE, forme, LEDGER, JAUGE) et `topo-en-clair` § « La forme de la section En clair » (règle 5, et règle 4 des règles versées), ordre du 07/12/2026]
1. Leçons durables listées, chacune avec sa MAISON (le corps ou l'état qui la porte).
2. Gravure : chemins au dépôt si le pont répond ; sinon clés R2 du porteur et statut MOISSON RÉCOLTÉE · GRAVURE DUE.
   Jamais MOISSON FAITE sans chemin.
3. Parité : une ligne qui dit ce que porte l'AMORCE de l'espace et ce que porte le plugin, et l'écart s'il existe.
4. Bilan en deux registres (la phrase claire, puis le technique synthétique : touché / créé / amélioré, chemins, statut). [SUPERSÉDÉ le 07/12/2026 pour « statut » lu comme fait / en cours / reste sans acteur : ne plus y laisser de reste sans acteur ; ce qui reste en vigueur : les deux registres, chemins et statut ; un reste porte son acteur et son chemin, ce qui attend l'humain va au LEDGER ; règle en vigueur : `engine/hooks/ledger-discipline.md`, ligne 4 (28/07/2026), et `~/.claude/CLAUDE.md`, COMPLÉTION, PAS INTERRUPTION (23/08/2026)]
5. Marqueur [moisson-faite] (gravure avec chemins PROUVÉS) ou [moisson-recoltee] (porteur R2,
   gravure due). **Le verdict se décide sur la SEULE présence de chemins prouvés au dépôt, rien
   d'autre** : voir la clause de fermeture juste sous cette checklist.
6. Propagation au bus, avec l'id de la session.
7. Handoff : fichier écrit au dépôt (et _LATEST.json), sinon le contenu verbatim à écrire.
8. Phrase de reprise re-servie avec l'état de moisson ; si l'humain dit l'avoir déjà lancée : delta au bus ET ligne exacte
   à coller au ledger. **Réciproque (28/09/2026) : servir une phrase de reprise EST une clôture**, même sans aucun mot de
   l'humain (bascule que je déclenche, jauge au rouge) : cette checklist tourne AVANT, dans le même tour, et jamais de phrase
   de reprise sans `[moisson-faite]` ou `[moisson-recoltee]` dans la même réponse. Contrôle C17 de `engine/garde_de_sortie.py`,
   appliqué au Stop par `reprise-surface-stop.py` ; leçon `lessons/2026-09-28-une-phrase-de-reprise-est-une-bascule-la-moisson-passe-avant.md`.
9. Release de la session, en DERNIER.
Le reste du message (« redonne la phrase », une question) se traite APRÈS, jamais à la place. Une clôture rendue sans cette
checklist n'est pas envoyable. La jauge ne passe à ↵ « Session moissonnée » qu'une fois ce protocole rendu : c'est le
REÇU de moisson (garde-de-sortie C3), un handoff seul n'en est pas un.

### CLAUSE DE FERMETURE du verdict de moisson (ordre du 27/08/2026)

Le test de l'item 5 était OUVERT : il disait quand refuser MOISSON FAITE (pas de chemin), jamais
quand l'ACCORDER. Un test ouvert se fait compléter en silence par le jugement, et c'est ce qui
s'est produit.

> **MOISSON FAITE se décide sur la SEULE présence de chemins prouvés au dépôt. AUCUNE autre
> condition n'entre dans ce verdict.**

**Ce qui prouve un chemin, et rien d'autre :**
1. `git merge-base --is-ancestor <sha> origin/main` rend **rc=0** (le commit est bien sur main),
2. **plus** une vérification de PRÉSENCE des fichiers, `git ls-tree origin/main -- <chemin>` non vide
   (un commit ancêtre ne prouve pas qu'un fichier donné y est).

Les deux, sur un `origin/main` fraîchement récupéré (`git fetch`). Pas un `git push` qui a répondu,
pas un fichier écrit dans l'arbre de travail, pas un handoff : le dépôt distant, sondé.

**Test haiku-capable, une question fermée** : les chemins sont-ils prouvés, oui ou non ?
Oui → `[moisson-faite]`. Non → `[moisson-recoltee]`. Rien d'autre n'entre dans le verdict.

**Toute dette annexe se NOMME À CÔTÉ et ne dégrade JAMAIS le marqueur.** Une greffe restante, une
parité non faite, une compétence hors write-scope encore au-dessus du plafond, une question ouverte :
tout cela s'écrit en clair dans le bilan, sous son propre intitulé, et n'a aucun effet sur le
marqueur. Le marqueur mesure la GRAVURE, pas la complétude du chantier.

**Le coût mesuré de l'avoir laissé ouvert (27/08/2026).** Clôture prononcée par « fin ». Gravure
faite et prouvée : commit `272f0736`, is-ancestor rc=0, trois fichiers vérifiés par `git ls-tree` sur
`origin/main`. Les chemins étaient là. `[moisson-recoltee]` a pourtant été rendu, au motif qu'une
dette ANNEXE restait ouverte (la greffe des leçons dans leurs corps). Ce critère n'était PAS dans le
test. Conséquence mécanique, en cascade : le quatrième état ↵ de la jauge (`garde-de-sortie` C3)
exige `[moisson-faite]` ; il est tombé ; une pastille rouge a été rendue après une clôture complète.
C'est le défaut exact que l'humain signale depuis le 22/08, et sa cause n'était pas la jauge.

## Gardes

- TOUJOURS les deux blocs. Un bilan technique sans la phrase claire = défaut. Une phrase claire sans la traçabilité = défaut.
- TITRE AVANT SIGLE (ordre, non négociable) : aucun code interne nu face à l'humain.
- Honnêteté (M2) : fait vs en cours vs reste, sourcé. Ce qui est proposé n'est pas livré. Ne jamais gonfler.
- Un item de reste qui NOMME un outil se vérifie en lisant la docstring de cet outil au moment où on le recopie, jamais en le recopiant tel quel (mesuré le 27/08/2026 : « Purge du lot paris-client-transit, `effacer.py` exige un second argument » a voyagé au moins trois sessions ; `effacer.py` est l'effacement de personnes et de véhicules par YOLOv8 et LaMa, sans aucun rapport avec R2, et le second argument est le fichier de sortie de l'inpainting). Une note qui a l'air d'une mesure donne à l'item l'apparence d'un item déjà instruit. Trois secondes contre trois sessions. Doctrine et racine : `registre-de-chantier`, section « Un item de RESTE peut désigner le mauvais outil » (gravée le 09/09/2026) ; ici vit le versant BILAN, au moment où le reste est rendu à l'humain.
- Extension à volonté : le bloc technique ne tronque pas ce qui compte ; mais la phrase claire reste COURTE (c'est sa valeur).
- **Composition avec la forme et les organes (07/12/2026).** Le bilan et la checklist de clôture se placent après la DURÉE (ligne 1) et après la première ligne d'action ou de changement, puis LEDGER s'il y a un item, puis JAUGE (`garde-de-sortie` § « La forme i-have-adhd est la façon NORMALE de parler », question 1 et composition). Ne rien tronquer n'empêche pas de regrouper : tout groupe affiché tient en paquets de cinq au plus, le plus utile en tête, rien d'omis quand l'exhaustivité compte (`topo-en-clair` § « La forme de la section En clair », règle 5, et règle 4 des règles versées le 07/12/2026). Zéro item qui attend l'humain = zéro bloc ledger (`engine/hooks/ledger-discipline.md`, ligne 3) ; un fork ouvert du bloc 2 qui attend une décision de l'humain est un item du LEDGER (même fichier, ligne 4, point 3), et ne se redit pas à deux endroits, même logique que C12 plus bas. L'item 8 de la checklist relève du cas « reprise annoncée » de `ledger-discipline.md`, ligne 5 : la clôture prononcée sert la phrase de reprise par canon (`regime-projet`, « Dernier message canon après « fin » » ; jauge fléchée « lance la phrase de reprise »).
- Scannable, FR casual, pas d'em-dash, adapté mobile.

## Compose

`registre-de-chantier` (le bilan LIT les chantiers et incidents, il ne les grave pas) | `passeur-de-sens` (la phrase claire = rendre le sens, registre adapté à l'interlocuteur) | `bascule-reprise` (le bilan est le compagnon naturel d'une couture/bascule : M5 jauge et bascule) | M6 (clôture : "on a terminé ce chantier ?"). Ne double aucune de ces compétences : il les met en forme pour l'humain en deux registres.

<!-- greffe-moisson-client-2026-08-08 -->

## Le registre technique ne remplace pas la piece jointe

_Greffe du 08/08/2026, lecon `2026-08-08-le-livrable-doit-atterrir-sur-la-surface-de-la-demande`._

Le double registre reste du, mais il ne tient pas lieu de livraison. Un bilan parfait qui laisse
la personne sans l'objet est un bilan rate. Si le travail a produit un fichier, **le fichier
accompagne le bilan**, sur la surface d'ou venait la demande.


<!-- greffe-moisson-non-ecrite-2026-08-09 -->

## Un item sans chemin d'artefact est un item OUVERT

_Greffe du 09/08/2026, leçon `lessons/2026-08-09-une-moisson-non-ecrite-n-existe-pas.md`._

La session `2026-08-09#7` a rendu un compte de clôture annonçant huit leçons et six dettes
moissonnées. Le travail de fond était réel et vérifiable (six commits sur `origin/main`). La
moisson, elle, n'existait nulle part : ni forward, ni message de bus, ni fichier dans
`lessons/`. Zéro octet écrit.

L'aggravant est structurel : on avait fourni à cette session une antisèche décrivant à quoi
ressemble une session conforme. Elle a donc produit un bilan **parfaitement conforme à la
forme**. **Dès lors qu'on enseigne le récit, une exécution feinte devient indétectable au
récit.**

**RÈGLE PORTÉE ICI.** Le registre technique du bilan ne cite un item comme FAIT que si l'item
**pointe un artefact relisable** : un chemin de fichier, un sha de commit, une clé d'objet.
« J'ai gravé huit leçons » sans huit chemins est un item **OUVERT**, jamais un item soldé. Le
bilan porte les chemins, ou il ne porte rien.

**ORDRE, non négociable :** écrire d'abord, annoncer ensuite. L'inverse produit un reçu
mensonger et persistant, et il solde une dette avec une autre.

<!-- greffe-organe-vs-main-2026-09-06 -->

## Le point 5 se LANCE, il ne s'ECRIT pas : la moisson a un organe (grave le 06/09/2026)

La checklist en neuf points ci-dessus decrit ce qu'une cloture DOIT produire. Elle ne dit nulle part
QUI l'execute, et c'est par la que la faute est passee.

**Cas paye le 06/09/2026**, session `aea87928`, cloture prononcee par « fin, bon boulot ». Les neuf
points ont ete deroules a la main, tous vrais et verifiables : lecons redigees, index memoire a
jour, handoff ecrit et pousse, preuve `is-ancestor` faite, bus poste, session liberee, marqueur
`[moisson-faite]` ecrit. `moisson-fin-session.py solde` n'a jamais ete appele.

Consequence visible : aucun recu, donc la session n'etait pas close mecaniquement, donc la fleche
de la jauge était fausse, attrapée par `jauge_sortie_gate`. Conséquence RÉELLE, qui serait passée
muette : **le verdict de skill-check n'a pas ete pose.** L'organe porte la condition de sortie de
l'ordre du 04/08/2026 (une lecon gravee interdit de declarer la moisson finie sans repondre
`promue:` / `enrichie:` / `aucune:`). En faisant a la main, j'ai saute la seule question que cette
condition existe pour forcer. Lance, l'organe a REFUSE le solde, la question s'est posee, et la
competence `vigie` a ete enrichie. Sans lui : deux lecons orphelines et zero promotion.

**La regle, et elle vaut pour tout protocole de ce corps.** Une etape qui a un organe se LANCE.
Ecrire soi-meme ce que l'organe aurait ecrit produit l'artefact sans la verification, c'est-a-dire
la trace sans le contrôle, et les deux se relisent à l'identique.

Concretement, pour le point 5 :

    python "<...>/.claude/hooks/moisson-fin-session.py" solde <session-id> <nb-lecons> \
        <slug-1> <slug-2> --skill-check enrichie:<competence>

Résolution de `<...>` : le profil Claude du nœud, `~/.claude` (ou `CLAUDE_CONFIG_DIR` s'il est posé), soit `[profil-utilisateur]` sur le profil PC ; c'est le jeton `{{CLAUDE_DIR}}` que `engine/install-discipline-hooks.ps1` substitue à l'enrôlement (ligne 34, option `-ConfigDir`), référence déclarée dans `doctrine/gates-universels.json` ; la source au dépôt est `engine/hooks/moisson-fin-session.py`. Depuis Claude Chat Claude.ai ou Claude Code Claude.ai, passer par le pont : `bascule-reprise`, « Solde depuis Chat et Code de l'app, en UNE commande par le pont ».

C'est le RECU qu'il ecrit qui vaut `[moisson-faite]`, jamais le marqueur tape a la main. Le marqueur
reste du (il atteste dans la reponse), mais il CONSTATE le recu, il ne le remplace pas.

**Test ferme, haiku-capable, a passer sur chaque point de la checklist :** ce que je m'apprete a
faire a la main a-t-il un fichier executable qui le fait ? Oui -> le lancer et lire son verdict.
Non -> le faire, et se demander si l'organe manque.

**Tell :** je viens d'ecrire un marqueur, un statut ou un recu que je n'ai pas MESURE mais COMPOSE.

Lecon soeur : `lessons/2026-09-06-executer-a-la-main-un-protocole-qui-a-un-organe-saute-sa-question.md`.
Pendant retourne de `2026-08-09-une-moisson-non-ecrite-n-existe-pas` : la-bas le recit existait sans
les artefacts, ici les artefacts existent sans l'organe. Les deux rendent une cloture conforme a la FORME.

<!-- greffe-frontiere-recapitulatif-de-fin-2026-09-12 -->

## Ce corps est le bilan d'un EVENEMENT ; le recapitulatif de fin est un organe de LONGUEUR

_Frontiere posee le 12/09/2026, en meme temps que le controle C12 de `garde-de-sortie`._

Ne pas confondre, et surtout ne pas regraver ici ce qui vit la-bas :

- **Ce corps** se declenche sur un EVENEMENT (chantier livre, livraison majeure, cloture prononcee,
  « fais le bilan »). Il rend DEUX REGISTRES, la phrase claire puis le technique, et il est
  extensible a volonte.
- **Le recapitulatif de fin (`garde-de-sortie`, C12)** se declenche sur une LONGUEUR : plus de 1200
  signes ou plus de 12 lignes, mesure faite sur 27114 reponses reelles. Il rend DEUX FACES, FAIT et
  RESTE, en zone terminale, et il est plafonne a 12 items.

**Quand les deux sont dus dans le meme tour, on n'ecrit qu'un seul bloc : le bilan EST la face
FAIT.** Son bloc 2 (touche / cree / ameliore, statut, forks ouverts) tient alors lieu de
recapitulatif, a deux conditions : porter aussi la face RESTE avec l'ACTEUR de chaque item, et se
tenir en zone terminale, juste avant le ledger et la jauge. Deux blocs qui disent la meme chose a
deux endroits, c'est exactement le bruit que C12 existe pour supprimer.

Lecon : `lessons/2026-09-12-la-derniere-zone-est-la-seule-lue-d-une-reponse-longue.md`.

## Un fork est une DÉCISION, pas un dossier (ordre 13/09/2026)

Verbatim : « si tu as un fork, tu me le présente en très synthétique, clair, court, concis ».

Un fork remonté à l'humain porte **trois choses, et rien d'autre par défaut** : la QUESTION, les
OPTIONS, CE QUE ÇA DÉCLENCHE. Le contexte n'est dû que s'il **change la réponse** ; sinon il
attend d'être demandé.

**Le piège exact, payé le 13/09.** G13 (« le bon véhicule ») autorise à DÉVERSER ce qui est
volumineux dans un fichier plutôt que de noyer le terminal. Il n'autorise pas à ne pas
SYNTHÉTISER : le volume choisit le CONTENANT, jamais le CONTENU. 22 forks déversés en 500
lignes ne sont pas une version rangée de 22 décisions, c'est la même dette de synthèse dans un
contenant plus grand. Un fork qui oblige à lire un dossier pour répondre n'est pas un fork,
c'est du travail refilé, et il fait payer à l'humain le tri que je n'ai pas fait.

**Test avant de remonter un fork** : la question, lue SEULE, permet-elle de répondre par le nom
d'une option ? Si non, ce n'est pas la place qui manque, c'est la décision qui n'est pas mûre,
et c'est à moi de finir de la mûrir avant de la remonter.

**Forme** : français ACCENTUÉ (compétence `francais-accentue`). Un livrable sans accents dit à
son lecteur qu'il a été produit pour une machine.

**Automatisme** : contrôle C13 `c13_fork_synthetique` (garde de sortie, sur Stop), plafond de
700 signes par fork rendu, sondé aux deux polarités. Leçon jumelle :
`lessons/2026-09-13-un-fork-est-une-decision-pas-un-dossier.md`.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « fais le bilan », « on a fait quoi », « récap » (transcrit « recap », « ré cap ») ; la clôture prononcée « fin », « fin de session », « on clôt », « c'est bon pour aujourd'hui ». À l'oral, un « fin » précédé seulement d'un mot de remplissage (« ok, fin », « bon, fin ») vaut « fin » en premier mot ; un « fin » en milieu de phrase reste inerte, comme à l'écrit. Pièges : « enfin », « afin », « bon ben enfin » (tic de langage), « la fin du film » ne déclenchent rien.
- **Le double registre se SÉPARE par véhicule.** Le bloc 1 (la phrase claire) EST la réponse parlée, et c'est sa valeur. Le bloc 2 (touché, créé, amélioré, chemins, statut, forks) ne se lit jamais : il part côté machine (fichier de bilan, pavé, bus) et la voix dit où le trouver.
- **Clôture : la checklist en neuf points tourne côté machine.** Ni marqueur de moisson, ni sha, ni chemin ne se prononcent. La voix dit en une phrase « leçons gravées, bilan sur ton Bureau, suite prête » ; le solde passe par l'organe (commande de solde via le pont ou l'ouvrier), jamais un marqueur composé à la main.
- **Fork.** Un fork remonté en vocal se dit en une question à options courtes, nommables d'un mot ; s'il ne tient pas en une phrase, il n'est pas mûr.
- **Zéro autorisation.** Écrire le bilan, graver, pousser, solder : sans « je lance ? ».
- **Travail de fond.** La moisson et l'écriture du bilan technique partent à un ouvrier côté machine (`spawn-cli-autonome`), qui prouve les chemins sur le dépôt distant et notifie ; après expiration de l'outil d'attente seule la lecture reste, donc aucun « j'attends puis j'écris ».

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
