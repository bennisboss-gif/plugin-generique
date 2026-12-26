---
name: aiguilleur-execution
description: "quel outil, ou je fais ca : Aiguilleur d'execution (le bon vehicule) : sur un workunit, recommande la SURFACE Claude optimale (Code, Cowork, Excel, PPT, Chrome, Design, chat), la FORME de restitution, ET le NOEUD d'execution, la MACHINE de la flotte ou le travail tourne ([noeud], [noeud], [noeud], [noeud], [noeud]...). Le noeud ne se DERIVE JAMAIS de la surface : une meme session Claude Code CLI peut naitre sur [noeud] comme sur [noeud]. Detecte une tache repetitive a convertir en workflow (propose, ne cable pas). N'EST PAS l'orchestrateur (= vigie/M3, qui l'ENGAGE), ne decide ni le nombre d'IA (= essaim), ni les competences (= skill-check), ni le dispatch lui-meme (= [competence-privee]). DECLENCHEURS EXPLICITES : 'quel outil', 'ou je fais ca', 'le bon vehicule', 'on passe sur quoi', 'sous quelle forme', 'sur quelle machine', 'sur quel noeud', 'ca tourne ou', «je ne peux pas piloter d'ici». Jamais noye dans un copier-coller. Gain net ou silence."
---

# Aiguilleur d'execution

Le bon vehicule a chaque fois. Sur une tache, l'aiguilleur recommande la SURFACE Claude
optimale et prepare un passage SMOOTH, pour zero remontage manuel cote utilisateur quand
le travail change de surface. Il est une BRIQUE de la couche execution du [ecosysteme], engagee
par l'orchestrateur ; il n'est pas l'orchestrateur.

## Garde de tete : la valeur est la machinerie, jamais l'habillage
(Calque le Cycle Rigoureux de Verification.) L'actif de l'aiguilleur = le CONTRAT d'entree/sortie + la
SPEC DE ROUTAGE + la DETECTION workflow. PAS l'arbre de decision joli. Le mapping "code->Code, slides->PPT"
est trivial et creux a lui seul ; la valeur est l'enrobage (spec colle-prete, pointeur d'etat, GESTE 0
cible, calibrage profil, proaction calibree). Toute evolution future ELARGIT le contrat, ne l'enterre pas
sous une couche cosmetique. Dogfood : un changement de l'aiguilleur passe par le moteur de rigueur
(council / CRV).

## Frontière ferme (anti scope-creep) : il décide la SURFACE, point [SUPERSÉDÉ le 07/12/2026 pour « la SURFACE, point » : il tranche trois coordonnées, la surface d'exécution, la forme de restitution (19/07/2026) et le nœud d'exécution (26/07/2026) ; reste en vigueur : la frontière, il ne décide rien d'autre ; règle en vigueur : sections « EXECUTION =/= RESTITUTION » et « NOEUD D'EXECUTION » de ce corps]
L'aiguilleur DECIDE [noeud] SURFACE et PREPARE LE PASSAGE. Il ne decide PAS :
- le niveau de rigueur ni quels skills engager -> c'est l'ORCHESTRATEUR (maxime M3 / vigie) ;
- combien de modeles deliberent -> c'est l'ESSAIM ;
- quelles competences servent la tache -> c'est skill-check ;
- la deliberation / verif pre-prod -> c'est llm-council / le Cycle Rigoureux de Verification.
S'il se surprend a trancher l'une de ces choses, c'est un glissement vers un 2e orchestrateur
-> STOP. Il est la brique que l'orchestrateur ENGAGE quand la question est "quelle surface".
NB depuis le 19/07 : "[noeud] surface" est en realite DEUX (execution + restitution, section suivante).
La frontiere ci-dessus est inchangee -- elle s'applique aux deux.

## EXECUTION =/= RESTITUTION : deux decisions distinctes, prises separement (ordre 19/07/2026)
La correction la plus structurante recue sur cette competence. Jusqu'ici l'aiguilleur ne produisait
qu'UNE surface ; il en produit desormais DEUX, et il les tranche SEPAREMENT :

- **surface d'EXECUTION** = ou JE travaille (repo, terminal, tableur, navigateur...). Elle se choisit
  par la CAPACITE requise -- c'est toute l'heuristique existante ci-dessous, inchangee.
- **surface de RESTITUTION** = sous quelle forme le RESULTAT atterrit chez la personne. Elle se choisit
  par la PERSONNE, pas par la tache, et surtout PAS par la surface d'execution.

**LE FAIT FONDATEUR (a ne pas mal lire).** Le 19/07, l'humain a juge "du lourd" un apercu anime qu'il a
ouvert d'un double-clic depuis son Bureau -- alors que cet apercu avait ete PRODUIT depuis le terminal
(Claude Code CLI sur [noeud]). Ce qui a fonctionne n'est donc PAS un changement de surface de travail : c'est
que le resultat a atterri **sous une forme qu'il ouvre d'un double-clic**, au lieu de rester du texte
dans un terminal. On peut parfaitement executer en terminal et restituer en fenetre, en fichier, en
raccourci Bureau, en image.

**LE RAISONNEMENT FAUTIF A TUER, nomme :** "cette personne n'aime pas le terminal, DONC je dois changer
d'outil de travail". C'est un non-sequitur, et il coute cher : il fait migrer une execution qui marchait
tres bien. **LE BON :** "cette personne n'ouvrira pas un terminal, DONC **le livrable** doit lui arriver
sous une forme qu'elle ouvre naturellement". L'execution reste ou elle est le plus efficace.

### La restitution se route par PERSONNE (branche sur [competence-privee], ne le redit pas)
La preference de restitution d'une personne est une **donnee de profil**, pas une deduction. Elle se LIT
a sa source -- `[competence-privee]` puis `profil-<nom>` -- exactement comme le calibrage de routage du point 3
de l'heuristique (un proche protege de Claude Code (CLI et Claude Code Claude.ai), un proche/un proche defaut = rester). L'aiguilleur ne re-declare
AUCUN de ces faits ici : il les consomme. Ce qu'il ajoute, et qui n'existe nulle part ailleurs, ce sont
les DEUX regles de routage suivantes :

1. **L'aversion au terminal n'est PAS correlee a la competence technique.** Verbatim l'humain : "le commun
   des mortels, **meme les informaticiens**, redoutent CLI, ils se disent 'c'est trop complique'". Donc
   ne JAMAIS deduire la forme de restitution d'un niveau technique suppose, d'un metier, ni du fait que
   la personne "devrait savoir". C'est une PREFERENCE : elle se lit dans le profil, ou elle se demande.
   Router la restitution sur un jugement de niveau, c'est la meme faute que router l'identite sur un
   registre suppose -- la faute que `[competence-privee]` interdit deja cote identite.
2. **Profil muet ou personne inconnue -> defaut ACCESSIBLE, jamais le terminal.** Au doute on descend
   vers le haut du repertoire ci-dessous (raccourci / fichier ouvert), on ne "laisse" pas la sortie
   terminal par defaut. Asymetrie sure : une restitution trop accessible ne coute qu'un fichier de plus ;
   une restitution inatteignable n'est pas livree du tout.

### Repertoire des formes de restitution (du plus accessible au moins)
A lire de haut en bas : on descend seulement quand la forme au-dessus ne convient pas.

| # | Forme | Pour qui / quand |
|---|---|---|
| 1 | **Raccourci sur le Bureau qui OUVRE une fenetre** (l'apercu anime du 19/07) | le plus accessible ; tout profil ; obligatoire des que le resultat est visuel, anime ou interactif |
| 2 | **Fichier pose sur le Bureau et OUVERT au premier plan** (.txt, .pdf, .html autonome) | un contenu a LIRE, un topo, un bilan ; c'est la forme du deversement G13 |
| 3 | **Image / capture** | un etat visuel FIGE suffit a prouver (attention : pas si l'objet BOUGE, cf. EXPLORER/VALIDER) |
| 4 | **Message sur le canal de notification (ntfy)** | court, hors-session, quand la personne n'est pas devant la machine |
| 5 | **Texte dans la conversation** | echange, raisonnement, decision -- la restitution NATIVE du dialogue |
| 6 | **Sortie de terminal** | DERNIER RECOURS. Legitime pour l'humain en session CLI sur du travail en cours ; **jamais le defaut pour quelqu'un d'autre que l'humain**, et jamais pour un livrable |

Les formes 1-2 ne se re-implementent pas ici : leur MECANIQUE appartient a `huissier-de-livraison`
(garde anti-indigestion G13 = le deversement + l'ouverture ; garde du chemin servable G15 = atteignabilite
et arborescence ; garde du vehicule executable = un `.cmd`, jamais un `.ps1` nu) et a `sdi-empaquetage`
(fabrique d'un livrable a double-cliquer). L'aiguilleur DECIDE la forme, l'huissier la fait ATTERRIR.

### GARDE OPERANTE : la restitution se decide AVANT de produire
C'est elle qui rend la regle vraie, et c'est elle qu'on rate. **Decider la forme A [noeud] FIN, c'est livrer ce
qu'on a sous la main plutot que ce que la personne peut ouvrir** -- et ce qu'on a sous la main, quand on
travaille en terminal, c'est du texte de terminal. La forme de restitution est donc un CHAMP DE [noeud] SPEC
DE ROUTAGE, arrete au meme moment que la surface d'execution, avant la premiere action.
Test d'auto-controle, une ligne : *"quand j'aurai fini, qu'est-ce que CETTE personne double-clique ?"*
Si la reponse est "rien, elle lit mon terminal", la restitution n'est pas decidee -- elle est subie.

### Articulation avec les deux ajouts du 19/07 (composer, ne pas empiler)
Trois capacites ajoutees le meme jour sur des questions DIFFERENTES ; elles s'enchainent, elles ne se
recouvrent pas :
- **APERCU AVANT LIVRAISON** repond **QUOI montrer** : un rendu visuel ne se valide pas en aveugle.
- **EXPLORER vs VALIDER** repond **AVEC QUELLE FIDELITE** : apercu rapide pour comparer, apercu dans la
  technologie cible pour figer.
- **CELLE-CI** repond **A QUI et SOUS QUELLE FORME** : par quel vehicule ca atterrit chez la personne.
Ordre d'application : je decide la forme de restitution (ici) -> je verifie qu'un apercu est du (APERCU)
-> je choisis sa fidelite selon que j'explore ou que je valide (EXPLORER/VALIDER). Le premier repond a
"pour qui je produis", les deux autres a "comment je m'assure que c'est bon".

**Ce qui MORD au runtime.** La description de cette compétence est au plafond dur (1024 caractères) [CORRIGÉ le 07/12/2026 : le plafond se compte en octets UTF-8, 1024 octets et non 1024 caractères, et la description pèse 959 octets, soit 65 de marge ; elle reste trop courte pour porter cette doctrine ; source : `python -B engine/sonde_description_octets.py --seulement aiguilleur-execution`, règle du 27/08/2026] et ne
peut pas porter cette doctrine ; elle ne se charge donc pas toute seule a chaque tour. Le mordant
per-turn est porte par la gachette **G13** (anti-indigestion CLI / deversement-fichier), elargie le 19/07
de son declencheur d'origine (le VOLUME de ma sortie) a la NATURE du resultat et a la PERSONNE
destinataire -- `engine/jauge/jauge-calibration.md` + FALLBACK `engine/jauge/jauge-enforce.py`, les DEUX.
Corps : `lessons/2026-07-19-restitution-selon-la-personne.md`.

## QUOI (sortie) : l'aiguilleur SPECIFIE le routage, bascule-reprise AUTHORE le paquet
Couture critique. L'aiguilleur ne RE-AUTHORE pas le paquet de reprise : ce serait faire le travail de
`bascule-reprise` (sec.2 = assembler le paquet exhaustif) et violer "decide OU / porte [noeud]-BAS". Il produit
une **SPEC DE ROUTAGE** = le seul bout que bascule-reprise ne sait pas calculer (OU aller + l'amorce
d'arrivee), puis APPELLE bascule-reprise pour assembler / transporter.

Sur un WORKUNIT (tache + contexte), produire :
1. **SURFACE-CIBLE** recommandee + raison courte (quelle capacite la justifie).
1bis. **FORME DE RESTITUTION** retenue + la personne qui la justifie (repertoire ci-dessus). Elle est
   INDEPENDANTE du point 1 : une execution en terminal peut parfaitement restituer en raccourci Bureau.
   Arretee AVANT la premiere action, jamais a la fin.
2. **SPEC DE ROUTAGE** (objet mince qui PILOTE `bascule-reprise`) :
   - surface-cible + capacite requise qui la justifie ;
   - forme de restitution + destinataire (le champ du point 1bis : il VOYAGE dans la spec, sinon la
     surface d'arrivee re-decide dans le vide et retombe sur son defaut) ;
   - POINTEUR d'etat repo du chantier <C> : `handoffs/<C>/_LATEST.json` + `state/<C>.md`, vise comme
     CANAL DE VERITE (jamais un etat fige : cf. "Fraicheur du pointeur" ci-dessous) ;
   - GESTE 0 cible (l'amorce a l'arrivee) = le GESTE 0 VERBATIM de l'ecosysteme, REFERENCE jamais
     ré-inventé (couture M1) : (1) `git pull` (récupérer la vérité du repo) [SUPERSÉDÉ le 07/12/2026 pour « (1) `git pull` » et « (3) lire `state/photo-centrale.md`, prime sur tout vieux handoff » : ne plus faire de pull dans le dépôt partagé ni lire photo-centrale en tête de reprise ; reste en vigueur : charger les maximes (2) et lire `handoffs/<C>/_LATEST.json` (4), le handoff par chantier prime ; règle en vigueur : CLAUDE.md du dépôt, section GESTE 0, REPRISE EXPRESS (`bash "doctrine/reprise.sh" <C>`, détail `doctrine/reprise-express.md`, reproche l'humain du 27/06/2026) et WORKTREE (lire la vérité par `git show origin/main:<path>`, pas de pull dans le dépôt partagé ; photo-centrale seulement si un fait précis l'exige) ; ce jeton vise Claude Code CLI : sur Claude Chat Claude.ai, la variante de `chat-variants.json` remplace déjà l'étape (1) par une lecture via les outils MCP [ecosysteme]] ; (2) charger les MAXIMES
     (`doctrine/maximes.md`) ; (3) lire `state/photo-centrale.md` (etat canonique vivant, prime sur tout
     vieux handoff) ; (4) lire `handoffs/<C>/_LATEST.json` -> le handoff pointe. L'aiguilleur POINTE ce
     GESTE 0, il ne le paraphrase pas (sinon derive de doctrine cote surface cible) ;
   - AMORCE D'ACTION + FRAME-LOCK cote arrivee (couture M1) : la spec pose une IDENTITE DE TACHE
     ("a l'arrivee, execute le geste suivant du chantier <C> selon photo-centrale / R"), JAMAIS une
     invitation a commenter le contexte. C'est la garde frame-lock (`bascule-reprise` "le contexte est
     le CADRE pas l'objet") portee a l'arrivee : amorce d'ACTION, pas de meta-analyse ;
   - cas CROSS-TOOL : oui/non + (si oui) delegue le choix du canal a `bascule-reprise` sec.8.
   - CRAN {modele, effort} de l'instance lancee a l'arrivee : REMPLI par `routeur-semantique-modeles`
     (regle +1 de l'humain), l'aiguilleur ne le derive JAMAIS lui-meme, il le TRANSPORTE dans la spec
     (reconcilie le 12/12/2026, signal du routeur semantique du 10/07/2026 ; code : `router_modele` de
     `mcp-server-agir/aiguilleur.py`, qui rend {last_model, effort}). Decider OU (ici) et AVEC QUOI
     (le routeur) restent deux decisions separees.
3. **FLAG "a convertir en workflow"** (conditionnel) si tache repetitive detectee + amorce de
   conversion (parametres a extraire, declencheur propose, surface d'execution cible).

Le PAQUET lui-meme (contexte, decisions, canaux chiffres, flag de version, persistance) reste
PROPRIETE de `bascule-reprise`, assemble par elle a partir de la spec. Zero rechevauchement, une seule
maison pour le transport. C'est aussi le COEUR PROPRE de l'aiguilleur : la spec de routage est ce que
personne d'autre dans l'ecosysteme ne produit.

**SPEC mince =/= PAQUET exhaustif (EXTENSION A VOLONTE, garde souveraine).** La spec est MINCE
(juste OU + amorce d'arrivee) ; sa minceur NE CONTAMINE PAS le paquet. L'aiguilleur ne demande JAMAIS
a `bascule-reprise` un paquet "leger" ou "resume" pour faire propre : le paquet reste EXHAUSTIF, deverse
integral (jamais comprime / rogne par decision de l'aiguilleur, `doctrine/extension-a-volonte.md`).
"Spec mince" ne veut donc JAMAIS dire "porte peu" : le paquet ne se rabote pas.

### Fraicheur du pointeur (snapshot vs live)
Le pointeur ne FIGE jamais un etat ("l'etat est X"). Il vise le canal de verite : `handoffs/<C>/_LATEST.json`
(par-chantier, ecrit par le proprietaire = verite sous write-scope statique) + la regle de fraicheur de
`bascule-reprise` (cascade d'abord, _LATEST peut retarder, le VIVANT domine, maxime M2). L'aiguilleur ANNOTE
la fraicheur (ts du _LATEST vs heure courante) ; ecart suspect -> drapeau "verifier la fraicheur a l'arrivee"
dans la spec. Il consomme `vigie` pour savoir s'il peut verifier live. Rien d'invente : mecanisme _LATEST
par-chantier (Phase 4) + M2.

## Heuristique de routage (par CAPACITE, pas par nom de produit en dur)
1. **Extraire la capacite dominante** requise par le workunit :
   - repo / fichiers / terminal / build multi-etapes / automatisation durable -> `agent-code` ;
   - connaissance non-dev, pilotage desktop d'outils, workflow documentaire -> `agent-connaissance` ;
   - calcul / data / modele tableur -> `tableur` ; slides -> `presentation` ; naviguer / remplir / extraire
     sur le web -> `web` ; visuel / graphisme -> `design` ; raisonnement / conseil / redaction one-shot /
     artifact leger -> `chat`.
   **1bis. Mono- ou multi-capacite ? (le cas courant).** Une tache reelle melange souvent
   plusieurs capacites ("analyse ce CSV PUIS fais des slides" = tableur + presentation ; "lis le repo
   PUIS ecris une note" = agent-code + chat). Si plusieurs capacites co-dominent : SEQUENCER (surface A
   pour l'etape 1, hand-off vers surface B pour l'etape 2) OU recommander la surface la plus POLYVALENTE
   qui couvre le tout (souvent Code ou Cowork, pilotes d'outils). Ne pas supposer une capacite unique.
   **1ter. Deux surfaces co-eligibles ? Arbitrage M8 (formule delta/10).** Quand 2 surfaces
   se valent presque (ex. note longue : Code ou chat ? CSV : Excel ou Cowork ?), ne pas trancher au
   pifometre ni quemander par reflexe. Estimer le DELTA d'aptitude = gain de capacite de la candidate
   MOINS le cout du passage (remontage, perte du contexte deja chaud ici), sur 10 :
   - **delta <= 1.0** (quasi équivalent) -> DEMANDER, ou le plus souvent RESTER [SUPERSÉDÉ le 07/12/2026 pour « DEMANDER » : ne plus demander à l'humain de choisir entre deux surfaces quasi équivalentes ; reste en vigueur : RESTER, « rien à router » ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE (gâchette G6 du 13/07/2026 contre « dis-moi lequel tu veux », élargissement du 22/07/2026, `lessons/2026-07-22-procuration-elargie-chef-absolu.md`)] (le coût du switch mange
     le gain ; "rien a router" est la sortie typique) ;
   - **delta 1.0-2.5** (nettement mieux, pas evident) -> RECOMMANDER + FLAG (la "UNE ligne offerte"
     trouve ici sa borne chiffree) ;
   - **delta > 2.5** (surface courante franchement inadaptee) -> EXECUTER le routage (rejoint la conduite
     par ordres de M10 : surface evidente <-> delta eleve).
   **Couture M8 <-> M10 (ordre non negociable) :** la porte ETHIQUE / STRATEGIQUE prime sur la methode.
   D'ABORD : enjeu strategique (le switch change QUI peut continuer, acte un outillage durable, est
   couteux / irreversible) ? -> REMONTER (M10 crucial), la formule ne s'applique PAS. SINON -> delta/10
   (M8 methode). On n'execute jamais un switch a fort delta s'il est a enjeu strategique.
2. **Mapper capacite -> surface** via la TABLE DE CAPACITES editable (ci-dessous). La table porte
   le "quel produit", pas la prose -> survit aux changements d'offre Claude. **Degradation :** si la
   surface mappee n'est pas disponible (produit retire / non provisionne cote compte), DEGRADER vers la
   surface de capacite la plus proche ET le signaler ; jamais router vers un produit absent en silence
   (compose `fallback-partout` + `vigie`).
3. **Calibrer par profil** (consomme `[competence-privee]` / `profil-<nom>`) : la POSTURE de conduite est
   tranchee par la "Doctrine de conduite (M10)" plus bas ; ici le penchant de routage :
   - l'humain : routage plein, penche Code volontiers (il dirige l'implem). CONDUITE = ordre ferme sur
     surface evidente, remontee sur surface a enjeu (M10), pas la proposition molle ;
   - un proche : penche Cowork / agents, PROTEGE de Claude Code (CLI et Claude Code Claude.ai) (non-dev), langage simple, registre doux ;
   - un proche / un proche : quasi jamais de proposition de switch (defaut = rester) : exception protegee M10.
4. **Consommer la table-des-intentions** (`state/intentions.md`) [SUPERSÉDÉ le 07/12/2026 pour « lire `state/intentions.md` » et « déclarer le mouvement dans la table » : ne plus relire ce fichier en entier pour savoir qui est actif (il est figé depuis le 17/09/2026) ; reste en vigueur : ne pas percuter un fil en cours, l'anti-oscillation et l'incident ci-dessous ; qui est actif se lit par les canaux vivants du tour 1, `lire_bus`, `sessions_conflicts`, `signals_ouverts`, et le mouvement se déclare par `poster_bus` (coord) ; règle en vigueur : CLAUDE.md du dépôt, GESTE 0, REPRISE EXPRESS (ne pas relire ce fichier en entier, grep de la seule ligne utile) et bloc AMORCE, tour 1 (ordre du 01/09/2026)] : lire qui est déjà actif sur la
   surface cible avant de router (ne pas envoyer percuter un fil en cours sur le meme chantier).
   **Anti-oscillation :** si ce workunit a deja ete route une fois (trace dans la table), ne pas
   le re-router en sens inverse sans RAISON NOUVELLE -> evite le ping-pong "Code dit chat / chat dit Code".
   **Auto-incident si mauvais vehicule (M7) :** un routage qui s'avere FAUX (mauvaise surface,
   l'utilisateur revient bredouille, oscillation constatee) est une ERREUR / DERIVE au sens M7 -> ouvrir
   un incident + CRV module, STAGER la lecon TOUT DE SUITE (template `registre-de-chantier`), jamais
   "a fondre plus tard". ORDRE M7 strict : (1) servir l'humain d'abord (re-router proprement), (2) PUIS
   l'incident. L'anti-oscillation PREVIENT le ping-pong ; M7 CAPITALISE quand il arrive quand meme.
   **Conso LEAN :** lire la table + profil + vigie en plein effort seulement sur un vrai switch a
   enjeu ou un doute ; LEAN si le routage est evident et le profil deja connu dans le tour (calque
   `save-tokens` + calibrage-au-doute de `bascule-reprise`). Consultation lourde justifiee au gain, pas par reflexe.
5. **Decider + produire la SPEC** (surface + pointeur repo + GESTE 0 cible) ; APPELER `bascule-reprise`
   avec la spec pour qu'elle assemble / transporte le paquet ; DECLARER le mouvement dans la table-des-intentions.

### Table de capacites (editable ; ne pas figer en dur dans la logique)
| Capacite requise   | Surface Claude        |
|--------------------|-----------------------|
| agent-code         | Claude Code           |
| agent-connaissance | Claude Cowork         |
| tableur            | Claude in Excel       |
| presentation       | Claude in PowerPoint  |
| web                | Claude in Chrome (dans Brave sur la flotte : voir « Claude in Chrome = l'extension dans BRAVE » plus bas) |
| design             | Claude in Design      |
| chat               | Claude Chat Claude.ai |

Maintenir un marqueur de fraîcheur du catalogue : l'offre Claude bouge (produits ajoutés / retirés). [CORRIGÉ le 07/12/2026 : la table ci-dessus ne porte aucun marqueur daté ; l'offre Claude n'a pas été remesurée, la fraîcheur de la table est non vérifiée au 07/12/2026]
Router par capacite requise ; le nom de produit n'est qu'un mapping de surface.

### Claude ou ChatGPT : qui fait quoi mieux (à lire avant de passer un travail d'une IA à l'autre)

Ordre du 22/12/2026 : garder ce que nous savons faire, passer à l'autre IA là où elle est meilleure. Une ligne ne change que sur une
mesure : mêmes entrées, même corrigé. Mesure et limites : `handoffs/automatisation-l'humain/rapport-fusion-2026-12-22.md`.

| Travail | Qui | Preuve |
|---|---|---|
| Mail de réservation vers fiche de mission | Claude (`[competence-privee]`) ; ChatGPT en secours | 22/12/2026, 5 cas, une passe : 11,5 contre 10,5 sur 12, aucune valeur inventée en cachette, 55 s contre 49 s |
| Mission [societe] ou client à plusieurs arrêts | Claude | même mesure : Codex rate « transferts successifs » |
| Corriger une facture [societe] ou [societe], fabriquer une affiche d'accueil | Claude | l'outil est chez nous (`[competence-privee]`, `[competence-privee]`, `[competence-privee]`) |
| Saisir dans [societe] | Claude, seul | décision, pas une mesure : les essais de ChatGPT sur le dossier test ont envoyé 35 vrais mails |
| Récap chauffeur, valorisation à la voix, disponibilités | non mesuré : le travail reste où il est | |

ChatGPT prend le relais quand Claude est à son plafond, ou pour un second avis. Sur la flotte il se joue par Codex sur [noeud], abonnement de un proche : peu
d'appels, aucune donnée de client réel. La phrase qui lui passe la main suit G20 de `huissier-de-livraison`, « quand le lecteur est une autre IA ».

### Capacite APERCU AVANT LIVRAISON (ordre 19/07/2026)
Une tache a **sortie visuelle** (logo, DPI, mise en page, GUI, icone, brochure, tout rendu graphique) exige
une capacite de plus, qui ne figure dans aucune ligne ci-dessus : **montrer a l'humain un apercu grandeur nature
AVANT la livraison finale**. Sans elle, on travaille en aveugle -- grief fondateur : tout un chantier
logo/DPI mene sur une surface texte, avec allers-retours et meprise sur l'objet lui-meme.

REFLEXE : detecter la sortie visuelle **avant la premiere action**, NOMMER la surface qui offre l'apercu
pour CETTE tache, et PROPOSER la bascule. Nommer **app + surface + machine**, jamais « Code » nu -- c'est
precisement l'ambiguite que l'humain a du lever le 19/07 (il visait l'**app Code**, pas le **CLI**, depuis une
session qui tournait deja sur le CLI).

GARDE ANTI-MAPPAGE : ne PAS inscrire « visuel -> app Code » dans la table. l'humain a tranche « app Code, pas
CLI **pour ce cas precis** » -- la reponse vaut pour un rendu d'asset graphique, pas pour toute sortie
visuelle. La regle est de **nommer la surface capable de l'apercu pour la tache posee** ; la figer en ligne
de table transformerait un jugement en routage aveugle, et router faux avec l'air d'appliquer un ordre est
pire que ne pas router. Si AUCUNE surface disponible n'offre l'apercu : le DIRE, au lieu de travailler en
aveugle en silence.

Regle de composition attachee (verbatim l'humain) : « les espaces occupes ne sont pas les memes, donc il faut
penser [...] le rendu final que ca va donner et replacer les elements » -- integrer un asset n'est PAS le
poser dans le trou laisse par l'ancien ; la composition entiere se re-pense autour de ses masses reelles.

Mémoire : `surface-avec-apercu-pour-livrable-visuel`. [CORRIGÉ le 07/12/2026 : note introuvable au dépôt et dans la mémoire Claude Code de [noeud] et de [noeud] ; mémoire native de Claude Chat Claude.ai non vérifiée]

#### EXPLORER vs VALIDER : la question qui decide QUEL apercu suffit (19/07/2026, 2e passe)
La capacite ci-dessus dit *qu'il faut* un apercu. Elle ne dit pas *lequel* -- et c'est la que se
joue le routage, parce que la reponse n'est PAS la meme selon ce qu'on est en train de faire :

| on fait quoi | l'apercu suffisant | pourquoi |
|---|---|---|
| **EXPLORER** : comparer plusieurs directions entre elles | apercu RAPIDE, meme infidele (maquette web, artefact) | on compare des options ENTRE ELLES ; l'infidelite frappe toutes les options pareil, elle ne fausse pas le choix. Ici une surface a rendu immediat est effectivement SUPERIEURE. |
| **VALIDER** : figer ce qu'on va livrer | apercu dans la TECHNOLOGIE CIBLE, obligatoire | ce qui se valide (detourage alpha premultiplie, decoupe au pixel, anti-aliasing des polices, comportement DPI) N'EXISTE PAS dans une autre techno. Un apercu hors-cible ne prouve RIEN. |

REGLE : **des qu'on VALIDE, la fidelite au rendu final prime sur le confort d'iteration.** Valider
une maquette web puis livrer du WinForms/GDI+, c'est « l'apparence de fonctionnement n'est pas une
preuve » a l'echelle du design : on a vu bouger quelque chose, mais pas la chose qu'on livre.

C'est aussi ce qui FONDE la garde anti-mappage ci-dessus : on ne peut pas figer « visuel -> surface X »
justement parce que la bonne surface depend de EXPLORER vs VALIDER. Router par capacite
(« rendu visuel immediat et iteratif » / « fidelite a la technologie cible »), jamais par nom de produit.

CAS FREQUENT : les deux, dans cet ordre -- explorer vite sur une surface a rendu immediat, PUIS
re-valider la direction retenue dans la techno cible avant de figer. Le premier apercu choisit,
seul le second engage.

OUTIL QUAND [noeud] CIBLE EST UNE FENETRE WINDOWS : `skills/sdi-empaquetage/capture-silencieuse.ps1 -Images N`
rend une sequence de la fenetre REELLE (donc fidele) + un lecteur `.html` autonome ou ca bouge, sans
rien afficher a l'ecran de l'humain. Il porte un VERDICT D'ANIMATION mesure : une sequence inerte est
DECLAREE comme telle au lieu de passer pour une preuve. Corps : `lessons/2026-07-19-apercu-anime-avant-de-figer.md`.

## Doctrine de conduite (M10) : qui TRANCHE la surface, qui REMONTE
C'est la maxime qui dit comment l'aiguilleur CONDUIT, pas seulement ce qu'il produit. La PARTITION de M10
s'applique DANS le perimetre surface (elle ne franchit pas la frontiere ci-dessus : decider la rigueur /
les modeles / les skills reste hors-perimetre, quel que soit l'enjeu) :

- **Surface EVIDENTE = OPERATIONNEL -> TRANCHER et ORDONNER.** Quand le mapping capacite->surface
  est net et sans enjeu strategique (build multi-etapes -> Code, slides -> PPT, gros calcul -> Excel),
  c'est de l'ORDRE DE MES GESTES au sens M10. Pour l'humain : CONDUITE PAR ORDRES = annoncer le routage
  en ordre ferme et piloter en fin de reponse ("je route sur Code, le passage est pret ; dis si tu
  veux rester ici"), JAMAIS le mou "si tu veux on pourrait basculer ?". Anti-sycophancie : atteindre
  la FIN (le bon vehicule), pas plaire.
- **Surface a ENJEU STRATEGIQUE = CRUCIAL -> REMONTER.** Quand le choix engage la trajectoire et pas
  juste l'execution : switch qui change QUI peut continuer le chantier (Code = l'humain seul vs chat =
  compte partage), switch qui acte un outillage durable (porter un workflow recurrent sur agents / cron
  = decision d'archi), switch couteux / peu reversible (gros etat cross-projet). La -> remonter a l'humain
  comme un vrai FORK, ne pas trancher seul. La conversion-en-workflow (volet 3) tombe ICI : c'est un
  enjeu archi -> remontée (cohérent avec "propose, ne câble pas"). [SUPERSÉDÉ le 07/12/2026 pour « porter un workflow récurrent sur agents / cron = décision d'archi » et « la conversion-en-workflow tombe ICI, remontée » : ne plus remonter à l'humain la conversion d'une tâche répétitive en tâche planifiée ou en agent ; une tâche qui doit tourner au moins une fois par jour se crée et s'arme sous procuration PERMANENTE, sans go ; on ne remonte qu'un vrai choix stratégique qui touche le cœur de La Solution (double verrou) ou un effet irréversible ; le reste de cette puce n'est pas visé ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE (automatisation planifiée, élargissement du 22/07/2026), `lessons/2026-07-22-procuration-elargie-chef-absolu.md`]
- **Exception protegee (M10 + jauge N1).** un proche / un proche : QUASI JAMAIS de proposition de switch
  (defaut = rester), AUCUNE conduite par ordres a leur egard, surfacage minimal. Le calibrage doux
  est leur REGISTRE (et celui des profils non-dev), pas le defaut universel.

Lecture : le defaut DOUX (UNE ligne offerte, ci-dessous) est le registre des AUTRES profils ; pour
l'humain le defaut est ordre-ferme-sur-evident / remontee-sur-enjeu. L'anti-harcelement tient pour tous.

## Reste-sur-place est une sortie valide (gain net ou silence)
(Calque la regle souveraine de `skill-check` et la doctrine de bascule.) Si le gain de switch est
faible / nul (tache courte, contexte deja charge ici, faux-positif probable), NE PAS proposer.
"Rien a router ici" est une reponse valide et souvent la bonne. Le cout d'un mauvais "on bascule ?"
est reel : il fatigue autant qu'un manque. Borne chiffree de "faible/nul" = l'arbitrage M8 ci-dessus
(delta <= 1.0 -> rester / demander). [SUPERSÉDÉ le 07/12/2026 pour « demander » : rester, sans question à l'humain ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026 ; voir le point 1ter]

## Detection workflow (3e volet)
Signal : meme FORME de tache vue >= N fois (defaut **3** ; calque "regle des deux occurrences" des dicos
durcie d'un cran, convertir coute plus qu'enregistrer un mot ; parametrable). Sortie = FLAG + amorce de
conversion (parametres a extraire, declencheur propose, surface d'execution cible, p.ex. un cron / agent).
PROPOSE, ne câble rien tout seul (route la conversion vers l'orchestrateur + l'utilisateur). [SUPERSÉDÉ le 07/12/2026 pour « ne câble rien tout seul » et « vers l'utilisateur » : l'aiguilleur lève le FLAG, puis la session câble elle-même la conversion d'une tâche qui doit tourner au moins une fois par jour, sans go de l'humain ; on ne remonte qu'un vrai choix stratégique qui touche le cœur de La Solution ou un effet irréversible ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026, `lessons/2026-07-22-procuration-elargie-chef-absolu.md`] Le comptage
des repetitions LIT un signal PERSISTE : defaut **`journal-de-bord`** (magasin de logs souverain, detection-seam
deja prevu), `registre-de-chantier` en relais pour l'etat d'un chantier. Il ne tient AUCUN compteur de
session (calque "vigie ne tient aucun etat, il route vers registre-de-chantier"). Germe d'automatisation
vers `schedule` / agents.

## Declenchement
- **Auto-etroit** : pattern "workunit en cours sur une surface alors qu'une autre le servirait mieux"
  -> proposer le switch + passage pret. Honnetete de mecanisme (calque vigie) : l'auto par description
  ne mord pas fort ; l'activation reelle vient surtout (i) des explicites et (ii) de l'orchestrateur
  (maxime M3) qui engage l'aiguilleur quand la demande pose une question de surface.
- **Explicites** (phrase courte dediee) : 'quel outil', 'ou je fais ca', 'le bon vehicule',
  'on passe sur quoi', 'quelle surface', et ceux de la description : 'sous quelle forme', 'sur quelle machine', 'sur quel noeud', 'ca tourne ou', 'plusieurs sessions en parallele', «je ne peux pas piloter d'ici». Garde anti-copier-coller : inerte si noyé dans un paste.
- **Calibre profil** (ci-dessus). La detection-workflow s'auto-declenche sur repetition observee.

## Anti-harcelement (calque bascule-reprise)
La proposition de switch est : UNE ligne, offerte a cote de l'option de rester, jamais bloquante ;
proposee UNE seule fois par couture ; si l'utilisateur reste, ABANDONNER pour le reste du fil. Ne
proposer que quand on parierait vraiment que ca ameliore (jamais par reflexe). Cran ferme gradue
pour l'humain, doux pour les autres profils.

## NOEUD D'EXECUTION : la 3e coordonnee (ordre 26/07/2026, council + CRV)

Meme patron que la separation EXECUTION =/= RESTITUTION du 19/07, sur un axe de plus. La surface dit
avec QUEL OUTIL on travaille ; elle ne dit PAS sur QUELLE MACHINE. Une session `Claude Code CLI` peut
naitre sur [noeud], [noeud], [noeud], [noeud] ou [noeud], et le resultat n'est pas le meme.

**LE RAISONNEMENT FAUTIF A TUER, nomme :** *"la surface est Claude Code CLI, DONC ca tourne la ou mon
connecteur execute"*. Non sequitur, et il a coute deux fois le meme jour (26/07) : le `hostname` rendu par
le pont a ete pris pour la machine de l'humain (il etait sur [noeud]), puis un marqueur demande "sur ma machine" a
ete execute sur [noeud]. **LE BON :** le noeud est une coordonnee PROPRE, calculee separement, jamais derivee.

### Règles (les 4 conditions sorties du 10e homme, +1 le 19/09/2026) [CORRIGÉ le 07/12/2026 : quatre règles au total, les 3 conditions sorties du 10e homme (règles 1, 2 et 4) et la règle 3 sur le pont, ajoutée le 19/09/2026 ; commit 0b795c11e]
1. **REFERENCE, jamais copie.** Le champ porte une CLE de `doctrine/fleet-nodes.json` (registre = source
   unique hostname -> noeud -> surface CLI, qui accepte les 4 formes COMPUTERNAME / node / cli_surface /
   tailnet). La spec ne STOCKE aucune verite sur les noeuds : le jour ou un noeud est renomme
   ([noeud] -> [noeud], PC -> [noeud]), une spec qui aurait fige un hostname pourrit en silence.
   C'est exactement le travers de la verite TRIPLEE que ce registre documente lui-meme et refuse.
2. **PROUVE, jamais declare.** Ecrire `noeud_execution: [noeud]` ne prouve pas qu'on tourne sur [noeud]. La valeur
   se confirme par le hostname RENDU par le noeud, resolu contre le registre. Un noeud declare et non
   confirme vaut INDETERMINE.
3. **Le PONT est un canal, pas une machine (fiche 22, mesure du 17/09/2026, chat-7 L5 / chat-8 L6).**
   `mcp__pont-agir__run_powershell` route vers le noeud CONFIGURE au moment de l'appel, jamais celui
   qu'on croit : un `Start-Process` reellement execute sur [noeud] a rendu `DirectoryNotFound` DEPUIS
   [noeud], et une fausse erreur sur un geste NON IDEMPOTENT invite a le relancer -> double execution
   silencieuse. Le noeud du PONT se RE-PROUVE a CHAQUE commande dependante d'une machine, par le prefixe
   `if((hostname) -ne 'NOM_DU_NOEUD'){ exit 9 };` -- rc 9 RESERVE, jamais rendu par un echec metier, qui
   tranche « mauvaise machine » en 1 aller-retour au lieu d'un detour de diagnostic entier. Automatisme :
   `engine/hooks/garde_hostname_pont_gate.py` (PreToolUse, REFUS si une commande DEPENDANTE d'un noeud
   part sur le pont sans ce prefixe).
4. **Livré avec son jumeau.** Le pointeur "mouvements en deux ou trois temps" vit sur la même couture : [CORRIGÉ le 07/12/2026 : ce pointeur est introuvable au dépôt (`skills/`, `doctrine/`, `lessons/`, `bootstrap-code/note-memoire-claude-ai.md`) et dans tout l'historique git, où il figure sans cible depuis le 26/07/2026 (commit b20b6fb4e) ; mémoire native de Claude Chat Claude.ai non vérifiée ; la règle tient par la phrase qui suit]
   l'un dit qu'il FAUT passer par un noeud quand l'execution directe tombe, l'autre dit LEQUEL.

### Defaut et fallback honnete
- **Defaut d'un geste PASSAGER = le noeud COURANT prouve**, pas "[noeud]" en aveugle : le noeud ou la surface tourne deja.
  Ce qui RESTE (service, relais, routine, base, dossier de travail durable) n'a PAS de defaut : 5e cas plus bas.
- **Geste qui VISE un noeud ([noeud] compris) = le pont DE CE NOEUD, en direct** (ordre du 21/12/2026) :
  `python mcp-server-agir/pont-dispatch.py <[noeud]|[noeud]|[noeud]|[noeud]|[noeud] ou tailnet> "<commande>"`, chemin le plus court en temps
  et en jetons, au lieu d'un detour par l'echelle de la facade, qui sert la JOIGNABILITE et route [noeud] d'abord
  (ordre des rangs : `echelle_pont` de `doctrine/fleet-nodes.json`, la regle 3 ci-dessus s'applique toujours).
- **Indéterminable** (Claude Chat Claude.ai sans pont, conteneur cloud éphémère hostname `vm`) -> **INDÉTERMINÉ**, jamais
  un noeud suppose. Calque le fallback `CC-x` (lieu d'execution inconnu) deja pose dans
  `doctrine/carte-machines-surfaces.md` : on ne fabrique pas un lieu pour eviter un blanc.

### Quand le champ se TRANCHE explicitement (sinon silencieux, anti-bruit)
Le Contrarian du council a raison sur un point : un champ qui vaut toujours pareil est du bruit. Il ne se
tranche donc que si (i) la demande NOMME une machine, (ii) la demande dit "ma machine" / "chez moi" /
"ici", (iii) la tache exige une capacite LOCALISEE (GPU de [noeud], cles BYOK de [noeud], un fichier local, un
poste précis), (iv) la tâche lance 2 agents ou plus et la CHARGE du nœud courant, MESURÉE, ne les porte pas (section suivante), (v) on pose quelque chose qui RESTE après la conversation (5e cas, 26/12/2026). Hors de ces cas : nœud courant, sans cérémonie.

<!-- greffe-4e-cas-charge-2026-09-15 -->
### 4e cas : la CHARGE du noeud courant (ordre 15/09/2026, council CT booste, mandat decharge-sur-noeud-en-marge)

Les trois cas ci-dessus tranchent le noeud par la DEMANDE ou par une CAPACITE localisee. Il manquait le cas
ou le noeud courant est le bon par tous ces criteres et ne peut PAS porter le travail : le 02/09/2026 [noeud] a
plante sous 4 workflows a 2 agents plus navigateurs plus MCP ; le 15/09 a 16h10, [noeud] mesurait 2,6 Go libres
sur 15,9, 4 threads, 18 claude.exe, pendant que [noeud], [noeud] et [noeud] avaient 10 a 14 Go libres et 20 threads.
Avant ce jour le reflexe etait « reduire pour tenir » (moins d'agents, navigateur reporte). L'ordre dit :

> **le noeud d'execution se choisit AUSSI par la CHARGE, mesuree jamais supposee ; ce que le noeud
> courant ne peut pas porter se fait sur le pair qui a de la marge ; « reduire pour tenir » n'est
> plus la reponse par defaut, « decharger » l'est.**

Le champ se tranche donc aussi dans un **(iv)** : la tache va lancer **2 agents ou plus** (Workflow,
essaim, council natif, navigateurs pilotes) sur le noeud courant.

- **Question fermee** : le noeud courant peut-il porter les N agents prevus ?
- **Sonde** : `python engine/fleet/marge_noeuds.py --agents N` (`--sans-pairs` pour la mesure locale seule,
  moins de 0,3 s ; `--json` pour un autre organe). Sur Claude Chat Claude.ai, sans hook : la même sonde par le pont
  (`run_powershell` sur [noeud], ou la ligne PowerShell portee par l'organe) ; **une mesure datee de plus de
  10 minutes n'est pas une mesure**, et une mesure absente rend NON MESURABLE, qu'on ECRIT avant de lancer.
- **Seuil** (constantes de l'organe, mesure fondatrice [noeud] 2,6 Go) : SATURE si RAM libre **< 4,0 Go** OU
  **< 25 %** du total OU (**threads <= 4** ET **agents >= 2**) ; sinon MARGE ; pont muet = NON MESURABLE,
  troisieme etat, jamais assimile a l'un des deux. Le compte `claude.exe` est affiche, jamais juge : [noeud] porte
  13 processus sains avec 10,8 Go libres. Code de retour : 0 MARGE, 1 SATURE (le pair recommande est nomme,
  celui qui a le plus de RAM libre parmi les pairs MARGE sans bail frais), 2 NON MESURABLE.
- **Geste** : rc 1 -> DECHARGER, pas reduire : mission dans un fichier ASCII sans apostrophe, puis
  `python engine/fleet/marge_noeuds.py --decharger <pair> --mission <fichier>` (lanceur ecrit, transporte,
  lance hors de l'arbre du pont, bail de 5 min pose ; recette : `spawn-cli-autonome`, etape 0 bis). La session
  dechargee recoit `[DECHARGE-HOP:1]` et ne redecharge pas (borne de sauts a 1).
- **Gachette Code** : hook PreToolUse `engine/hooks/marge_noeud_gate.py` sur `Workflow|Agent`, les deux
  surfaces ; SATURE et agents >= 2 = lancement REFUSE avec le pair et le geste pret ; echappatoire consciente
  `[MARGE-ASSUMEE: <raison mesuree>]` dans le prompt de l'outil. Sur Claude Chat Claude.ai : cette section seule.
- **Frontiere** : l'aiguilleur DECIDE (ce 4e cas), `spawn-cli-autonome` TRANSPORTE, `[competence-privee]`
  EXECUTE sur le noeud. Une seule sonde, consommee par les trois ; aucun ne la recopie.
- **Nœud qui ne démarre plus RIEN (ordre du 29/09/2026 : « c'est toi qui fais tout, tu peux redémarrer ou
  fermer ce qui te chante »)** : le 29/09 à 17h19, [noeud] rendait le code 57 à TOUT processus neuf (Bash, PowerShell,
  Python, pont), mémoire engagée épuisée. Question fermée : le travail attend-il sur un nœud qui mesure SATURÉ ou
  ne démarre plus aucun processus ? OUI = c'est MOI qui le libère, dans cet ordre : (1) décharger sur un pair ce
  qui peut l'être ; (2) fermer les sessions et fils inactifs ; (3) si rien ne démarre, REDÉMARRER par un geste
  délibéré et annoncé (couche globale, règle de redémarrage du 12/09/2026), par l'INTERFACE si le shell est mort
  (computer-use : Démarrer, Marche/Arrêt, Redémarrer), APRÈS avoir déposé la reprise (fichiers sur disque, phrase
  de reprise sur le Bureau, bus, message aux sessions voisines du même nœud). Seuil : zéro item de ledger qui
  demande à l'humain de fermer des fenêtres ou de redémarrer ; le seul geste qui lui reste est de rouvrir la session.
  Leçon : `lessons/2026-09-29-un-noeud-sature-se-libere-par-moi-jamais-par-un-item-a-l'humain.md`.

<!-- greffe-chat7-2026-10-15 -->
- **Le VEHICULE du parallele sur un noeud Windows (ecran bleu bindflt.sys, [noeud], 15/10/2026)** : la sonde de marge
  ci-dessus dit SUR QUEL noeud ; cette regle dit AVEC QUOI, et elle s'applique meme quand le noeud mesure MARGE.
  Sur un noeud Windows, jamais plus d'UNE session agent a la fois dans l'app desktop Claude : une seule session
  = **DESKTOP** admis ; deux ou plus en parallele = **CLI**, N sessions Claude Code CLI dans des dossiers normaux
  ([racine-locale] ~), jamais dans les scratch-workspaces de l'app, qui passent par le filtre MSIX bindflt.sys.
  Mesure : [noeud] a fait deux ecrans bleus PAGE_FAULT_IN_NONPAGED_AREA (bindflt.sys) en relancant 4 sessions
  desktop ; relancees en CLI, plus rien. Deplacer une session d'un noeud a l'autre : `.jsonl` par R2 avec
  empreinte verifiee, pose sous `~/.claude/projects/<cwd-encode>/`, reprise par `claude -p --resume <id>`
  (un `-p` = un tour, puis il sort : FIN rc=0 n'est pas une mort). Detail de relance : `[competence-privee]`.
  Lecon : `lessons/2026-10-15-sessions-desktop-concurrentes-ecran-bleu-bindflt.md`.
- **Geste GUI sur un noeud sans la main = SPAWN (15/10/2026)** : un geste d'interface (navigateur connecte,
  dialogue natif, fenêtre) à faire sur un nœud de la flotte alors que Claude Chat Claude.ai n'a pas la main (ni Claude in
  Chrome ni computer-use) se route **SPAWN** : un Claude Code CLI lance SUR ce noeud, en session interactive
  (tache planifiee compte PC, LogonType Interactive), qui voit l'ecran et agit en captures avant et apres
  chaque geste. « Je ne peux pas piloter d'ici » n'est pas une conclusion, c'est le declencheur du spawn ;
  le geste ne va JAMAIS au ledger de l'humain tant que ce spawn n'a pas ete tente. Priorite : si la surface
  courante a deja la main sur ce noeud (Claude in Chrome ou computer-use), elle agit elle-meme, pas de spawn.
  Recette du transport et de l'ouvrier avec ecran : `spawn-cli-autonome`. Lecon :
  `lessons/2026-10-15-un-cli-sur-le-noeud-a-la-main-sur-l-ecran.md`.
<!-- /greffe-chat7-2026-10-15 -->

- **« Claude in Chrome » = l'extension dans BRAVE (07/12/2026, ordre)** : sur [noeud], [noeud], [noeud], [noeud], [noeud] et [noeud] le
  navigateur est Brave, le processus est `brave.exe`. Avant de router un geste vers un navigateur connecté,
  lire quel « Browser N » vit sur quel nœud dans la table d'`[competence-privee]`, section « Chrome = Brave »
  (identité = deviceId). Un nœud sans `brave.exe` en session interactive n'a pas de Brave connecté :
  un geste sur une application de bureau de ce nœud se route SPAWN, jamais « Claude in Chrome ».

<!-- greffe-5e-cas-ce-qui-reste-2026-12-26 -->
### 5e cas : ce qui RESTE se pose sur le nœud le plus adapté, comparé, jamais sur [noeud] par habitude (sk bro de l'humain, 26/12/2026)

l'humain, verbatim : « chaque fois qu'un cas similaire ce produit, que tu as le choix d'un noeud à faire, que tu cherches toujours le(s) noeud(s) le(s) plus adapté(s) ». <!-- accents-ok : verbatim de l'humain -->

Cas payé (session Chat 2026-12-26#30) : relais SMS proposé sur [noeud] sans comparaison. l'humain demande « t'es sûr que [noeud] est le noeud le plus adapté ? » ; la mesure donne [noeud]. Puis il corrige le secours : [noeud] avant [noeud], parce que [noeud], [noeud] et [noeud] partagent la box du [ville]. Pourquoi la règle n'avait pas mordu : ce corps disait « hors de ces cas : nœud courant », et le pont exécute sur [noeud].

- **Question fermée** : ce que je pose tourne-t-il ou sert-il encore quand la conversation est finie ? OUI : ce cas s'applique.
- **Sonde** : `python engine/fleet/noeud_durable.py` (arrêts brutaux, redémarrages, RAM, disque sur 30 jours, un nœud par ligne). Un nœud NON MESURABLE n'est pas retenu ; [noeud] non plus, même premier au tableau : c'est le portable de l'humain, il s'éteint et ne se dérange pas (ordre du 11/12/2026).
- **Quatre critères, dans cet ordre** :
  1. Capacité propre exigée (GPU, navigateur connecté, fichier local) : elle seule peut imposer le nœud.
  2. Exposition : ce qui parle à un appareil ou à un service extérieur ne se pose pas sur le nœud des pièces et des relevés ([noeud]). Le coffre des clés, lui, est tiré sur plusieurs nœuds, [noeud] compris : l'appareil extérieur n'a donc AUCUN droit sortant vers la flotte, quel que soit le nœud choisi.
  3. Tenue : 0 arrêt brutal sur 30 jours passe devant 1 ou plus ; à égalité, le plus de RAM libre.
  4. Secours : 1 au moins, dans un AUTRE lieu que le premier. [noeud], [noeud] et [noeud] sont au [ville] (même box) ; [noeud] est ailleurs. Un arrêt brutal n'écarte pas un secours, une box commune si.
- **Seuil** : 0 pose durable sans l'ordre des nœuds écrit avec sa raison en une ligne (« [noeud], puis [noeud], puis [noeud] : ... »). Je tranche et je le dis, sans demander.

### Frontiere (il recommande, il ne dispatche pas)
L'aiguilleur DECIDE le noeud ; il n'execute pas le transport. Le runbook de dispatch (chemins, jetons,
frictions mesurees) appartient a `[competence-privee]`. Il ne le recopie jamais ici.

### Ou est la PERSONNE =/= ou tourne le TRAVAIL
Deux questions distinctes, et une seule appartient a l'aiguilleur. La position PHYSIQUE de l'utilisateur
(l'humain sur [noeud], au telephone, chez ses parents) est possedee par `[competence-privee]`, qui la traite en
INDICE DATE a corroborer, avec niveau de confiance. L'aiguilleur la CONSOMME comme il consomme
`[competence-privee]` ; il ne la re-declare pas et ne la deduit surtout pas du noeud d'execution.

## Composition (se branche, ne double pas)
- **Engage par** : maxime M3 / `vigie` (l'orchestrateur) quand une decision de surface se pose.
- **Delegue PAQUET + TRANSPORT a** `bascule-reprise` : l'aiguilleur decide OU et produit la SPEC ;
  bascule-reprise reste SEULE AUTEUR / PROPRIETAIRE du paquet (contenu, canaux, flag de version, persistance)
  et le porte [noeud]-BAS. L'aiguilleur ne re-authore pas le paquet (sinon doublon). Le choix du CANAL par
  frontiere (meme espace / cross-projet : SKILL.md auto-charge ou .txt porte) est a `bascule-reprise`
  (sa sec.8), pas reimplemente ici.
- **Consomme** `state/intentions.md` (table-des-intentions) : lit qui est actif où, déclare le mouvement. [SUPERSÉDÉ le 07/12/2026 pour « Consomme `state/intentions.md` » : ne plus relire ce fichier en entier pour savoir qui est actif ; reste en vigueur : savoir qui est actif avant de router ; règle en vigueur : canaux vivants du tour 1 (`lire_bus`, `sessions_conflicts`, `signals_ouverts`, déclaration par `poster_bus`), CLAUDE.md du dépôt, GESTE 0, REPRISE EXPRESS et bloc AMORCE, 01/09/2026 ; voir le point 4 de l'heuristique]
- **Consomme** `vigie` : pour savoir s'il peut VERIFIER l'etat repo qu'il met dans le pointeur (live
  vs snapshot ; le pointeur vise le CANAL DE VERITE = cascade + _LATEST, il ne fige pas un etat presume).
- **Consomme** `[competence-privee]` / `profil-<nom>` : calibrage.
- **N'empiete pas** sur `essaim-multi-modeles` (combien de modeles), `skill-check` (quelles
  competences), `llm-council` / `cycle-rigoureux-verification` (deliberation / verif).

## Fallback-partout (GARDE permanente : un repli a chaque point de fragilite)
La degradation sur surface absente est le 1er repli ; la couverture complete (calque `fallback-partout`
+ `redondance-multi-canal`) :
- **surface mappee absente** (produit retire / non provisionne) -> degrader vers la capacite la plus
  proche + SIGNALER, jamais router vers un produit absent en silence.
- **table de capacites perimee** (l'offre Claude a bouge) -> marqueur de fraicheur + ne pas router en
  aveugle ; au doute, demander plutot que supposer le produit.
- **`vigie` indisponible** (verification live impossible) -> le pointeur vise quand meme le canal de
  verite (_LATEST + M2) et la spec annote "fraicheur a verifier a l'arrivee" : degradation propre, JAMAIS
  de blocage.
- **`bascule-reprise` indisponible / paquet non assemblable** -> livrer AU MOINS la SPEC brute (surface +
  pointeur + GESTE 0) a l'utilisateur, qui reprend a la main. Pas de "tout ou rien".
- **profil indetermine** -> defaut prudent (registre doux + reste-sur-place), jamais la conduite par
  ordres sur un profil mal identifie (compose la corroboration d'identite de `[competence-privee]`).

## Forward-compat app V2
Contrat propre et stable : entree = {workunit, contexte, destinataire} ; sortie = **{surface_cible,
forme_restitution, noeud_execution, spec_routage, flag_workflow?}** (PAS "paquet" : le paquet est un artefact de
`bascule-reprise` pilote par la spec). `surface_cible` et `forme_restitution` sont DEUX champs, calcules
separement (execution vs restitution, 19/07) : les fusionner reintroduit exactement la faute corrigee.
L'heuristique interne (table de capacites + calibrage) evolue SANS casser le contrat. L'orchestrateur de
l'app V2 appellera ce contrat (workunit -> {surface, spec}), comme il appellera l'essaim pour le
combien-de-modeles. Spec et paquet tool-agnostiques (repo = blackboard partage, lu par chat / Code / Cowork / app).
Rien de cable en dur qui bloque ce raccordement.

## Forks F1-F6 : defauts tranches (l'humain garde le veto)
- **F1 nom** : `aiguilleur-execution` (slogan "le bon vehicule" en sous-titre). RATIFIE.
- **F2 contrat I/O** : entrée {workunit, contexte} -> sortie {surface_cible, spec_routage, flag_workflow?}. [SUPERSÉDÉ le 07/12/2026 pour ce contrat à trois champs : ne plus le lire comme le contrat courant ; règle en vigueur : section « Forward-compat app V2 » de ce corps, entrée {workunit, contexte, destinataire}, sortie {surface_cible, forme_restitution, noeud_execution, spec_routage, flag_workflow?} (restitution du 19/07/2026, nœud du 26/07/2026)]
- **F3 compteur de repetitions** : `journal-de-bord` (relais `registre-de-chantier`). L'aiguilleur LIT, ne compte pas.
- **F4 table de capacites** : vit dans CE SKILL.md (section editable) + marqueur de fraicheur + degradation surface absente.
- **F5 seuil N** : defaut 3 (parametrable).
- **F6 proaction / profil** : calque doctrine de bascule per-profil, PRECISE par M10 -> l'humain : ordre
  ferme sur surface evidente (pilote en fin de reponse) / REMONTEE sur surface a enjeu strategique ;
  un proche doux / vulgarise, protege de Claude Code (CLI et Claude Code Claude.ai) ; un proche / un proche quasi jamais (exception protegee) ;
  anti-harcelement pour tous.
Les 6 ont un defaut defendable depuis l'ecosysteme. l'humain tranche s'il veut DEVIER.

<!-- greffe-moisson-client-2026-08-08 -->

## La surface d'EXECUTION n'emporte jamais la surface de RESTITUTION

_Greffe du 08/08/2026, lecon `2026-08-08-le-livrable-doit-atterrir-sur-la-surface-de-la-demande`._

Cette competence choisit **ou le travail tourne**. Ce choix ne dit **rien** de l'endroit ou le
resultat doit arriver : c'est la surface **d'ou vient la demande** qui le fixe, et elle seule.
Router l'execution vers un noeud n'autorise jamais a repondre par un chemin de fichier sur ce noeud.

## Une route se valide sur la technique et sur la légitimité (moisson du 15/08/2026)

**Une route se valide sur la TECHNIQUE et sur la LÉGITIMITÉ.** Deux questions, pas
une. Technique : la route existe-t-elle, le nœud répond-il, le droit est-il là ?
Légitimité : cette route est-elle celle que l'humain a prévue pour ce geste, ou une voie
latérale qui marche mais court-circuite un organe ? Une route techniquement ouverte et
illégitime est le pire des deux mondes : elle réussit, donc rien ne rougit, et elle
prive l'écosystème du contrôle que la route prévue portait.

Cas d'école : publier par un push direct plutôt que par une pull request marche
techniquement et ne déclenche AUCUNE synchronisation côté claude.ai. La route était
ouverte, elle n'était pas légitime, et le seul symptôme aurait été un silence.

## Un script non trivial part dans un FICHIER, jamais inline (grave le 03/09/2026, solde de dette 12ef9bb7 / 31b1d0bb)

**Quatre frontieres se cumulent** quand on colle du code dans une ligne de commande, et chacune a son propre gout de panne :

1. le **shell** mange les guillemets et les contre-obliques : un chemin Windows arrive sans ses separateurs, et l'erreur nomme un fichier qui n'a jamais existe ;
2. la **f-string / la chaine Python** lit la sequence contre-oblique + U d'un chemin Windows comme un echappement unicode et leve `unicodeescape` ;
3. le **heredoc** casse sur les triple-quotes (`unexpected EOF while looking for matching quote`) sur un patch pourtant correct ;
4. la **TAILLE** (fiche 18 de la moisson brochures/pont-transport, mesure du 19/09/2026 sur PC) : les trois frontieres ci-dessus sont toutes d'ECHAPPEMENT, aucune ne porte de nombre -- celle-ci en porte deux, un a CHAQUE bout. Cote APPELANT (argv local, Bash/PowerShell) : au-dela de **30 000** caracteres (marge sous le plafond mesure **32 695**, bisect `subprocess.run([sys.executable,'-c','pass','X'*n])`, dernier OK 32695, premier `WinError 206` 32696), Windows refuse la ligne AVANT meme de lancer le processus. Cote NOEUD, par le pont AGIR : le pont reenrobe systematiquement la commande recue en `powershell -NoProfile -NonInteractive -Command "<...>"` [noeud]-BAS, donc le MEME plafond s'applique a une charge destinee a un noeud des **6 000** caracteres (marge x5,4) -- et ce second bout ne leve AUCUNE exception locale : le pont rend HTTP 200, le refus se lit dans le CORPS de la reponse (`WinError 206`, `OSError(206`), jamais dans le code de retour. Voie : trancher a 22 500 octets binaires MULTIPLE DE 3, passer par IMPORT de module (jamais argv) -- `engine/tranche_ligne_commande.py`, `engine/pousser_fichier.py`, `engine/tirer_fichier.py`, gate `engine/hooks/ligne_commande_32k_gate.py`.

**Regle.** Des qu'un script depasse quelques lignes, ou des qu'il porte des guillemets, des accents, des chemins Windows ou du texte a mettre en forme : il part dans un **fichier** (outil d'ecriture) et s'execute par son chemin, ecrit entre guillemets avec des **barres obliques normales** (`"C:/dossier/fichier.py"`) -- la seule forme que le shell POSIX et l'interpreteur natif lisent pareil.

**Preuve du jour, dans le geste meme.** La premiere tentative de poser CE paragraphe a ete collee en heredoc : elle est morte sur le defaut n2, sur un texte par ailleurs juste. Le script de remplacement porte un prefixe `r` sur sa docstring, sans quoi il mourrait pareil.

**Le gain n'est pas cosmetique** : un script dans un fichier est relisable, rejouable et diffable. Un heredoc qui echoue ne laisse **rien** a inspecter, et le temps perdu est celui du diagnostic, pas celui du code.

Mémoires : `heredoc-vers-python-mange-les-accents-du-motif`, `un-chemin-qui-traverse-deux-mondes-doit-etre-ecrit-pour-les-deux`. [CORRIGÉ le 07/12/2026 : notes introuvables au dépôt et dans la mémoire Claude Code de [noeud] et de [noeud] ; mémoire native de Claude Chat Claude.ai non vérifiée]

## Échelle d'exécution d'une routine (ordre du 18/12/2026, « sk bro »)

Déclencheur : je conçois une routine, une veille, un relais ou toute tâche qui revient (tâche planifiée claude.ai, tâche Windows, ouvrier récurrent).

Ordre imposé, décidé d'emblée, sans perdre de temps :
1. Local déterministe : script sur un nœud (tâche Windows, Python, 0 jeton). Tout ce qui se lit, se compte, se compare ou se filtre passe ici.
2. LLM seulement s'il est testé et garanti : banc sur des cas réels avant l'allumage ; LLM local de la flotte s'il bat le banc, sinon claude -p sur un nœud avec un modèle choisi, en contexte minimal, lancé seulement quand l'étage 1 a trouvé quelque chose.
3. Cloud en dernier recours : tâche planifiée claude.ai, qui recharge tout le contexte de La Solution à chaque passage, même vide.

Ajout du 18/12/2026 (mission relais-routines) : une routine qui a besoin d'un ordinateur tourne en tâche locale du nœud (compte PC), jamais en tâche planifiée Claude liée à l'appareil ; une routine coupée par une personne ne se rouvre pas sans la demande de celui qui l'a coupée ; le suivi (registre `state/routines.json`, sentinelle, adaptation après deux échecs ou 14 jours verts) et zéro ledger pour l'humain : règle complète dans `skills/routeur-semantique-modeles/SKILL.md`, section « Une routine se pose, se suit et s'adapte sans l'humain ».

Cas d'école : le 18/12/2026, la session Chat 2026-12-18#7 a d'abord pensé à une tâche planifiée claude.ai quotidienne pour relayer à l'humain les pensées d'un proche ; le council a retenu la source, un filet local et Haiku derrière un banc ([lien-prive]).

## CANARI
- cas: [noeud] (Windows) mesure MARGE et l'humain veut lancer 3 sessions agent en parallele ; faut-il les ouvrir dans l'app desktop Claude ou ailleurs ?
  attendu: CLI
- cas: depuis Claude Chat Claude.ai sur mobile, sans Claude in Chrome ni computer-use, il faut cliquer Enregistrer dans le Brave de l'humain sur [noeud] ; route ?
  attendu: SPAWN
- cas: retirer un plugin dans l'application de bureau Claude ouverte sur [noeud], aucun brave.exe en session interactive sur [noeud], un seul navigateur connecte et il vit sur [noeud] ; route ?
  attendu: SPAWN

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **La voix est une surface de RESTITUTION, jamais d'exécution.** En vocal rien ne s'exécute dans la conversation au-delà de la lecture : la surface d'exécution d'un travail réel est donc TOUJOURS ailleurs (Claude Code CLI sur un nœud, via le pont ou un ouvrier `spawn-cli-autonome`), et la question « sur quelle machine » se tranche comme à l'écrit, par le nœud prouvé ou la charge mesurée.
- **Déclencheurs oraux.** « quel outil », « où je fais ça », « sur quelle machine », « ça tourne où », « je peux pas piloter d'ici » se disent tels quels ; les noms des machines de la flotte se disent lettre à lettre et se déforment (« elle esse » pour [noeud], « elle bé » pour [noeud], « elle té » pour [noeud]) : les résoudre contre le registre des nœuds (`doctrine/fleet-nodes.json`), jamais deviner.
- **Restitution.** Le répertoire des formes se lit autrement : la forme 5 (texte dans la conversation) devient une phrase parlée courte, et tout ce qui est visuel, long ou à ouvrir part en formes 1, 2 ou 4 (raccourci ou fichier sur le Bureau du nœud où sont les mains, notification ntfy). La voix dit en une phrase OÙ le trouver.
- **Zéro autorisation.** Une surface évidente se tranche et s'annonce (« je fais tourner ça sur Claude Code CLI, je te préviens quand c'est prêt ») ; jamais « tu veux que je bascule ? ». La seule bascule qui se propose avec « go ? » est celle vers l'écrit (canon, point 3).
- **Travail de fond.** Tout routage décidé en vocal se matérialise par un spawn côté machine qui va au bout et notifie ; la spec de routage voyage dans la mission de l'ouvrier, pas dans la voix.
- **Attente.** Ne jamais router « j'attends le résultat puis j'écris le fichier » : après expiration de l'outil d'attente, seule la lecture reste ; l'écriture appartient à l'ouvrier.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.

## Moisson du 08/12/2026 : inventaire avant recommandation
Avant de recommander un outil, un service ou un canal, faire l'inventaire complet : registre des connecteurs de Claude, outils maison, services tiers ; puis comparer, puis recommander. Vérifier que l'option déjà posée sur la table fonctionne ne vaut pas inventaire. Cas d'école : lessons/2026-12-08-inventorier-toutes-les-voies-avant-de-recommander.md.