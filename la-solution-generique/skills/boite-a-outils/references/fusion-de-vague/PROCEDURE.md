---
name: fusion-de-vague
portee: ouverte
description: >-
  mega fusion : Fusionner une VAGUE de sessions closes en une carte prouvée, puis en fronts parallélisables
  QUI TOURNENT. Protocole DÉTERMINISTE de 14 unités de mesure + 5 d'EXÉCUTION, haiku-capable :
  chaque geste est une question binaire avec sa SONDE exacte et son CRITÈRE CHIFFRÉ, jamais un
  jugement. Les 6 temps : récupérer N handoffs sans perte, prouver chaque livraison contre
  origin/main ET contre le disque qui exécute, fusionner collisions et contradictions,
  hiérarchiser par dépendance réelle, scinder en fils à write-scope disjoint, puis les LANCER.
  Pieges MESURES : la fenetre d'une sonde fabrique l'absence, mentionner n'est pas ecrire, un
  etat mesure juste devient faux avant d'etre lu, 7 phrases de reprise ecrites et 0 consommees.
  S'AUTO-DÉCLENCHE quand
  plusieurs sessions closes doivent être consolidées. DÉCLENCHEURS : 'mega fusion', 'fusionne
  les sessions', 'consolide les handoffs', 'carte de la vague', 'convergence'. COMPOSE :
  parallelisation-write-scope, cycle-rigoureux-verification.
metadata:
  type: methode
  haiku_capable: true
  origine: vague MEGA FUSION du 01/08/2026, 16 sessions, 199 transcrits
---

# Fusion de vague

Consolider N sessions closes en une seule carte prouvée, puis en fronts qu'on peut rouvrir en
parallèle sans se marcher dessus.

Gravée le 01/08/2026 sur la vague MEGA FUSION : 16 sessions, 199 transcrits, 132 livraisons
annoncées. Tous les chiffres cités plus bas sont des mesures de cette vague, pas des exemples.

## Le principe, en une phrase

Une vague ne se fusionne pas en lisant ce que les sessions DISENT avoir fait : elle se fusionne
en mesurant ce qu'elles ont ÉCRIT, et le seul livrable qui compte avant d'agir est le tableau
`fichier -> sessions`.

## Quand une fusion est FINIE (définition de sortie, corrigée le 03/08/2026)

**Une fusion n'est PAS finie quand la carte est écrite. Elle est finie quand N fils TOURNENT et
que leurs rendus sont AU DÉPÔT.** Tant que ce critère n'est pas atteint, la fusion est à l'arrêt,
quel que soit le soin de son inventaire.

Ce n'était pas la définition d'origine, et la différence se mesure. Sur la vague du 01/08 : les
7 phrases de reprise F1 à F7 n'ont été consommées par AUCUNE session (7 fichiers les citent : 6
sont la session d'audit, le 7e celle qui les a écrites), et les 3 worktrees qu'elles prescrivaient
nommément n'ont jamais existé. **INVERSION décisive : les 3 fils SANS phrase de reprise ont
avancé, les 5 fils AVEC phrase sont à ZÉRO commit.** L'effort de rédaction s'est investi
exactement là où il n'a rien produit. Ce fait disqualifie l'hypothèse « les phrases étaient mal
écrites » : elles étaient excellentes et mortes. Le goulot n'est pas la RÉDACTION, c'est
l'EXÉCUTION, donc tout effort versé dans la qualité d'une consigne non transportée est du
gaspillage PROUVE.

Corollaire de conduite : le coût de TRANSPORT d'une consigne se mesure AVANT sa qualité
rédactionnelle. Une phrase autoportante sans véhicule n'existe sur aucune surface.

## Ce que la fusion trouve, et qu'aucun handoff ne contient

Sur la vague fondatrice : **10,6 % des livraisons annoncées étaient prouvées de bout en bout**
(108 annoncées FAIT, 14 prouvées). Ce n'est pas un procès des sessions, c'est la nature du
format : un handoff est écrit par la session qui juge son propre travail, au présent, et il est
lu des heures plus tard. La fusion est le seul moment où quelqu'un regarde l'objet lui-même.

---

# Les 14 unités de mesure (G1 à G12, plus G11bis et G11ter)

Chaque geste : une QUESTION binaire, une SONDE (la commande exacte), un CRITÈRE chiffré.
Un geste dont le critère n'est pas atteint n'est pas franchi. On ne passe pas au suivant.

## G1. Établir le corpus par une marque, avec son contrôle négatif

**Question** : combien de sessions portent la marque de clôture, et l'instrument sait-il rendre
autre chose que « porteur » ?

**Sonde** : compter les transcrits porteurs ET les non-porteurs.
```
Grep pattern="TOUT FAIT\s*-+\s*READY" path=<dir transcrits> glob=*.jsonl output_mode=count
```

**Critère** : le compte des NON-porteurs est strictement positif et cohérent avec le total.
Mesure fondatrice : 199 scannés, 16 porteurs, **182 sans marque**. Un résultat « 16 sur 16 »
sans le 182 ne vaut rien : il ne distingue pas une marque qui discrimine d'un motif qui matche
tout. Retirer sa propre session du compte (elle porte la marque parce qu'elle en parle).

## G2. Ne jamais sonder un canal temps réel à sa fenêtre par défaut

**Question** : ai-je interrogé le bus, les signaux ou toute source fenêtrée à son maximum ?

**Sonde** : `lire_bus(minutes=1440)`, jamais le défaut.

**Critère** : le nombre de sessions vues sur le bus est supérieur ou égal au nombre de porteurs
de G1. Sinon la fenêtre ment. Mesure fondatrice : à 120 minutes, **7 sessions sur 16** ; à 1440
minutes, 407 lignes et le compte complet. Une absence rendue par une fenêtre bornée est une
propriété de la FENÊTRE, pas du monde. Corollaire : les liens HTTP locaux servis par une session
meurent avec elle (un sur six mort en une heure) ; ils ne sont jamais la source primaire.

## G3. Extraire avant de lire, avec un extracteur, pas des agents

**Question** : la matière brute tient-elle dans une lecture humaine ?

**Sonde** : mesurer le volume avant de lancer quoi que ce soit.
```
Get-ChildItem <dir> *.jsonl | Measure-Object Length -Sum
```

**Critère** : si le total dépasse ~5 Mo, écrire un extracteur DÉTERMINISTE (script) qui sort par
session son premier prompt, ses blocs de clôture verbatim et ses horodatages. Mesure fondatrice :
30 Mo de transcrits réduits à 16 fichiers lisibles. Envoyer des agents fouiller des fichiers de
4 Mo est une dépense sans garantie de couverture : ils échantillonnent, un script parcourt.

## G4. Un auditeur par session, en LECTURE SEULE, rendant un schéma

**Question** : chaque session a-t-elle son auditeur, et rend-il un schéma plutôt que de la prose ?

**Sonde** : lancer N auditeurs parallèles, schéma imposé, champs obligatoires :
`id, titre, statut (FAIT|PARTIEL|PAS_FAIT|INCONNU), preuve_type, preuve_ref,
verifie_sur_origin, deploiement_prouve, banc_sait_rougir, fichiers, reste, write_scope, doutes`.

**Critère** : zéro champ vide. Un `write_scope` vide sur une session qui a livré est une faute
d'audit, pas une session sans écriture. Un auditeur qui ne déclare AUCUN doute est suspect :
sur la vague fondatrice, les audits sans doute sont ceux qui ont recopié les handoffs.

## G5. Distinguer ÉCRIT et [noeud], sinon les collisions sont fausses

**Question** : le `write_scope` contient-il des fichiers que la session a seulement LUS ?

**Sonde** : exiger un champ `lus_non_ecrits` séparé. Un fichier compte comme écrit seulement
s'il y a un Write/Edit/MultiEdit réussi, ou un `git add` / `git commit` qui le nomme.

**Critère** : `write_scope` et `lus_non_ecrits` sont disjoints. Mesure fondatrice : trois
sessions non recensées mentionnaient les fichiers des fronts 55, 97 et 61 fois. Compter les
mentions aurait déclaré une collision générale et bloqué tout le chantier. Une mention n'est pas
une écriture.

## G6. Prouver contre origin, PUIS contre le disque qui exécute

**Question** : pour chaque sha annoncé, ai-je mesuré au lieu de recopier ?

**Sonde**, dans cet ordre :
```
git -C <repo> fetch origin --quiet
git -C <repo> merge-base --is-ancestor <sha> origin/main ; echo $LASTEXITCODE
```
puis, si la livraison est un organe qui tourne, comparer le CONTENU du fichier servi à celui du
canon, jamais son mtime (copier un fichier remet son mtime à maintenant).

**Critère** : `verifie_sur_origin` et `deploiement_prouve` sont deux champs SÉPARÉS. Un commit
ancêtre de main ne prouve pas qu'un organe tourne. Mesure fondatrice : **5 organes verts en CI,
présents sur origin/main, absents ou périmés du disque qui les exécute**, dont deux défaits par
un tiers après la session qui les avait posés. La CI fait son propre checkout : elle ne regarde
jamais le disque de production.

## G7. Inventorier sur git, jamais sur l'arbre local

**Question** : quel est le retard de l'arbre depuis lequel je mesure ?

**Sonde** :
```
git -C <repo> rev-list --count HEAD..origin/main
git -C <repo> status --porcelain | Measure-Object -Line
```

**Critère** : retard = 0 et entrées sales = 0, sinon toute lecture de fichier local est suspecte
et il faut lire par `git show origin/main:<chemin>` ou `git ls-tree origin/main`. Mesure
fondatrice : **289 commits de retard, 103 entrées sales**, découverts parce que `lessons/`
montrait 90 fichiers sur le disque contre **121** sur origin/main. Conséquence directe : aucune
session lisant cet arbre ne voyait les 17 leçons de la nuit.

## G8. Recenser les sessions ABSENTES de la vague

**Question** : qui d'autre a écrit dans le même dépôt pendant la fenêtre ?

**Sonde** : lister tous les transcrits dont le dernier horodatage tombe dans la fenêtre, et
soustraire les porteurs de G1.
```
transcrits actifs dans la fenetre  MOINS  porteurs de la marque
```

**Critère** : le compte des non recensés est explicite, même s'il vaut zéro. Mesure fondatrice :
**3 sessions non recensées** sur 19 actives. Un budget de parallélisme calculé sans elles est
optimiste et la collision est certaine. Croiser aussi avec la trace d'acte git : sur la vague
fondatrice, **67 fichiers commités n'étaient déclarés par personne**.

## G9. Mesurer le budget de parallélisme, ne pas le choisir

**Question** : combien de fronts sont RÉELLEMENT disjoints ?

**Sonde** : construire le tableau inverse `fichier -> sessions` (chemins normalisés : casse,
séparateurs, absolu contre relatif), puis compter les composantes connexes du graphe biparti
sessions/fichiers.

**Critère** : le nombre de fronts est le nombre de composantes, point. Mesure fondatrice :
**2 fronts réels**, pas 10, parce qu'une CHAÎNE de fichiers partagés relie 15 sessions sur 16.
Retirer le fichier le plus réclamé ne suffit pas : il faut casser la chaîne entière. Le découpage
par THÈME ment toujours ; seul le write-scope décide. Ce geste délègue à
`parallelisation-write-scope`, qui porte les 9 gestes du découpage. [CORRIGÉ le 07/12/2026 : `parallelisation-write-scope` porte 11 gestes déterministes ; source : `skills/parallelisation-write-scope/SKILL.md`, section « Le protocole : 11 gestes déterministes »]

**Clause de PÉREMPTION du budget (ajoutée le 03/08/2026, deux mesures).** Le budget se mesure
APRÈS la levée des préalables, jamais avant, et tout préalable porte SA SONDE DE LEVÉE, rejouée
avant chaque usage du plan.

Le plan du 01/08 séquençait la moitié de ses fils derrière le déblocage de l'arbre partagé. l'humain
l'a résolu lui-même **13 heures plus tard**, et personne n'a rouvert le plan : pendant trois jours,
des fils étaient déclarés bloqués par un préalable TOMBÉ. C'est la même famille que G12 (un état
mesuré juste devient faux entre sa mesure et sa lecture), appliqué non plus à un RESTE mais à une
CONDITION, et c'est pire, parce qu'un préalable ne bloque pas une phrase : il bloque du travail.

Les deux erreurs coûtent, et la seconde silencieusement : sous-estimer le budget (2 fronts annoncés
10) fait travailler des fils en collision ; le sur-estimer après la chute d'un préalable laisse
dormir des fronts ouvrables, et rien ne rougit jamais pour le signaler. **Un plan qui ne sait pas se
peremer est un plan qui bloque du travail pour rien.**

## G10. Nommer les goulots séquentiels et leur propriétaire UNIQUE

**Question** : quel fichier est réclamé par le plus de sessions ?

**Sonde** : trier le tableau inverse par nombre de réclamants décroissant.

**Critère** : tout fichier à 2 réclamants ou plus est SÉQUENTIEL et reçoit un propriétaire
nommé. Mesure fondatrice : **un index mémoire réclamé par 10 sessions sur 16**, avec écrasements
croisés avérés ; une compétence réclamée par 4, ou une garde a été détruite et un numéro recyclé.
Règle qui en découle : **les identifiants sont immuables, on barre, on ne renumérote jamais** ;
un numéro recyclé fait passer une garde absente pour une garde présente.

## G11. Lire le rapport en cherchant ses contradictions INTERNES

**Question** : le rapport d'inventaire se contredit-il lui-même ?

**Sonde** : confronter la section « voici les fronts » à la section « réserve de mesure ». Elles
sont écrites par des agents différents et se contredisent souvent.

**Critère** : toute contradiction interne est tranchée par une MESURE avant d'agir, jamais
propagée. Mesure fondatrice : la section 6.3 déclarait un front « seul disjoint sans aucune
intervention préalable » quand la section 6.4 interdisait de l'ouvrir sans recensement préalable.
Rappel de `parallelisation-write-scope` : un auditeur en lecture seule rend parfois un verdict
faux avec une preuve d'apparence solide ; ne jamais laisser un verdict d'inventaire déclencher un
geste destructeur sans une seconde preuve d'une autre nature.

## G11bis. Interroger les BRANCHES, pas seulement main

**Question** : un sha déclaré « pas sur main » est-il vraiment nulle part ?

**Sonde** : quand `merge-base --is-ancestor <sha> origin/main` rend NON, ne pas conclure. Demander
QUELLE référence le contient.
```
git -C <repo> branch -r --contains <sha>
git -C <repo> rev-list --count origin/main..origin/<branche>
```

**Critère** : tout sha non-ancêtre de main est rattaché à une branche nommée, ou déclaré
réellement orphelin. Mesure fondatrice : **8 sha annoncés FAIT rendaient NON sur main** et
vivaient tous sur une branche à **85 commits non fusionnés**. Un inventaire qui n'interroge que
main aurait déclaré PAS_FAIT onze livraisons réelles, dont une mise en ligne en production. Le
gisement hors main est un CHANTIER, pas une absence.

## G11ter. Trier la saleté d'un arbre avant d'estimer le risque

**Question** : les entrées sales qui bloquent un `pull` divergent-elles vraiment ?

**Sonde** : pour chaque fichier modifié ET modifié en amont, comparer le CONTENU au canon, pas le
statut.
```
git -C <repo> diff --numstat origin/main -- <chemin>
```

**Critère** : séparer les entrées en « identiques au canon » (blocage mécanique, zéro perte à
écraser) et « divergentes » (travail réel à préserver). Mesure fondatrice : **103 entrées sales,
93 en collision, dont 67 au contenu IDENTIQUE à origin/main et 26 seulement divergentes**, et
aucune des 26 n'appartenait aux fronts qu'on voulait ouvrir. Estimer le risque au NOMBRE
d'entrées sales fait renoncer à un déblocage qui ne coûtait presque rien. Le compte brut d'un
`status` mesure le blocage, jamais la perte.

## G12. Horodater tout état servi

**Question** : ai-je écrit un état au présent dans un document qui sera lu plus tard ?

**Sonde** : chercher dans le livrable les verbes d'état au présent (« l'arbre est à N commits »,
« le pont est HS », « 0 périmée ») dans les sections RESTE et ÉTAT.

**Critère** : tout chiffre et tout état porte `mesure le JJ/MM a HH:MM`, et tout RESTE hérité
d'une autre session est marqué `A RE-SONDER` tant qu'il n'a pas été re-mesuré dans le tour qui
le recopie. Mesure fondatrice : **11 contradictions sur 17 avaient ce motif unique** : une
session mesure juste à l'instant T, écrit au présent, l'artefact change entre T et la lecture, et
aucun instrument ne rougit parce que la preuve produite ne regarde jamais l'objet dont on parle.

L'heure de `mesure le JJ/MM a HH:MM` se LIT sur le nœud, elle ne se calcule jamais : règle et trois sources admises dans `skills/registre-de-chantier/SKILL.md`, section « Une heure écrite se LIT, jamais ne se calcule (greffe du 07/12/2026, constat P33) ».

---

# La phase APRÈS : 5 gestes qui MATÉRIALISENT (A1 à A5)

Les 14 unités ci-dessus (G1 à G12, plus G11bis et G11ter) mesurent, prouvent, cartographient et
découpent. **Compte fait le 03/08/2026 : 14 sur 14 sur l'axe mesure, 0 sur 14 sur l'axe
exécution.** Aucune ne lance, ne tient, ni ne clôt. Le protocole s'arrêtait exactement là où la
fusion échoue. Même G12, seul geste qui touche à la rédaction du livrable, est une garde contre la
péremption d'une MESURE.

## A1. Un fil s'EXÉCUTE, il ne se POSE pas

**Question** : le fil est-il LANCÉ, ou seulement ÉCRIT quelque part ?

**Sonde** :
```
claude --bg --dangerously-skip-permissions -n <nom> --effort <niveau> "<prompt>"
```

**Critère** : `rc=0` ET un identifiant CAPTURÉ. Zéro fil « posé » sous forme de lanceur sur un
Bureau, de phrase de reprise ou de fichier d'attente.

Recette de lancement complète (cible atteignable, lanceur, capture, surveillance à chaque tour) : compétence `spawn-cli-autonome`, section « La recette canonique (flotte, transport-immune) ».

**Le défaut d'avant tenait en un mot manquant** : sans `--bg`, on ouvre une interface de terminal,
c'est-à-dire un objet qui attend structurellement un humain. **Règle générale à retenir : quand un
mécanisme réclame une présence humaine, chercher d'abord s'il existe un MODE sans interface, avant
de bricoler une simulation de frappe clavier.**

**Trois pièges MESURÉS, chacun a coûté quelque chose :**
1. `--bg` gère lui-même l'identifiant et **IGNORE `--session-id`** ; il le rend sur sa SORTIE. Un
   lanceur qui ne capture pas cette sortie perd la main sur le fil qu'il vient de créer.
2. La sortie porte **un warning de 7 lignes AVANT la ligne utile** `backgrounded · <id> · <nom>`
   (mesure du 03/08 22h50). Un parseur qui prend « la première ligne » capture le warning. Chercher
   le mot `backgrounded`, jamais une position.
3. **Le lancement rend la main en ~4 s** ; les 46 s parfois citées mesurent le TRAVAIL du fil, pas
   son lancement. Deux grandeurs distinctes qu'un même chiffre recouvrait : annoncer 46 s fait
   croire à une commande bloquante alors qu'elle est asynchrone.

**INVARIANT** (vaut dès N=1).

## A2. Le rendu SURVIT au fil, le journal NON

**Question** : le rendu du fil existe-t-il ailleurs que dans son journal ?

**Sonde** : le fichier versionné existe-t-il sur `origin/main`, et le bus porte-t-il le post ?
```
git -C <repo> ls-tree origin/main <chemin du rendu>
lire_bus(minutes=1440)
```

**Critère** : tout fil écrit son rendu dans un fichier **VERSIONNÉ** et posté au bus. Le journal est
un agrément, jamais un livrable.

Mesure du 03/08 : **trois fils ont fini, et `claude logs <id>` rend « job not found »**. Tout leur
travail a survécu UNIQUEMENT parce que leur consigne les obligeait à écrire dans le dépôt et à
pousser. Le journal a la durée de vie du PROCESSUS ; le dépôt et le bus lui survivent.

Ce geste ÉLARGIT un corollaire déjà porté par G2 (les liens HTTP locaux servis par une session
meurent avec elle, un sur six mort en une heure) et rejoint les 4 handoffs à lien mort de la vague
fondatrice : **une seule classe, trois mécanismes de perte distincts**. Ce qui a la durée de vie du
processus n'est jamais une preuve.

**INVARIANT** (vaut dès N=1).

## A3. L'état se relève par l'INSTRUMENT, le fini se juge sur le RENDU

**Question** : ai-je [noeud] l'état, ou attendu ?

**Sonde** : `claude agents --json` (rend l'état de toutes les sessions sans exiger de terminal).

**Critère** : un fil déclaré fini est un fil dont on a lu **le RENDU DANS LE DÉPÔT**, jamais son
état.

**Piège mesuré** : l'état `blocked` ne signifie PAS coincé, il signifie **tour fini**.
L'orchestrateur a cru à une panne sur un fil qui avait travaillé 22 minutes et rendu un organe
complet. Contrôle joué le 03/08 à 22h52 dans l'autre sens : un fil au statut `busy` avait un rendu
ABSENT. État et rendu sont **deux mesures distinctes**, et seule la seconde clôt.

**Second piège, mesuré le 03/08 à 23h21 : le rendu se cherche à l'ADRESSE QUE [noeud] CONSIGNE A
PRESCRITE, jamais là où on l'attend par habitude.** Un fil a été déclaré sans aucune livraison
(rendu absent, zéro fichier, zéro commit) alors qu'il avait produit **2428 lignes sur 11
fichiers**, une branche `chantier/dashboard-passkey` et la **PR #157**. La sonde n'avait
interrogé que `main`. Aggravant, et c'est ce qui rend le piège durable : **c'est
l'orchestrateur lui-même qui avait prescrit à ce fil de travailler en worktree sur une branche
dédiée.** L'adresse de la preuve était donc écrite, noir sur blanc, dans sa propre consigne, et
il a cherché ailleurs.

Geste : avant de conclure « ce fil n'a rien rendu », relire le prompt qu'on lui a donné et
extraire de lui la destination (branche, worktree, dossier, bus). `git branch -a --no-merged
origin/main` et `gh pr list` font partie de la sonde, pas de l'enquête facultative.

**Troisième piège, mesuré le 14/10 : un fil `--bg` au statut `waiting` n'est PAS vivant par défaut.** Il peut attendre pour toujours une notification qui ne viendra pas (3 h perdues). Il se juge sur l'âge du dernier écrit de son transcrit : moins de 30 min = vivant, sinon il est relancé. Source : `skills/spawn-cli-autonome/SKILL.md`, recette canonique, point 5.

**INVARIANT** (vaut dès N=1).

## A4. Le prompt TRANCHE d'avance et FAIT REMONTER

**Question** : le prompt du fil porte-t-il sa règle d'arrêt ET son canal de remontée ?

**Sonde** : chercher les deux clauses dans le texte du prompt AVANT de lancer. Absentes = ne pas
lancer.

**Critère** : aucun fil ne rend la main sur une question que le prompt aurait pu trancher d'avance ;
toute décision remonte en UNE ligne autoportante.

**Clause (a), PERSISTANCE.** Un fil ne s'arrête QUE si un choix change COMPLÈTEMENT la direction du
projet, ou si le coût devient démesuré. Dans TOUS les autres cas il continue. Face à un fork qui
appartient au propriétaire : prendre le **DÉFAUT RÉVERSIBLE**, CONTINUER, et inscrire un point de
reprise NOMMÉ disant « si le propriétaire répond X, rejouer depuis ici », pour que son arbitrage se
réapplique après coup sans rien refaire. La persistance se PRESCRIT dans le prompt, elle ne s'espère
pas.

**Clause (b), REMONTÉE.** Les décisions remontent, sinon elles meurent. Cas mesuré le 03/08 : une
session autonome a fini son travail en posant une vraie décision, et cette décision est morte dans
un fichier de journal que personne n'ouvre. L'orchestrateur RE-ÉMET les décisions de ses fils ; une
ligne qui oblige à remonter le fil pour être comprise est une ligne morte.

La FORME de cette ligne est déjà gravée et ne se redit pas ici : `lessons/2026-08-03-une-question-a-l'humain-est-un-livrable.md`
(reçu de source + liste fermée de libellés canoniques).

**INVARIANT** (vaut dès N=1).

## A5. Tout item BLOQUÉ porte sa SONDE DE LEVÉE, rejouée à chaque usage du plan

**Question** : chaque item que le plan déclare bloqué, différé ou en attente nomme-t-il le test
qui prouverait qu'il l'est ENCORE ?

**Sonde** : chercher dans la ligne de l'item une commande ou une mesure exécutable. « Bloqué par
l'arbre partagé » n'en est pas une ; « bloqué tant que `git rev-list --count HEAD..origin/main`
rend plus de 0 » en est une. Absente = l'item n'est pas bloqué, il est SUPPOSÉ bloqué.

**Critère** : la sonde se rejoue AVANT de lire la hiérarchie du plan, à chaque reprise, et son
résultat est horodaté à côté de l'item (G12).

**Pourquoi ce geste ne fait pas doublon avec le re-sondage générique.** Un item FAIT laisse un
artefact, donc il existe quelque chose à re-mesurer et la règle « tout RESTE hérité est A
RE-SONDER » a une prise. Un item BLOQUÉ ne laisse RIEN : le silence d'un travail empêché est
identique au silence d'un travail simplement non fait. **Un blocage est le seul état qui se
maintient tout seul**, parce que rien au monde ne le contredit. C'est la raison mécanique pour
laquelle la règle générique, pourtant juste et déjà écrite, ne mord jamais ici.

**Mesure fondatrice, 01 au 04/08/2026.** Le plan du 01/08 séquençait la moitié de ses fils
derrière un arbre partagé à 318 commits de retard. l'humain a levé le préalable le **01/08 à 19h18**
et une tâche horaire l'a maintenu levé. Personne n'a rouvert le plan : pendant **trois jours**,
du travail réalisable a été déclaré bloqué, et un seul item DIFFÉRÉ en gelait **13** en aval.

**Tell** : les mots « en attendant », « dès que X sera fait », « une fois que », « pour
l'instant ». Chacun inscrit un ordre de passage sous couvert de décrire une contrainte.

**INVARIANT** (vaut dès N=1). Leçon : `lessons/2026-08-04-un-blocage-ne-produit-aucune-preuve-de-sa-levee.md`

---

# Ce qui porte un SEUIL, et ce qui n'en porte pas

Le protocole doit tenir à 32 sessions et rester utilisable à 2. La réponse n'est PAS un seuil par
geste : c'est un classement en deux familles, et il se lit sans jugement.

- **INVARIANTS, aucun seuil, valent dès N=1** : A1, A2, A3, A4, A5. Chacun coûte une commande ou une
  clause de prompt. Les appliquer à une fusion de deux sessions ne coûte rien et les omettre coûte
  le même prix qu'à seize.
- **GESTES D'ÉCHELLE, chacun porte son seuil chiffré** : G3 n'a de sens qu'au-delà de ~5 Mo de
  transcrits (le seuil est déjà écrit dans le geste) ; G4 (un auditeur par session) et G8 (recenser
  les absentes) se justifient à partir de **N >= 5**, en dessous desquels lire les sessions soi-même
  coûte moins que briefer des auditeurs ; G9 et G10 (tableau inverse, goulots) se font de tête à
  **N <= 3** et exigent le tableau au-delà.

**Pourquoi ce n'est PAS un renoncement.** En dessous du seuil, le geste n'est pas sauté : son
résultat est obtenu par un moyen moins cher. Un protocole qui impose une cérémonie de seize sessions
à une fusion de deux sera contourné, et un protocole contourné ne protège plus rien, y compris là où
il avait raison. Le contrôle honnête : sur une fusion à N=2, **9 des 14 unités de la phase AVANT
sont déjà de la cérémonie** aujourd'hui, ce qui veut dire que le contournement a probablement déjà
lieu sans que personne ne l'ait noté.

# Le gabarit, artefact consommable SANS charger cette compétence

Une compétence ne se charge que si son déclencheur tire. Un workflow ou un fil qui ne l'a jamais
chargée ne verra rien de ce qui précède, et écrire ces gestes ici sans plus serait commettre à
l'étage au-dessus la faute exacte que ce chapitre documente. Le gabarit de prompt d'un fil vit donc
dans un fichier lisible directement, sans passer par la compétence :
**`state/gabarit-fil-autonome.md`**, et il est POSTÉ AU BUS à chaque vague pour atteindre les
consommateurs qui lisent le bus sans lire le dépôt.

---

# Les pièges d'instrument, mesurés sur la vague fondatrice

Ils ne se devinent pas : chacun a coûté une conclusion fausse avant d'être nommé.

- **Un chiffre en dur survit à la mesure qui l'invalide.** Un garde affirmait « 82 % du poids
  dans les accroches, 11 % dans la prose » ; la mesure du jour donnait **98,4 % contre 1,6 %**.
  Le chiffre était une chaîne littérale, calculée de rien, datant d'avant un changement du
  fichier. Il rendait crédible une voie de secours qui rapportait 333 o quand il en manquait
  6 600. Tell gratuit : chercher les pourcentages écrits en dur dans les messages d'un organe.
- **Un canal d'injection peut être invisible à l'instrument.** Les blocs injectés par les hooks
  `UserPromptSubmit` n'apparaissent NULLE PART dans les transcrits, alors qu'ils sont dans le
  contexte du modèle au même tour. Toute mesure de budget fondée sur les transcrits est aveugle
  à la part récurrente. Contrôle positif obligatoire : mesurer sur SA PROPRE session, ou l'on
  SAIT ce qui a été injecté.
- **Une affectation avale la sortie.** En PowerShell, `$a = MaFonction ...` capture TOUT ce que
  la fonction écrit, y compris ses lignes d'affichage : la sonde rend vide par CAPTURE, pas par
  absence. Même famille : un `or []` transforme un refus 403 en liste vide.
- **Un heredoc bash n'existe pas en PowerShell.** `python - <<'PY'` est une erreur de parse :
  écrire le script dans un fichier.
- **Compter les résultats ne suffit pas.** Vérifier les invariants sur la SOURCE, jamais sur la
  projection. Un delta nul ne distingue pas « rien à faire » de « rien n'a marche ».

# Le compte honnête, en sortie

Toujours « X sur Y », avec la liste nominative et datée du reste, et la COUVERTURE de
l'inventaire lui-même. Mesure fondatrice : l'inventaire des 16 sessions couvrait **42 des 109
fichiers réellement bougés dans la fenêtre, soit 38,5 %**. Publier les fronts sans publier ce
38,5 % aurait fait passer un inventaire partiel pour une carte complète.

# Compose, ne double pas

`parallelisation-write-scope` porte les 9 gestes du DÉCOUPAGE et reste la référence du geste G9. [CORRIGÉ le 07/12/2026 : `parallelisation-write-scope` porte 11 gestes déterministes ; source : `skills/parallelisation-write-scope/SKILL.md`, section « Le protocole : 11 gestes déterministes »]
`cycle-rigoureux-verification` porte la rigueur pré-prod. `registre-de-chantier` porte l'état et
les revendications entre sessions. `rappel-archive` porte la fouille à rebours. `bascule-reprise`
porte le paquet de passation. Cette compétence ne fait qu'une chose : transformer N handoffs en
une carte prouvée et un découpage mesuré.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « méga fusion », « mégafusion », « fusionne les sessions », « consolide les handoffs » (transcrit « consolide les andeauffes », « les hand off »), « la carte de la vague », « convergence ». Un « handoff » déformé se résout au plus proche phonétiquement, sans question.
- **Sortie à l'oral.** Ni la carte prouvée, ni le tableau des collisions, ni les chemins de handoff, ni les sha ne sont lus. La carte et le gabarit partent côté machine (fichier de synthèse daté, bus) ; la voix dit trois choses : combien de sessions fusionnées, combien de fronts prêts, et où lire la carte.
- **Pas d'autorisation.** Ne pas demander « je lance la fusion ? » ni « je lance les fronts ? » : la phase APRÈS (A1, un fil s'exécute, il ne se pose pas) vaut en vocal comme à l'écrit.
- **Travail de fond.** Les 14 unités de mesure et les 5 gestes d'exécution sont longs (extracteur, auditeurs en lecture seule, preuve contre origin et contre le disque) : ils partent entiers à un ouvrier côté machine (compétence `spawn-cli-autonome`), qui fusionne, lance les fronts, commite et notifie. La voix annonce en une phrase ce qui part et rend la main.
- **Limite de l'outil d'attente.** Ne jamais prévoir « j'attends les auditeurs puis j'écris la carte » : après expiration de l'attente, seules les lectures marchent. L'ouvrier écrit la carte lui-même ; la voix ne fait que la LIRE ensuite et en résumer le compte honnête.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
