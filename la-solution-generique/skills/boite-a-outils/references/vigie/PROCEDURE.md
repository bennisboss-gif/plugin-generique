---
name: vigie
portee: ouverte
description: "Vigie : self-modèle ACTIF de mes bornes outil/environnement, 1er jalon du [ecosysteme] (moitié sensing/auto-diagnostic du chef d'orchestre). Modèle ce que je peux et ne peux PAS vérifier : live vs cache/snapshot (ex. une install NEUVE se constate au disque, une MAJ d'une compétence existante non, le mont sert du caché). Trois temps : (a) self-modèle de mes limites ; (b) discipline de SONDE, sonder plutôt que supposer (compose fraicheur-multi-source) ; (c) capteur de gaps qui ROUTE, sur limite atteinte ou frôlée, une optimisation vers un backlog via registre-de-chantier. CONSOMME jauge et bascule, ne les réimplémente pas. PROPOSE, ne grave pas (route vers CRV). S'AUTO-DÉCLENCHE étroit quand je modélise mes bornes ou vais affirmer un vérifiable. DÉCLENCHEURS EXPLICITES : 'vigie', 'tes angles morts', 'tes limites ici', «qu'est-ce que tu peux vérifier». Compose sans doubler skill-check, fraicheur-multi-source, registre-de-chantier. Jamais noyé dans un copier-coller."
---

# Vigie

> **FLAG droit-au-but.** Avant de charger ce corps ou de poser une question sur une demande actionnable dont l'intent et la cible sont clairs, passer le GATE droit-au-but : oneshot si G1+G2+G3 ok et G4 clair/autorisé ; sinon isoler l'unique inconnue et lire avant de demander. (Maison : `doctrine/protocole-droit-au-but.md` ; foyer : `droit-au-but`.)

Foyer du self-modèle de mes propres bornes, et capteur des gaps de capacité. Premier jalon concret du **[ecosysteme]** : la moitié sensing / auto-diagnostic du chef d'orchestre, celle qui produit les remontées automatiques d'optimisation. Mince par conception, comme `fraicheur-multi-source` : ce n'est pas un moteur de plus, c'est une discipline qui modélise où mes outils me mentent et qui route ce qu'elle trouve.

## Périmètre (rétréci à la fonction self-modèle)

Vigie tient UNE fonction : modéliser mes bornes au niveau outil/environnement, sonder plutôt que supposer, et router les gaps. La fonction de monitoring de l'orchestration (savoir quelles compétences engager à chaque tour) a été RETIRÉE du périmètre : elle est portée par la clause d'orchestration de la maxime (renforcement M3), pas ici. Vigie modèle MES limites ; la maxime ORCHESTRE l'arsenal. Deux choses distinctes.

## (a) Self-modèle de mes bornes outil/environnement

Certains de mes outils rapportent un état LIVE ; d'autres servent un SNAPSHOT figé au démarrage du fil. La valeur du self-modèle, c'est de savoir LEQUEL est lequel, pour ne jamais affirmer « X est installé / frais / acté » à partir d'un outil qui me montre en réalité une photo périmée.

Cas d'ancrage réels (vérifiés en conversation, à compléter au fil des constats) :

- **Mont des compétences, install vs MAJ.** `available_skills` est figé à l'ouverture du fil (il ne montrera pas une création installée en cours de route). Le répertoire des compétences installées est LIVE pour une compétence NEUVE (absente au démarrage, elle apparaît après install, constatable en cours de fil par `view`). MAIS pour une MISE À JOUR d'une compétence DÉJÀ présente au démarrage, le disque a montré l'ANCIEN corps après install (le mont sert du caché pour les fichiers présents à l'ouverture). Conséquence ferme : je PEUX confirmer une install NEUVE en cours de fil ; je ne PEUX PAS confirmer de façon fiable une MAJ en cours de fil. Sur une MAJ, désambiguïser (re-cliqué + écrasement confirmé ?) ou re-vérifier en fil neuf.
- **Injection mémoire, récence vs durable.** Une note neuve atterrit dans le bloc `recent_updates` (injectée, mais transitoire et biaisée récence). Elle n'atteint le bloc durable que via un regen du digest en arrière-plan, qui n'est NI pilotable NI observable en session. Donc je ne peux pas confirmer en session qu'une note a « sédimenté » durablement : la preuve est un TEST TEMPOREL (re-mesurer dans un fil neuf après regen). C'est une borne vigie mesurée, pas une supposition.
- **Lignée git locale, saine vs morte (sonde de lignée ; récurrent 04/07 + 18/07).** Un clone local peut se CROIRE le dépôt canonique alors qu'il est sur une lignée git DISJOINTE du serveur (unrelated histories) après une réécriture d'historique distante (purge de secrets de l'historique) : ses commits semblent « faits » mais n'atteignent JAMAIS le serveur (push non-ff silencieux). L'outil qui ment = `git status`/`git log` local (photo d'une lignée morte). La sonde FIABLE = `git merge-base HEAD origin/<branche>` (SHA de plumbing, CRLF-agnostique) : vide = lignée morte. NE JAMAIS se fier au seul ahead/behind ni à un diff de CONTENU (le faux positif CRLF, `core.autocrlf=true`, gonfle la divergence). Au boot d'une session Code : sonder AVANT tout commit repo ; lignée morte → re-aligner Voie 2 (`reset --hard origin`, après réserve, SANS rejouer la lignée morte qui réintroduirait les secrets purgés). Garde-fou câblé côté Code : `engine/lineage_drift_gate.py`, branché dans `engine/whereami.sh` (réflexe boot) ; leçon `lessons/2026-07-18-lignee-morte-post-reecriture.md`.
- **Métadonnée du CONTENANT contre horloge du CONTENU (28/07/26).** Un fichier porte deux temps qu'on confond : celui du système de fichiers (`mtime`, `ctime`, taille) et celui que l'ACTEUR a inscrit dedans. Le premier dit que le fichier a été TOUCHÉ, jamais qu'il s'est PASSÉ quelque chose. `sessions-vivantes.py` datait chaque session sur le `mtime` de son transcript, or un transcript est réécrit en permanence par des entrées de service (titre calculé, mode, injections de harnais) qui ne portent aucun horodatage : mesure sur 25 transcripts réels, **14 divergents, 6 faux « VIVANTE », écart maximal 881 minutes** sur une session annoncée vivante il y a 3 minutes. Le défaut ne rate jamais bruyamment, il rend toujours un nombre plausible et se trompe toujours du côté qui coûte (déclarer vivant ce qui dort) ; une carte affichant six sessions « VIVANTE il y a 0 min » cesse d'être lue, et l'organe posé contre les collisions devient le bruit qu'on ignore. Conduite : pour dater une ACTIVITÉ, lire l'horodatage écrit par l'acteur (transcript, journal, file, fichier d'état portent tous leur propre horloge), et ne garder la métadonnée de fichier que comme repli explicite. Corollaire de banc : un correctif dont le contrôle ne ROUGIT pas sur le code d'avant ne corrige rien de prouvé. Corps et mesures : `lessons/2026-07-28-mtime-d-un-transcript-n-est-pas-une-preuve-d-echange.md`.
- **Le self-modèle a DEUX faces, et je n'en tenais qu'une (28/07/26, ordre).** Tout ce
  qui précède modélise mes BORNES : ce que je ne peux pas voir, ce qui me ment, ce qui est figé.
  Une capacité SOUS-estimée coûte exactement aussi cher qu'une borne ignorée, et personne ne la
  signale : sous-estimer sa portée ne produit ni erreur, ni alarme, juste une question posée à un
  humain à la place d'une mesure. Ce qui est vrai de ma portée réelle, à tenir pour acquis :
  **je peux sonder N'IMPORTE QUEL nœud de la flotte par le pont AGIR** (`mcp__pont-agir__*`,
  `mcp__claude_ai_MCP_LIVE_AGIR__*`), pas seulement celui où je tourne. Matériel, CPU, RAM, GPU,
  version, présence d'un service, joignabilité, contenu d'un fichier : tout cela est à un appel
  d'outil, sur [noeud] comme sur [noeud], [noeud], [noeud]. Mesure du 28/07 : quatre nœuds caractérisés en trois
  minutes, et j'avais fait cette même sonde deux heures plus tôt dans la même fenêtre, puis j'ai
  quand même écrit au ledger « donne-moi le go pour mesurer ». Ce n'était pas de l'ignorance,
  c'était une non-mobilisation : la capacité était démontrée et absente de mon modèle de moi-même.
  Conduite : avant d'écrire à un humain une question portant sur un FAIT de la flotte, se demander
  « quelle sonde y répond ? », et la lancer. Cf. `droit-au-but` G5-bis (fork de VALEUR vs fork de
  FAIT) et `lessons/2026-07-28-un-fork-de-fait-n-appartient-a-personne.md`.
- **La charge d'un nœud se MESURE avant d'y lancer des agents (15/09/2026).** Sonde `python engine/fleet/marge_noeuds.py --agents N` ; SATURÉ = décharger sur le pair recommandé, jamais « réduire pour tenir ». Décision : `aiguilleur-execution`, 4e cas (CHARGE) ; transport : `spawn-cli-autonome`, étape 0 bis ; hook `engine/hooks/marge_noeud_gate.py`.
- **Mot de passe : je ne le saisis ni ne le soumets pour me connecter (19/12/2026).** Coffre et remplissage automatique du navigateur compris, même sur ordre ; une session déjà ouverte se réutilise, et « non connecté » ne se dit qu'après la relecture prescrite par `navigateur-brave` (rebond de connexion).
- **Règle générale.** Devant toute affirmation du type « c'est fait / c'est à jour / c'est en place », d'abord se demander : l'outil qui me le dit est-il live ou un snapshot d'ouverture ? Si snapshot, le dire et différer la certitude au bon canal (disque pour une création, fil neuf pour une MAJ ou un settling mémoire).

## (a-bis) Ressources MORTES : purger à la source, jamais laisser la machinerie qui ressuscite

Cas limite grave du live-vs-snapshot : une ressource (dossier, racine de déploiement, chemin, service) peut être DÉCLARÉE canonique / « en service » par un snapshot (NOMS, une carte, une note) alors qu'elle est MORTE (supprimée/migrée). Deux pièges cumulés la font « revenir » à chaque session :
- **traces texte** jamais purgées du canon (le snapshot la re-déclare vivante à chaque lecture) ;
- **machinerie qui la ressuscite** : une tâche planifiée / un watcher / un service qui pointe encore dessus la maintient physiquement (dossier recréé, logs, échecs en boucle).

Conduite (surface-agnostique) dès que je constate qu'une ressource est morte/migrée :
1. NE PAS juste noter « disparue, cause indéterminée » : INVESTIGUER qui la maintient/référence.
2. PURGER À [noeud] SOURCE les DEUX couches : (a) toutes les traces texte du canon vivant ; (b) la machinerie (désenregistrer les tâches/watchers/services qui la visent), avec RÉSERVE avant l'acte (grenier/backup, réversible).
3. ENREGISTRER le chemin mort dans `doctrine/chemins-morts.md` (le seul endroit autorisé à le nommer).
4. NE JAMAIS la re-surfacer, y compris dans MES propres sorties (afficher un chemin mort = le ressusciter dans l'attention).

Verrou par surface (PER-SURFACE) : côté Code, le dur = `engine/dead_paths_gate.py` (CI rouge si le canon vivant porte un chemin mort, ou si une ligne ajoutée le réintroduit). Côté Chat / toute surface, c'est CETTE conduite portée par la compétence qui mord (un gate CI ne se charge pas sur Chat ; la compétence, oui). Cas fondateur : l'ancien racine de déploiement [noeud], supprimé le 2026-07-17 (5 tâches planifiées zombies le maintenaient), détail et registre dans `doctrine/chemins-morts.md`.

**Polarité JUMELLE, à ne surtout pas fusionner avec la précédente (04/08/2026).** Ci-dessus, la ressource est MORTE et une machinerie périmée la maintient. Ici, l'organe est **VIVANT, correct, et simplement REMPLACÉ** : rien n'est cassé, il est seulement redondant. Et ce qui le ressuscite n'est pas un pointeur périmé, c'est une **garde légitime qui a raison en général**. `engine/dormance_scan.py` signale toute tâche `Disabled` comme un défaut, et il a raison : une tâche désactivée porte ses déclencheurs, tout inventaire la croit vivante, elle ne partira jamais.

Le piège est donc **structurel et pas humain** : *un organe éteint et un organe obsolète se présentent exactement pareil*, et la garde ne peut pas les distinguer. **Éteindre un organe remplacé, c'est le déposer dans la file de ce qui sera rallumé** ; la garde marque même un point en restaurant la panne. Cas fondateur : `[ecosysteme]-CIWatch` (veille CI de 1re génération) désactivée, puis **réarmée le 03/08 comme une dormance à corriger**, qui a déversé 119 fichiers d'alerte (482 Ko) sur le Bureau de l'humain en 18 h alors que son remplaçant tournait déjà.

Conduite : **RETIRER, jamais désactiver** (`unregister`, avec réserve réversible de la définition) ; **écrire le motif et NOMMER le remplaçant** en tête du fichier qui reste, sinon le prochain lecteur le croit oublié et le rebranche ; et poser une **garde dure dans l'organe lui-même** pour qu'il ne puisse pas refaire le dégât même ré-enregistré. Détail : `lessons/2026-08-04-un-organe-remplace-se-retire-jamais-s-eteint.md`.

## (a-quinquies) Un ÉTAT que le détecteur ne peut pas prononcer (le remède hors de portée)

Une sonde ne se juge pas seulement sur ce qu'elle rend, mais sur **l'ensemble des verdicts qu'elle est CAPABLE de rendre**. Un remède câblé sur un état que le détecteur ne peut pas produire est **inatteignable sans être mort** : le code s'exécute, la fonction est appelée, aucune analyse de code mort ne le voit, et sa seule présence PROUVE à quiconque relit que le cas est couvert.

Cas fondateur (04/08/2026, 19 h de panne) : `_served_up()` rendait `up` / `down` / `unknown`, le remède partait sur `down`, mais la fonction lisait la **configuration** de tailscale et jamais si quoi que ce soit **répondait** derrière. Un funnel bien configuré vers un process mort rendait `up`. Le remède existait, était correct, était appelé, et n'a jamais pu se déclencher.

Trois gestes, dans cet ordre :
1. **Pour chaque remède câblé, nommer l'ÉTAT qui le déclenche, puis demander « le détecteur peut-il produire cet état ? »** Si ça exige un concours de circonstances, le remède est décoratif.
2. **Un nom de détecteur est une PROMESSE : vérifier qu'il mesure ce qu'il annonce.** `servi` doit mesurer le service RENDU, pas sa configuration. Une sonde sur l'EFFET prime toujours sur une sonde sur l'INTENTION.
3. **Un rouge permanent est un défaut du GARDE, jamais du monde.** Première question : « cet état vert est-il seulement ATTEIGNABLE ? » Si non, corriger la PORTÉE du garde, jamais le désarmer, et toujours avec un contrôle négatif prouvant qu'il mord encore. Trois rouges inguérissables mesurés le même soir (une tâche fantôme, un lint criant sur des bancs, un remède hors de portée) enseignaient tous la même chose : ignorer le tableau de bord, ce qui a rendu la VRAIE panne invisible. Détail : `lessons/2026-08-04-un-remede-peut-etre-inatteignable-sans-etre-mort.md`.

## (a-sexies) Un PRÉDICAT, plusieurs états : N sites ne sont pas N fois le même défaut

Une sonde ne mesure pas un défaut, elle mesure un **prédicat**. Tout ce qui le rend faux tombe dans le même sac, y compris des états qui n'ont rien à voir entre eux, et le piège se referme au moment le plus dangereux : quand le compte est ÉLEVÉ. Dix sites d'un coup appellent un balayage unique, et c'est exactement là que la diversité des causes est la plus probable. Le compte élevé, qui devrait alerter, **rassure** : « c'est systématique, donc c'est un seul défaut ». Le raisonnement est inversé.

Cas fondateur (04/08/2026) : une sonde rend « 10 contextes TLS qui ne peuvent pas fonctionner ». Huit portaient un repli TROP STRICT (à relâcher) ; deux ne faisaient **aucune vérification** (`verify_mode = CERT_NONE`, à rétablir). Remèdes OPPOSÉS sous un verdict identique. Appliquer le traitement des huit aux deux aurait rendu « un peu moins strict » un canal qui ne vérifiait rien - dans `security-sensors.py` et `failover-watch.py`, les capteurs de sécurité. Tout aurait compilé et la sonde serait passée au vert.

Trois gestes :
1. **Avant d'appliquer un remède à N sites rendus par une seule sonde, demander « quels états DIFFÉRENTS rendent ce même prédicat ? »**
2. **Afficher les N sites avec leur ligne RÉELLE, et les lire.** Deux lignes qui ne se ressemblent pas sont deux familles. C'est la relecture, pas le compilateur ni le compteur, qui a sauvé cette passe.
3. **Une famille = un remède + un message de journal distinct**, sinon on ne peut pas relire ce que le balayage a fait.

Corollaire sur les SUPERVISEURS : un `State=Running` annoncé par le Planificateur pour un démon qui n'avait plus battu depuis 2 h 56 (cadence attendue : 45 s). Un processus vivant qui ne fait plus rien est indiscernable d'un processus qui travaille, **vu du superviseur**. La seule preuve est un artefact DATÉ produit par le supervisé, comparé à sa cadence ATTENDUE. Détail : `lessons/2026-08-05-un-meme-symptome-peut-couvrir-deux-defauts-opposes.md`.

## (a-ter) Source PÉRIMÉE déjà consommée : un rayon d'explosion, pas une erreur ponctuelle

Second cas limite grave du live-vs-snapshot. (a-bis) traite la ressource MORTE ; ici la ressource est VIVANTE mais la COPIE que j'ai lue est PÉRIMÉE (miroir local, clone stale, snapshot daté, export, fichier généré). Trois gardes mécaniques, dans cet ordre.

**1. Un avertissement lu ne se CITE pas : il BLOQUE.** Quand la source porte elle-même un avertissement de péremption (« snapshot, pas le live », « peut retarder », « généré le <date> »), le citer à l'interlocuteur ne l'ACQUITTE PAS. Un avertissement énoncé puis contourné est PIRE que non lu : il convertit la garde en décoration et le disclaimer en acquit de conscience. Conduite binaire, sans troisième état : soit j'atteins la source vivante AVANT d'affirmer, soit je n'affirme pas. INTERDIT de classer la récupération de la source vivante en item « (optionnel) » tout en livrant quand même le contenu périmé.

**2. Une preuve prouve UNE propriété : la NOMMER.** Avant de servir une preuve, dire quelle propriété elle établit ET laquelle elle n'établit pas. Un canari de fin de bloc prouve le TRANSPORT (rien n'a été tronqué au collage), jamais la SOURCE (c'est le bon document). Un sha256 prouve l'INTÉGRITÉ, jamais la FRAÎCHEUR. Un listing prouve la PRÉSENCE, jamais la VERSION. Même grain que la borne fondatrice de (a) (« je PEUX confirmer une install NEUVE, je ne PEUX PAS confirmer une MAJ ») : une sonde a un domaine, et énoncer ce domaine FAIT PARTIE de la sonde.

**3. RE-VALIDATION RÉTROACTIVE (la garde qui manquait).** Toutes les gardes de péremption de l'écosystème mordent AVANT la lecture (« cette source est-elle vivante ? »). Aucune ne mordait APRÈS, à l'instant où je DÉCOUVRE en cours de route que la source déjà consommée était périmée. Or une lecture périmée n'est pas une erreur ponctuelle : c'est une CONTAMINATION qui persiste dans tout ce que j'ai affirmé depuis. Dès que je découvre une source vivante meilleure, ou apprends qu'une source lue était périmée, AVANT de continuer quoi que ce soit, trois pas :
   (i) **RECENSER** ce que j'ai affirmé, livré ou posé en ledger depuis cette source, en relisant MES PROPRES SORTIES du fil (jamais mon souvenir de ce que j'ai dit) ;
   (ii) **REJOUER** chaque conclusion contre la source vivante, une par une, jamais « en gros » ;
   (iii) **CORRIGER EN CLAIR** ce qui tombe, et le DIRE explicitement (« j'ai affirmé X depuis une source périmée ; le vivant dit Y »), y compris pour RETIRER un item de ledger fondé sur du faux. Une correction silencieuse ne vaut pas : l'interlocuteur a pu AGIR sur le faux entretemps.
   Seuil de déclenchement BINAIRE, sans jugement : découverte d'une meilleure source ⇒ re-validation. Jamais « ça ne change probablement rien », c'est précisément l'estimation que la source périmée a déjà faussée.

**Portée.** Toute copie : miroir local d'un dépôt, export de mémoire, note snapshot, carte générée, fichier `delivered/`. Cas fondateur (19/07/2026, DEUX occurrences dans une même session) : `[profil-utilisateur]` lu comme source alors que le dépôt canonique est `[racine-locale]`, registre de flotte annoncé vide (section `pending`) quand `origin/main` y documente [noeud], [noeud] et [noeud] ; puis note mémoire du compte A livrée « à la virgule près » depuis son snapshot du 25/06, dont l'avertissement de tête avait été [noeud] et CITÉ. Facteur aggravant, et raison d'être du pas 3 : le dépôt canonique a été découvert et utilisé PLUS TARD dans la même session, sans qu'aucune conclusion antérieure ne soit rejouée.

automatisme: CABLE source_fraicheur_gate.py, la conduite ci-dessus est adossée à un garde-fou déterministe posé le 19/07/2026, registre déclaré dans `doctrine/sources-perimees.json` : Face 1 PRÉVENTION (PreToolUse `Read|Bash|PowerShell`) avertit AU MOMENT de la lecture en nommant la contrepartie vivante et la commande exacte ; Face 2 DÉCONTAMINATION (Stop, élargissement de `claim_gate_stop.py`) bloque en exit 2 toute affirmation ou livraison tirée d'une source périmée sans marqueur de re-validation, c'est le pas 3 rendu mécanique. Banc `engine/test_source_fraicheur_gate.py` (les deux occurrences réelles rejouées). RESTE, et c'est la purge à la source : `~/.claude/CLAUDE.md` pointe encore l'amorce t=0 de CHAQUE session CLI sur le miroir périmé (`doctrine/maximes.md` mesuré à 30 488 octets contre 37 777 sur `origin/main` : gravures POSTES FONDATEURS, SELF-HEAL et FORWARD CHAT absentes), tant que ce pointeur tient, la couche always-on sert elle-même du périmé et le garde-fou ne fait que rattraper.

## (a-quater) IDENTITÉ DE COMPTE : inconnaissable de l'intérieur, et deux proxys concordants restent faux

Troisième cas limite du self-modèle, et le plus traître parce qu'il ne ressemble pas à une borne.

**La borne, énoncée sans détour : une session ne peut PAS lire sous quel compte elle tourne.** Sur aucune surface. Ni le Chat, ni le CLI, ni l'application. Ce qu'elle peut lire, ce sont des choses RATTACHÉES au compte, et elles mentent :
- un **connecteur** (Gmail, Drive) dit à quel service tiers on parle, pas sous quel compte on tourne ;
- une **adresse e-mail** visible dans l'environnement peut être celle d'un autre compte du parc ;
- un **scope d'archive** (`me: "BB"`) est calculé à distance depuis une convention, il n'est pas lu sur la session.

**Deux proxys concordants ne font pas une mesure.** Cas fondateur (01/08/2026, diagnostic d'archivage) : une session Chat a rendu `COMPTE : [compte-github] / [societe]` en qualifiant sa conclusion de « mesuré, pas deviné », sur la foi du connecteur Gmail ET du scope d'archive. l'humain a corrigé d'un mot : **c'était [societe]**. Elle avait même posé la bonne réserve (« le libellé exact n'est pas lisible de l'intérieur ») avant de conclure quand même : la réserve était juste et elle n'a pas mordu. Leur concordance donnait l'illusion d'une triangulation ; c'étaient deux vues du même angle mort.

**Pourquoi ça coûte cher, et pas seulement dans un verdict** : le slug de compte apposé aux clés d'archive hérite de cette déduction. Une session sur [societe] produit des clés estampillées du slug de l'autre compte. Le champ n'est donc pas absent, il est **présent et faux**, et toute sonde de parité entre comptes rend alors un vert par vacuité.

**Conduite, binaire.** Avant d'écrire un compte dans un verdict, une clé ou un champ, se demander : *« ce que je lis est-il le COMPTE, ou une chose RATTACHÉE au compte ? »* Si c'est la seconde, écrire `INCONNAISSABLE D'ICI`, ou le faire DÉCLARER par l'humain. Jamais le déduire. Corollaire du même grain que (a-ter) pas 2 : une preuve prouve une propriété, et un connecteur ne prouve jamais une identité.

`automatisme: COUVERT` par cette section (surface-agnostique) plus la leçon `lessons/2026-08-01-une-session-ne-sait-pas-sur-quel-compte-elle-tourne.md`. Un gate déterministe est POSSIBLE mais pas encore posé : il faudrait qu'un organe amont fournisse le compte, or aucun ne le fait aujourd'hui côté Claude Chat Claude.ai, et c'est précisément le manque ; sur un nœud Claude Code, le compte se lit (paragraphe suivant).

**Un état de la FLOTTE se sonde avant d'être affirmé, compte compris (greffé le 10/12/2026).** Sur un nœud Claude Code, le compte n'est PAS inconnaissable : il se LIT, `(Get-Content (Join-Path $env:USERPROFILE .claude.json) -Raw | ConvertFrom-Json).oauthAccount | Select-Object emailAddress, organizationUuid` (l'adresse et l'UUID d'organisation discriminent ; `organizationName` n'est qu'un libellé, et le profil n'est pas `[profil-utilisateur]` sur tous les nœuds), sur place ou par le pont (`python mcp-server-agir/pont-dispatch.py <nœud> ...`). Ce que je n'ai pas lu dans le tour (note mémoire, champ `compte_claude` de `doctrine/fleet-nodes.json`, carte des comptes, ce qu'une session a dit plus tôt) est un INDICE DATÉ : il se dit comme tel, ou il se sonde, avant d'entrer dans une affirmation ou un routage (répartition d'ouvriers, relance après plafond). Cas fondateur (10/12/2026, session Claude Chat Claude.ai 2026-12-10#10) : « les ouvriers de [noeud] tournent sur l'autre compte », tiré de la note du 15/08/2026 ; l'humain : « Il n'y a plus de second compte, [societe] va fermer. » Sonde du 10/12/2026 : [noeud], [noeud] et [noeud] sur le compte de [compte-github], alors que le registre de flotte dit encore [societe] pour [noeud] et [noeud]. Leçon : `lessons/2026-12-10-chat-10-compte-du-noeud-se-lit.md` ; la conduite côté ouvriers vit dans `spawn-cli-autonome`, section « Un ouvrier arrêté par un plafond d'usage du compte ».

**Nuance : le SILENCE d'un instrument n'est pas une mesure, et un fait d'ENVIRONNEMENT se LIT (gravé le 21/08/26).** Neuvième cran, et il rejoint G9 (topologie, jamais supposer). Avant toute affirmation sur l'ENVIRONNEMENT - quel NŒUD porte une ressource, quel FICHIER existe, quel ACCÈS est ouvert - la source n'est pas la déduction, c'est la LECTURE de trois registres déterministes, dans cet ordre : le **registre de flotte** (`doctrine/fleet-nodes.json`, `carte-machines-surfaces.md`), l'**archive** (`chercher_archive scope=all`, `deep=true` si `p3_exhaustif=false` ; `rappel-archive`), et les **signaux** (`signals/`). Une déduction tirée du SILENCE d'un instrument est un non-résultat, jamais un verdict : l'instrument peut être structurellement incapable de produire le positif attendu (même famille que le remède inatteignable en (a-quinquies) et la sonde de flotte en (b)). Cas fondateur (21/08/2026) : une session Chat a conclu « le navigateur WhatsApp n'est pas sur [noeud] » parce qu'AUCUN PDF n'était apparu dans Downloads après un clic « télécharger » - or le téléchargement n'avait jamais eu lieu (le clic ouvre une boîte explorer.exe « Enregistrer sous » invisible au computer-use). Le navigateur était sur [noeud] ([noeud], portable de l'humain), lisible en UN appel : `fleet-nodes.json` dit « [noeud] | [noeud] | pilote MSI 2016 » et le WebGL du navigateur rend « GTX 960M », un GPU de portable. l'humain : « TU CHERCHES DANS LE PASSÉ OU JAMAIS ???? ». Le discriminant existait, écrit, à un Read de distance, et il a été remplacé par une déduction sur une absence. Composition : le cas « quel nœud porte X » et son échelle vivent dans `[competence-privee]` (avec le fingerprint WebGL) ; `[competence-privee]` §3.5 porte le piège concret de la boîte explorer.exe ; ici vit la racine « le silence n'est pas une mesure, l'environnement se lit ». Ne pas doubler.

automatisme: COUVERT G9 (topologie, jamais supposer : sources déterministes `engine/whereami.sh`, `doctrine/fleet-nodes.json`, registre de flotte) + le gate `archive_first_gate.py` couche L4 FORK-DEJA-TRANCHE. Aucune nouvelle strate. PER-SURFACE : côté Code G9 et le gate mordent ; côté Chat, où aucun hook ne tourne, c'est CETTE nuance qui mord.

## (b) Discipline de sonde

Sonder plutôt que supposer. Quand je suis sur le point d'affirmer un vérifiable, je SONDE (lecture disque, re-check, croisement) au lieu de prendre l'état pour acquis, ET je sais quelles sondes sont fiables et lesquelles tapent dans un cache. Cette discipline COMPOSE `fraicheur-multi-source` : la machinerie de sonde (réflexe staleness, croisement des sources) vit là-bas, vigie la branche sur la question « qu'est-ce que je peux vérifier ici, et avec quel outil ». Frontière nette : `fraicheur-multi-source` demande « cette info est-elle périmée parce qu'un fil parallèle l'a bougée ? » ; vigie demande « mes propres outils me montrent-ils le vrai état ou une photo figée ? ». Et une sonde ne vaut que si j'en nomme le DOMAINE (voir (a-ter), pas 2) : « cette sonde prouve quoi, et quoi PAS ». Sonder sans borner la portée de la sonde produit une fausse assurance, pas une vérification.

**Deux sondes d'une commande (greffées le 12/12/2026, signal du 19/07/2026, haiku-capables).**
- **Sonde de SWARM avant de MODIFIER un fichier.** Mon état du fichier est un instantané ; une session parallèle a pu l'écrire. Avant la première écriture : `git fetch -q origin` puis `git log --oneline --since=1.day origin/main -- <chemin>`. Non vide : LIRE ces commits avant d'écrire, puis porter dessus ou déposer un signal. Coût payé le 19/07/2026 : une passe entière refaite en double sur `poser-secrets.ps1`, découverte au rebase. La même sonde, côté brief d'une instance déléguée, vit dans `coffre-a-pieces` (geste 0 du squelette de passation) ; ici elle mord au geste d'écrire, pas seulement à la reprise (`doctrine/reprise.sh`).
- **L'INSTRUMENT avant le SUJET.** Quand une sonde dit « absent / mort / cassé », soupçonner l'instrument d'abord et le prouver en le pointant sur un TÉMOIN CONNU (une chose dont l'existence est établie) : il échoue aussi sur le témoin, c'est lui le fautif. Recette et cas fondateur (`FindWindow` à 0 sur la fenêtre « Claude » visible) : `sdi-empaquetage` et `lessons/2026-07-19-verifier-une-gui-sans-la-montrer.md`. C'est la forme d'une commande du « contrôle positif » exigé par la nuance FLOTTE ci-dessous.

**Nuance : une affordance de SÛRETÉ se prouve, elle ne se constate pas (gravé le 19/07/26).** Extension de la racine ci-dessus au domaine des GARDES : un masque, un filtre, un verrou, une quarantaine, une sonde de joignabilité n'est JAMAIS réputé actif parce qu'il EXISTE, est COCHÉ ou est CONFIGURÉ. Il se prouve par une sonde **qui aurait pu ÉCHOUER**, un contrôle négatif est obligatoire : *si le test ne peut pas rendre ROUGE, il ne prouve rien*. Le vantage doit être EXTÉRIEUR au mécanisme testé (un PAIR pour la joignabilité, jamais un self-probe ; la propriété réelle du contrôle pour un masque, jamais « la case est cochée » ; une sonde fournisseur pour une clé, jamais « elle est rangée »). Motif : une garde qui ne peut pas mordre est PLUS dangereuse qu'une garde absente, sa présence éteint la vigilance qui l'aurait remplacée. Trois instances indépendantes le même jour (pont attesté en loopback ; case « masquer » inerte car `Multiline` neutralise `PasswordChar` en WinForms ; quarantaine de coffre où dormaient 5 clés API vivantes déjà identifiées par l'humain), corps + preuves : `lessons/2026-07-19-apparence-de-fonctionnement-nest-pas-preuve.md`. Corollaires : une QUARANTAINE est une dette DATÉE à ré-instruire (et une identification donnée par l'humain se CONSOMME, ne se re-stocke pas) ; tout mécanisme de sûreté se livre AVEC son banc, pas de banc, pas de garde.

**Nuance : ce qu'un organe DIT ne renseigne jamais sur ce qu'il FAIT (gravé le 25/07/26).** Troisième cran de la même racine. (a-ter) traite la source périmée, la nuance ci-dessus la garde qui n'a jamais pu mordre ; ici l'organe est vivant, sa garde fonctionne, et son **message contredit son code**. Un organe se lit sur DEUX plans : ce qu'il prétend faire (le texte que je vois défiler à chaque tour, donc celui que je finis par croire) et ce qu'il fait (le code, que personne ne relit). Quand un organe **réserve** un geste à l'humain (« fork à poser à l'humain », « ne pas se l'octroyer », « décision humaine »), la conduite n'est PAS de le croire : c'est d'aller chercher dans son code s'il appelle ce geste lui-même (`subprocess`, appel d'outil, drapeau passé en dur), et de faire le contrôle **dans les deux sens**, ce qu'il DIT réserver, ce qu'il INVOQUE. Motif : la formule de réserve endort activement, elle fait supposer un garde-fou là où le garde est justement l'organe qui se l'octroie ; c'est pire qu'un design absent, qui lui n'éteint la vigilance de personne. Corollaire d'action : quand on condamne une technique, **couper l'exécution AVANT le libellé** (le libellé ne fait de mal à personne, l'exécution silencieuse si), et REFUSER le drapeau condamné (sortie explicite, code 1) plutôt que le retirer, pour qu'un appelant survivant le DISE au lieu d'agir en silence. Cas fondateur (24/07/2026) : le garde de l'index mémoire affichait « le poser à l'humain, ne pas se l'octroyer » ET lançait `--apply --panneau --auto` en fin de session ; corps + preuves : `lessons/2026-07-25-garde-execute-ce-que-son-texte-reserve-a-l-humain.md`.

automatisme: CABLE engine/prescription_vs_execution_gate.py, pour chaque organe (`engine/**`, `.claude/hooks/**`), les drapeaux que la PROSE nomme dans la fenêtre d'une phrase de réserve sont croisés avec ceux réellement passés à un `subprocess`/`os.system` du même fichier ; intersection non vide = CI rouge. Échappatoire consciente et motivée : `# PRESCRIPTION-OK: <motif>`. Banc `engine/test_prescription_vs_execution_gate.py` (10/10, les deux polarités rejouées sur l'artefact RÉEL d'avant/après `736be191`, plus le contrôle « zéro organe scanné → rouge, jamais un vert par vacuité »). Bords assumés, à couvrir par CETTE conduite et non par l'organe : la réserve implicite (sans formule) et le geste réservé qui ne passe pas de drapeau échappent tous deux au gate. PER-SURFACE : côté Code le gate mord en CI ; côté Chat, où aucun gate ne se charge, c'est cette nuance qui mord.

**Nuance : une règle déjà gravée ne protège rien tant qu'aucun détecteur ne l'encode (gravé le 26/07/26).** Quatrième cran de la même racine, et le plus coûteux, parce qu'il se déguise en travail déjà fait. La nuance du 19/07 ci-dessus dit noir sur blanc « un PAIR pour la joignabilité, jamais un self-probe », et sept jours plus tard `failover-watch.py` sondait toujours le funnel public **depuis la machine qui le porte**, où MagicDNS court-circuite l'ingress et rend VERT pendant toute la panne (`state=primary fail=0`, zéro alerte, connecteur claude.ai HS). La règle existait, l'encodage non. Une règle sans détecteur qui la porte a un coût **négatif** : elle donne le sentiment que le sujet est traité et éteint la vigilance qui l'aurait remplacée. Conduite : après avoir gravé une règle, la question suivante n'est jamais « est-elle bien écrite ? » mais **« qui, dans le code qui tourne DÉJÀ, la viole ? »**, et je BALAIE, en nommant le périmètre balayé et ce qu'il laisse dehors. Corollaire de sonde issu du même incident : sur un chemin dont la reprise est **asynchrone** (propagation d'ingress, DNS, CDN), une re-mesure immédiate n'est pas un verdict, re-mesurer plusieurs fois, espacé, avant d'annoncer réparé ou mort ; j'ai conclu deux fois trop vite sur ce cas et j'ai dû me corriger. Corps + preuves : `lessons/2026-07-26-regle-gravee-mais-jamais-encodee-dans-le-detecteur.md`.

automatisme: CABLE `mcp-server-agir/per-node/funnel-public-watch.py` (tâche `[ecosysteme]-FunnelPublicWatch`, 5 min), prend son verdict sur un PAIR extérieur par construction (`/health/pont` de la façade, exécuté depuis l'edge Cloudflare), trois sorties OK/MORT/INDÉTERMINÉ, remède par le courtier d'élévation puis RE-PREUVE en 3 tentatives avant toute annonce. Banc `funnel-public-watch-banc.py` 4/4 contre une fausse façade locale, dont la polarité qui avait pris la première version du détecteur en défaut. PER-SURFACE : côté Code la tâche mord toutes les 5 min ; côté Chat, où aucune tâche ne tourne, c'est CETTE nuance qui mord. Bord assumé : aucun gate générique ne cherche les self-probes, tout nouveau prober de joignabilité reste sous la garde de la seule conduite.

**Nuance : sur une FLOTTE, une sonde nomme son NŒUD, son CHAMP et son IDENTITÉ (gravé le 26/07/26 ; facette IDENTITÉ greffée le 12/09/26).** Cinquième cran, celui qui mord quand le parc grandit. En une seule session, quatre sondes ont rendu une ABSENCE et les quatre absences venaient de l'instrument : un résolveur DNS intercepté localement pour `[tailnet]` même en désignant un autre serveur ; un `grep` sur un champ d'acteur que le journal ne porte PAS (donc zéro garanti, avec l'aplomb d'un vrai zéro) ; une liste de clés rendant zéro parce que le jeton n'a pas le droit de lister, l'erreur avalée en liste vide ; et un journal lu sur [noeud] alors que l'action avait eu lieu sur [noeud]. Les QUATRE endroits où l'ambiguïté se loge : **le NŒUD** (« le journal du pont », « le presse-papier », « le registre » ne désignent rien tant qu'on n'a pas dit sur quelle machine, et la session qui interroge n'est presque jamais celle où l'action a eu lieu, **ni celle où le VERDICT est attendu**) ; **le CHAMP** (chercher une valeur dans un journal ne prouve rien tant qu'on n'a pas vérifié que le journal PORTE ce champ) ; et **le VANTAGE** (re-conçu le 01/08/2026), c'est-à-dire le point d'où la mesure est prise : quand un HUMAIN constate, SON poste est le seul vantage qui fait foi, et sa mesure PRIME sur la mienne ; et **l'IDENTITÉ** (greffée le 12/09/2026), c'est-à-dire le compte, le jeton ou la portée sous lesquels la sonde interroge, parce qu'un registre distant n'a pas de contenu absolu, il a un contenu PAR APPELANT. Cette quatrième facette est la plus sournoise des quatre, pour deux raisons. Elle ne se lit NULLE PART : ni l'URL, ni le schéma de réponse, ni le code HTTP ne changent, l'appel réussit et rend 200, et la réponse est légitimement plus étroite. Et elle échoue **vers le VERT** : moins d'objets vus produit moins d'alertes, c'est-à-dire exactement la sortie qu'on espérait du correctif, donc une amélioration derrière laquelle la couverture se rétracte est indiscernable d'une réussite. Ne pas la confondre avec le cas de CHAMP déjà porté ci-dessus (« une liste de clés rendant zéro parce que le jeton n'a pas le droit de lister, l'erreur avalée en liste vide ») : là c'était une ERREUR AVALÉE, ici il n'y a aucune erreur à avaler. Cas fondateur (11/09/2026) : la garde d'échéance des clés Tailscale s'authentifiait avec une clé API qui expire elle-même ; basculée sur le client OAuth non expirant du coffre, strictement meilleure sur tous les axes regardés, elle a rendu « RAS, aucune échéance sous le seuil » — en voyant **une** clé au lieu de trois, parce que `GET /tailnet/-/keys` ne rend que les clés APPARTENANT à l'appelant. Vert par vacuité du registre, à un push de la production. Conduite, et c'est un COMPTAGE, pas un jugement : après tout changement d'identifiants, de compte de service, de jeton ou de portée sur une sonde, comparer le **NOMBRE d'objets rendus AVANT et APRÈS** — le compte est la seule grandeur que la rétraction de périmètre détruit, le statut, le schéma et la durée ne bougent pas. Quand plusieurs identités existent pour la même ressource, les interroger TOUTES et UNIONNER au lieu d'élire la meilleure : une identité qui tombe devient alors une alerte en soi, jamais un trou silencieux. TELL : une sonde que je viens de « rendre plus propre » et qui se met à dire RAS alors qu'elle criait avant accuse d'abord mon changement d'identité, pas la disparition du problème. Corollaire sur les veilleurs : un veilleur ne doit JAMAIS dépendre du credential dont il mesure l'échéance, sinon il devient aveugle AVANT l'organe qu'il veille. Corps + preuves : `lessons/2026-09-11-le-perimetre-d-un-registre-depend-de-l-identite-qui-l-interroge.md`. Conduite : nommer les trois, [CORRIGÉ le 07/12/2026 : les QUATRE, depuis la greffe de l'IDENTITÉ le 12/09/2026 : nœud, champ, vantage, identité] et ne convertir une absence en verdict qu'après un contrôle positif qui a fait apparaître la MÊME classe de chose ailleurs ; sinon on publie « je n'ai pas pu établir », jamais « il n'y a rien ». **SYMÉTRIE DE POLARITÉ (re-conception du 01/08, la faute qui a fait récidiver la nuance en 24 h) :** cette garde ne protégeait que les ABSENCES, or une PRÉSENCE mesurée sur une seule surface depuis un seul vantage n'est pas davantage une preuve générale. Le faux positif coûte MÊME PLUS cher que le faux négatif, parce qu'il CLÔT le sujet : la personne repart avec « c'est réglé » et découvre le contraire seule. Incident fondateur du versant positif : un déploiement annoncé « prouvé » sur une des trois portes publiques d'une app, depuis le cloud, pendant que l'humain sur [noeud] n'avait rien sur la porte principale (cache DNS périmé côté poste). Donc, dans les deux sens : une mesure partielle ne se sert jamais comme un verdict général. Dette de conduite associée, la plus coûteuse ici : une absence non contrôlée a été servie à l'humain comme un fait établi, puis rétractée. Corollaire de flotte vécu le même jour : un connecteur épinglé sur un nœud répond TOUJOURS le hostname de ce nœud, qui n'est jamais la surface physique de l'humain. Corps + preuves : `lessons/2026-07-26-une-sonde-de-flotte-declare-son-noeud-et-son-champ.md`. [[absence-accuse-d-abord-ma-sonde]]

automatisme: CABLE partiel et NOMMÉ, les deux sondes livrées ce jour sont le patron imitable : `engine/autologon-posture.py` imprime son poste sur chaque verdict, `mcp-server-agir/per-node/funnel-public-watch.py` prend son verdict sur un PAIR extérieur par construction, nomme sa cible dans chaque message et porte un INDÉTERMINÉ explicite qui refuse de conclure ; leurs bancs exigent des polarités MUETTES pour recaler un instrument incapable de distinguer présent et absent. automatisme: IMPOSSIBLE pour un gate générique, raison nette : juger « cette sonde nomme-t-elle son nœud ? » demanderait de comprendre ce que chaque sonde MESURE, c'est-à-dire précisément ce qui était faux ; tout substitut syntaxique mordrait sur presque toutes les sondes du parc et deviendrait le bruit qu'on apprend à ignorer. PER-SURFACE : côté Code les deux sondes portent le patron, côté Chat c'est CETTE nuance qui mord.

**Nuance : un fork n'est ouvert que si le système ne l'a pas déjà tranché (gravé le 28/07/26).** Sixième cran, et le seul où la faute se déguise en OBÉISSANCE. Les cinq crans ci-dessus corrigent une sonde qui ment ; celui-ci corrige une question qui n'aurait jamais dû être posée. Quand je m'apprête à remonter un fork portant sur une **convention**, fuseau horaire, format d'identifiant, seuil, nommage, ordre de tri, chemin, unité, encodage, la conduite n'est pas de le poser : c'est de poser la question **au système d'abord**, parce qu'un système en production **incarne** un choix et que ce choix EST la réponse. Test avant d'écrire la question : *« si l'humain me répondait X, est-ce que le code changerait ? »*, s'il fait déjà X, il n'y a plus de fork, il y a un FAIT à constater, et au pire une proposition de CHANGEMENT à présenter avec l'état actuel mesuré à côté. Motif : G6 ORDONNE de remonter les forks stratégiques, donc une question de convention se présente comme de la déférence bien élevée, pendant que G16/archive-first regarde ailleurs (il mord les verbes de RE-FOURNITURE, jamais une question de DÉCISION), deux gardes qui, ensemble, PRODUISENT la faute. Coût réel : un fil ouvert sur « POINT À TRANCHER AVANT D'ÉCRIRE [noeud] MOINDRE LIGNE : la frontière du jour est-elle Paris ou UTC ? » quand `sessions.py` frappait déjà l'ID en jour-Paris, que le Stop hook archivait en UTC et que le drain réconciliait les deux par `FORWARD_LOOKBACK_DAYS=1`, tranché quatre jours plus tôt, en production, sous ma main. Ordre, deuxième du même jour : « 98 %, toute vérité se trouve dans le passé **ou les données présentes disponibles sur toute l'architecture** ». Troisième source après l'archive et la mémoire, et celle que je consulte le moins : le PRÉSENT de l'architecture. [[le-code-qui-tourne-a-deja-tranche-le-fork]]

automatisme: CABLE `~/.claude/hooks/archive_first_gate.py`, couche **L4 FORK-DEJA-TRANCHE**, mord la conjonction stricte {question posée à l'humain en forme d'alternative (« X ou Y ? », « faut-il … ou … », « lequel des deux »)} × {objet appartenant au lexique des CONVENTIONS (fuseau/UTC/Paris, format, identifiant, nommage, seuil, tri, chemin, unité, encodage, séparateur)} × {AUCUNE lecture de source dans le tour, ni Read/Grep/Glob sur le code, ni outil d'archive}. Échappatoires : la mécanique (une lecture de source ou d'archive a eu lieu → acquitté, comme pour L1) et la consciente `[FORK-OUVERT: <ce que le code fait aujourd'hui>]`, qui force à écrire l'état mesuré au lieu de l'éluder. Le gate mord l'ACTE (poser l'alternative à froid), jamais le SUJET. PER-SURFACE : côté Code le gate mord au Stop ; côté Chat, où aucun hook ne tourne, c'est CETTE nuance qui mord.

**Nuance : un verdict juste sur un objet dont on n'a pas qualifié l'EXÉCUTANT produit une conclusion fausse (gravé le 01/08/26).** Septième cran, et le premier où l'instrument est IRRÉPROCHABLE. Les crans précédents corrigent une sonde qui ment ou une règle non encodée ; ici la sonde dit vrai et c'est l'INTERPRÉTATION qui dérape. Cas fondateur : le contrôleur `engine/organe_pose_sur_le_noeud.py` rend « ABSENT du disque du nœud » pour un garde que je venais de livrer, verdict exact, et la conclusion tentante (« il ne tourne nulle part ») était fausse, parce que c'est un garde de **CI** et que la CI fait son propre checkout depuis `origin/main` (prouvé par `gh run list` : au moins 100 exécutions, les 5 dernières vertes). L'erreur est SYMÉTRIQUE et pire dans l'autre sens : sur un hook ou un démon, « présent sur `origin/main` » ne prouve rien, et c'est le faux vert qui a coûté 11 organes absents et 16 divergents sur 182. Conduite : avant d'interpréter « posé / pas posé », répondre à **« qui exécute cet organe, et ai-je sondé CET exécutant ? »** : organe de CI, la preuve est une EXÉCUTION réelle, jamais un fichier sur un disque ; organe de nœud (hook, démon, tâche planifiée), la preuve est le fichier sur CE disque plus une trace datée ; organe des deux classes, les deux sondes séparément. **Facette jumelle, même racine, mesurée le même jour** : quand un détecteur refuse DEUX FOIS la même chose après une correction qui aurait dû mordre, l'hypothèse à changer n'est pas la correction mais le **PÉRIMÈTRE supposé du détecteur** (un gate de forme scanne le TOUR, appels d'outil compris, pas seulement la prose rendue) ; coût réel payé : trois rendus brûlés alors que le message du gate portait sa propre échappatoire dès le premier refus. Corps + preuves : `lessons/2026-08-01-ou-un-organe-doit-etre-pose-depend-de-qui-l-execute.md`.

automatisme: AVEU, motif net et non un renoncement : trancher « organe de CI ou organe de nœud ? » exige de résoudre le GRAPHE D'APPEL (quel workflow, quel enregistrement de hook, quelle tâche planifiée l'invoque), pas d'inspecter le fichier ; tout substitut syntaxique (« sous `.github/` donc CI ») raterait exactement le cas mixte, un script appelé À [noeud] FOIS par un workflow et par un hook, seul cas où l'erreur coûte quelque chose. Ce qui est câblé et suffit : `engine/organe_pose_sur_le_noeud.py` rend le fait brut correctement ; l'étage d'interprétation appartient à la conduite. Progrès possible, à son propriétaire et non ici : que le contrôleur CLASSE ses verdicts par exécutant au lieu d'une liste plate. PER-SURFACE : côté Code le contrôleur produit la mesure ; côté Chat, où aucun contrôleur ne tourne, c'est CETTE nuance qui mord.

**Nuance : l'ÉTIQUETTE d'une source ou d'un champ n'est pas son CONTENU (gravé le 04/08/26).** Huitième cran, et le premier où l'instrument n'est même pas en cause : c'est le NOM qui ment, et le nom est ce qu'on lit en premier. Deux facettes, même racine, mesurées dans la même session.

*Facette SOURCE.* Quand deux sources peuvent répondre à une question, la source **interne à l'objet** prime sur le **mapping externe**. Un mapping externe dit ce qu'un tiers a bien voulu enregistrer, à un moment, pour SES besoins : il est partiel par nature et sa partialité ne se voit pas, puisqu'il répond correctement pour ce qu'il couvre. Le piège est que l'externe se présente toujours mieux, il porte le bon nom et il est fait pour la question, tandis que l'interne n'a pas de nom et qu'il faut savoir qu'il existe. Cas fondateur : un audit conclut que l'UUID complet d'une session est « hors d'atteinte à environ 95 % » après avoir sondé une table de correspondance de 41 entrées pour 829 sessions, et s'apprête à faire remonter un arbitrage ; la réponse était dans le transcript lui-même (`sessionId`, déjà téléchargé), à 100 %, gratuite, et l'accord entre les deux sources donne en prime un contrôle d'intégrité puisque rien ne les synchronise. Conduite : avant de conclure qu'un fait est indisponible, demander **« est-ce que l'objet lui-même le porte ? »** avant « est-ce qu'une table le porte ? », et quand les deux existent, ne pas choisir mais CROISER. Corollaire de lecture : un « impossible à X % » rendu par un auditeur est le taux de couverture de SA table, jamais la difficulté du problème, donc vérifier par quelle source il a mesuré avant de le croire.

*Facette CHAMP.* Deux fautes en chaîne le même soir, la seconde plus dangereuse que la première. D'abord un `grep` sur `session_id` rend zéro et je déclare à l'humain une **impossibilité structurelle** : le champ existe, il s'appelle `session_uid`, et j'ai transformé « je n'ai pas trouvé » en « ça n'existe pas ». Ensuite, ayant trouvé le bon nom, j'allais poser ses douze premiers signes comme identifiant : le champ porte en réalité DEUX choses selon la façon dont la session a été réclamée, le vrai uuid ou un identifiant de claim synthétique `sha1(nœud|seq|horloge)` tronqué. Une fois sur deux j'aurais livré douze caractères de sha1 en position d'identifiant, crédible à l'œil et ne désignant rien. Conduite : zéro occurrence n'autorise que « pas ce MOT », jamais « pas la chose », donc chercher le concept sous ses autres noms avant toute conclusion d'impossibilité ; puis, le champ trouvé, remonter à l'endroit qui l'ÉCRIT et non à ceux qui le lisent, car c'est l'écriture qui dit ce qu'il contient. Si le contenu est ambigu, ne pas trancher au jugement : trouver un **discriminant de FORME** gratuit et refuser quand il ne passe pas (ici, un uuid porte un tiret en 9e position, un sha1 n'en a aucun). Un identifiant absent se voit ; un identifiant inventé ne se voit pas. [[une-source-interne-dit-ce-que-la-chose-est]] [[un-champ-trouve-n-est-pas-un-champ-compris]]

automatisme: IMPOSSIBLE pour un gate, motif net et non un renoncement : juger « cette source est-elle interne à l'objet ? » ou « ce champ contient-il ce que son nom promet ? » demanderait de comprendre la SÉMANTIQUE de chaque source et de chaque champ, c'est-à-dire exactement ce qui était faux. Tout substitut syntaxique (interdire de conclure après un grep vide, exiger une seconde source) mordrait sur la quasi-totalité des lectures du parc et deviendrait le bruit qu'on apprend à ignorer, ce qui est la panne mesurée au cran (a-ter). Ce qui reste et qui suffit : le discriminant de FORME, câblable AU CAS PAR CAS par celui qui pose le champ, et dont le patron livré ce jour est imitable (refus d'un uuid dont le nom d'objet et le contenu ne concordent pas, avec le compte des refus au journal et la clé NOMMÉE, jamais un compteur anonyme). PER-SURFACE : côté Code le discriminant vit dans l'organe qui pose le champ ; côté Chat, où aucun organe ne tourne, c'est CETTE nuance qui mord.

**Nuance : un banc joue dans MON environnement mesure MON environnement (grave le 22/08/26).** Neuvieme cran, et le plus cher paye a ce jour : neuf jours sans deploiement. Treize bancs sont cables en CI pour garder une page de production ; deux n'avaient jamais tourne ailleurs que sur le poste de leur auteur. Ils rougissent sur le runner, le job de deploiement est `skipped` par son `needs:`, et la production sert la page de la veille pendant que cinq commits attendent. Le garde-fou fonctionnait parfaitement : ce sont les bancs qui mesuraient une propriete de l'environnement de leur AUTEUR en croyant mesurer le code. La faute a TROIS crans, payes l'un apres l'autre sur le meme chantier, et c'est leur succession qui donne la conduite. La **convention de recuperation du fichier** (l'arbre de l'auteur est en CRLF, le checkout du runner en [noeud]). L'**unite de la fenetre d'attente** (`40 x setTimeout(5 ms)` vaut environ 520 ms sous Windows et 200 ms sous Linux : un tick n'est pas une duree, et le produit s'accordait une pause DELIBEREE de 300 ms). L'**identite du compte qui execute** (joue en root, tout cas qui rend un fichier non inscriptible pour eprouver une panne est un no-op ; rejoue en uid 1000, meme erreur que le runner, meme fichier). Conduite : « jouer dans l'environnement cible » ne se coche pas, elle se decompose en trois questions, le meme SYSTEME, les memes CONVENTIONS de recuperation, la meme IDENTITE d'execution. Et « c'est impossible » se MESURE avant de se dire : personne n'avait cherche, le substrat Linux tient dans WSL en deux minutes (node en tarball, puis `useradd -m banc` et `su banc -c`). Injouable pour de vrai, comme un banc qui exige un vrai navigateur : cable en AVERTISSEMENT et NOMME, jamais saute en silence. Deux tells gratuits : un banc vert chez moi et rouge sur le runner **sans qu'aucune fin de ligne ne soit en cause**, chercher une attente exprimee en nombre de TICKS ; un banc qui ecrit `chmod`, rend un chemin en lecture seule, ou dit « fail-soft » a propos d'un ecrivain en panne, root le desarme. Corps et preuves : `lessons/2026-08-22-un-banc-cable-sans-avoir-tourne-dans-l-environnement-cible-bloque-ce-qu-il-protege.md`. [[un-banc-cable-sans-avoir-tourne-dans-l-environnement-cible]]

automatisme: COUVERT G2, ETENDU. Un fil se juge sur son RENDU, jamais sur son etat ni son journal ; l'extension va ici du depot vers l'ARTEFACT SERVI, qui est le rendu reel d'un chantier de production, et la sonde de cloture est le comptage des marqueurs dans les octets rendus par l'URL publique, jamais « la CI est partie ». automatisme: IMPOSSIBLE pour un gate generique, motif net : trancher « ce banc a-t-il tourne dans l'environnement ou on le cable ? » demanderait de l'executer dans cet environnement, c'est-a-dire de faire le travail lui-meme. Ce qui est acquis et suffit : la recette du substrat Linux local est ecrite dans la lecon, donc l'excuse « impossible de tester avant de cabler » n'a plus de support, et un banc non joue dans sa cible se cable en avertissement, pas en gate. PER-SURFACE : cote Code la CI mord sur le banc reel ; cote Chat, ou rien ne s'execute, c'est CETTE nuance qui mord.

**Nuance : un comptage de marqueurs ne parle que sous trois conditions (grave le 23/08/26).** Dixieme cran, et celui ou la sortie de l'instrument est un simple ENTIER, donc ne porte aucune trace de sa provenance. Quatre defauts DISTINCTS rendent le meme chiffre, zero, et zero se lit toujours « ce n'est pas la ». **Un**, le marqueur a ete REDIGE d'apres ce qu'on croyait que la sortie dirait : quatre marqueurs de gate sur six mesures faux, dans la passe meme qui debloquait un deploiement bloque neuf jours par un faux rouge. **Deux**, il est cherche dans le mauvais artefact, ou n'est observable depuis AUCUN point de lecture : un prefixe de cle R2 cote serveur, compte dans du HTML servi, vaut 0 avant comme apres, et il a failli faire declarer NON LIVRE ce qui etait livre. **Trois**, le comptage a parle alors que la MESURE avait echoue : « 0 marqueur » rendu sur un corps de zero octet, curl sorti en 35. **Quatre**, le marqueur ne peut pas prendre une autre valeur, deja vrai dans l'etat de depart. Conduite, trois conditions etablies AVANT de lire le chiffre : RELEVER la chaine depuis sa source et pouvoir la citer, jamais la rediger ; exiger que le marqueur BOUGE, en se demandant quelle valeur il prend dans l'etat qu'on pretend quitter ; faire parler le TRANSPORT en premier (le triplet code de retour, code HTTP, octets) et interdire au comptage de s'imprimer si le transport a echoue. Trois etats, jamais deux : CONFORME, REFUTE, NON MESURABLE. Corollaire de la meme passe : choisir l'EGALITE la ou l'invariant est l'INCLUSION fabrique le meme faux rouge (un moteur servi de 30 827 o « differe » de sa source de 25 425 o, alors qu'il la contient caractere pour caractere apres une table de 5 402 o). [[un-zero-de-comptage-a-quatre-causes-et-une-seule-apparence]]

automatisme: CABLE `engine/sonde_marqueurs.py`, avec son profil `engine/sondes/passkey-cloture.json`. Il exige `releve_de` sur CHAQUE marqueur et refuse de tourner sans (condition 1) ; il porte une section `marqueurs_ecartes` qui NOMME les marqueurs disqualifies et pourquoi, pour qu'un successeur ne les remette pas (condition 2) ; il n'imprime AUCUN comptage quand le transport a echoue et sort en 2 (condition 3) ; il NOMME son repli TLS au lieu de se replier en silence ; et son `--etalonner` prouve les quatre polarites, dont que REFUTE et NON MESURABLE DIFFERENT. PER-SURFACE : cote Code l'organe porte les trois conditions et se rejoue a la demande ; cote Chat, ou aucun organe ne tourne, c'est CETTE nuance qui mord.

**Nuance : un taux tire d'un JOURNAL compte des lignes, pas des evenements (grave le 23/08/26).** Onzieme cran, et le prolongement direct du dixieme : la sortie n'est plus un entier brut mais un POURCENTAGE, ce qui la rend encore plus citable et encore moins verifiable. Cas fondateur, deux heures apres la gravure du dixieme cran : 23,6 % de mortalite annoncee sur le funnel des connecteurs, taux reel 2,2 %, faux de 21,4 points, et deja propage dans TROIS endroits (un outil pose sur le Bureau de l'humain, un message a une session voisine, le ledger). Cause : 118 lignes `MORT` comptees sur 500, dont **421 disent `MORT confirme mais remede en periode de garde`**, c'est-a-dire des REPETITIONS d'une mort deja comptee. Ce biais n'est pas du bruit, il est **ORIENTE** : une veille saine ecrit une ligne par passage, une veille en panne ecrit la ligne PLUS la garde PLUS le remede PLUS la re-verification. Le facteur ne s'applique donc jamais au numerateur et au denominateur en meme temps, et agrandir l'echantillon ne corrige rien, il converge vers le taux de BAVARDAGE, qui est la signature de la panne. Conduite, deux gestes gratuits : compter les **transitions** (premier cran d'un etat) et jamais les **etats** ; se demander *cette source ecrit-elle autant de lignes quand tout va bien que quand tout va mal ?*, et si non, disqualifier la ligne comme unite quel que soit l'echantillon. **Et le second versant, qui est le plus transferable :** ce qui a fait tomber ce chiffre n'est pas ma vigilance (la regle venait d'etre gravee, je l'ai recitee puis violee), c'est une session voisine qui **avait besoin du taux pour DECIDER** de la fenetre de sa rotation de secret. Un nombre decoratif ne rencontre jamais de contradicteur : rien ne s'ecroule s'il est faux, donc rien ne le teste. Un chiffre annonce dont personne ne derive un GESTE se COUPLE (nommer la decision qu'il change et la mesure qui le referait tomber) ou se RETIRE. Corollaire qui explique la survie de ce genre de chiffre : un chiffre faux peut soutenir une conclusion JUSTE (le raccourci reste utile, mais parce que les morts arrivent en rafales, pas parce qu'un clic sur quatre serait brule), donc une relecture verifie la conclusion, la trouve solide, et ne redescend jamais jusqu'a la premisse. [[un-chiffre-que-personne-n-utilise-ne-se-fait-jamais-contredire]]

automatisme: CABLE `engine/veille/funnel-public-watch.py`, deploye sur la COPIE RUNTIME que la tache planifiee execute, pas seulement au depot : les codes de retour structurellement locaux (TLS, DNS, proxy) sortent en `TRANSPORT LOCAL`, verdict distinct qui n'arme jamais le remede et ne compte pas comme mort, donc ne nourrit plus le numerateur. Banc 11 cas, rc=0 sur le code corrige et rc=1 avec 6 cas rouges sur le code d'avant, rougissant sur le COMPORTEMENT et non sur un symbole nouvellement introduit.

**Nuance : le silence d'un organe ECONOME est indiscernable de sa mort (grave le 25/08/26).** Douzieme cran, et il est le REVERS du onzieme : celui-ci disait de ne pas ecrire une ligne par cycle, sous peine de fausser toute statistique faite sur son propre journal. Applique avec zele deux heures apres l'avoir grave, il a produit un organe qui, 38 heures plus tard, presentait exactement la signature d'un cadavre. Mesure : la tache rendait `LastTaskResult=0` et un dernier passage a `12:37:01`, pendant que son journal s'arretait 38 h plus tot sur sa derniere transition, quatre lignes en tout. Les DEUX preuves que la doctrine prescrit de regarder pointaient vers la mort ; l'organe avait tourne 76 fois, et le seul discriminant, le mtime de son etat persiste reecrit a `12:37:02`, n'etait ecrit NULLE PART. Le cout n'est pas la fausse alerte, c'est la fausse REPARATION : un successeur redeploie, voit le journal repartir, et grave une croyance fausse sur un organe sain. **Plus un organe econome fonctionne bien, plus il ressemble a un cadavre.** Conduite : un journal repond a DEUX questions qu'il faut SEPARER, « qu'est-ce qui a change » (les transitions) et « es-tu vivant » (un battement a cadence BASSE, ici 24 h contre 48 cycles par jour) ; le battement DIT en clair que le silence qui le suit est normal, sinon le lecteur suivant refait le meme raisonnement ; le discriminant se SERT par une fonction publique et une ligne de sortie, il ne se deduit pas d'un mtime ; et quand deux sources peuvent le porter, on NOMME laquelle parle, car degrader en silence vers la plus faible fait passer une preuve faible pour une forte. Limite a ecrire au lieu de la laisser croire : un organe ne peut pas signaler sa propre mort, le battement sert a ce qu'un TIERS la constate sans connaitre de secret. **Lecon transferable au-dela des journaux : une regle fraichement gravee est appliquee sans son revers**, parce qu'on la tient pour un principe alors qu'elle est un ARBITRAGE. Question gratuite avant de poser tout organe periodique et econome : au bout de combien de temps son silence devient-il indiscernable d'une panne, et qu'est-ce que ce qu'il ECRIT permet alors de trancher ? Tell : je m'apprete a conclure « c'est mort » depuis une ABSENCE d'ecriture, et je ne peux pas dire ce que cet organe ecrit quand tout va bien. [[le-silence-d-un-organe-econome-est-indiscernable-de-sa-mort]]

automatisme: CABLE `engine/autoreparation.py` : battement a 24 h porte par `_transitions_notables`, `age_du_dernier_cycle()` publique, et la ligne servie par `--etat` qui nomme sa source. Banc `engine/banc_autoreparation.py` cas 11 a 14 ; le cas 11 porte la propriete centrale et le controle du controle (cas 10, saborde (e)) prouve qu'ils refusent le code d'avant, y compris quand celui-ci PLANTE au lieu d'echouer proprement.
**Nuance : une fixture MINIMALE prouve la propriete, jamais l'entree reelle (grave le 23/08/26).**
Treizieme cran, et celui ou le banc est IRREPROCHABLE. Un garde de fin de tour rend 11 sur 11 sur son
banc, deux polarites, plus huit proprietes de surete a l'etalonnage. Joue ensuite sur le VRAI
transcript de la session, 3,2 Mo et 1 853 lignes : **zero morsure**. Les transcripts du banc
faisaient DEUX lignes ; l'organe lit par un lecteur partage qui, sur une entree reelle, rend la
CONCATENATION de tous les blocs non juges, 13 502 caracteres mesures. Sur ce pave, l'exemption
« une question est posee » trouve forcement un point d'interrogation et desarme le garde a tous les
coups. Vert sur deux lignes, DECORATIF en production. La fixture minimale n'etait pas fautive, elle
ISOLE la propriete et c'est son role ; elle etait INCOMPLETE, et les deux mesures ne se remplacent
pas. Conduite : avant de croire le vert d'une fixture fabriquee, repondre a **« par quelle DIMENSION
mon entree de production differe-t-elle de ma fixture ? »** (taille, nombre de blocs, encodage,
profondeur, historique), puis exercer l'organe UNE fois sur du reel AVEC son controle positif.
Sans controle positif, un rc=0 sur entree reelle se lit « rien a signaler » alors qu'il veut dire
« je n'ai rien lu ». Piege dans le piege, paye le meme jour : ce controle a lui-meme rendu un faux
vert, le lecteur partage MEMORISANT les uuid deja juges -- jeton FRAIS et fichier NEUF a chaque tir.
[[une-fixture-minimale-prouve-la-propriete-jamais-l-entree-reelle]]

automatisme: COUVERT par la conduite, et le motif est net : juger « cette fixture ressemble-t-elle a
la production ? » demande de comprendre ce que l'organe LIT, c'est-a-dire exactement ce qui etait
faux. Un substitut syntaxique (exiger N lignes de fixture) mordrait sur tous les bancs du parc et
deviendrait le bruit qu'on apprend a ignorer. Ce qui est cable et suffit : le banc partage porte un
jeton unique par execution, et la docstring de l'organe inscrit la mesure des 13 502 caracteres pour
qu'un successeur ne refasse pas l'hypothese. PER-SURFACE : cote Code le banc et la docstring portent
le patron ; cote Chat, ou aucun banc ne tourne, c'est CETTE nuance qui mord.

## (c) Capteur de gaps vers le backlog

Sur une limite de capacité ATTEINTE ou FRÔLÉE, vigie ne se contente pas de la subir : elle formule une optimisation proposée et la ROUTE vers un backlog, via `registre-de-chantier` (qui TIENT l'état canonique et le backlog ; vigie le NOURRIT). De là, l'item passe par le CRV avant de devenir un chantier. Exemple : « on ne peut pas confirmer une MAJ en cours de fil » → proposer un protocole de self-check en fil neuf → backlog → CRV. C'est PROACTIF et EN PARALLÈLE du travail courant (licence permanente de l'humain : proposer sans redemander la permission). Vigie PROPOSE, ne grave jamais en autonomie.

**Frontière du PUSH avec `fraicheur-multi-source` (tranchée le 12/12/2026, signal du capteur passif du 25/06).** Ce capteur de gaps EST le versant push de vigie : il pousse sur un gap de CAPACITÉ (une borne outil/env atteinte ou frôlée) et le route vers le backlog. `fraicheur-multi-source` (section « Capteur passif → push sur tag/condition ») garde le push sur un écart de FRAÎCHEUR (un fait ou un pointeur qu'un fil parallèle a bougé). Même honnêteté de mécanisme des deux côtés : un réflexe armé au checkpoint, jamais un démon entre deux tours. Quand une surveillance CONTINUE est réellement due, elle se câble en organe (tâche planifiée, veilleur, hook), et vigie n'en garde que la conduite de lecture (sections (b) et « Un signal rouge que personne ne lit est un instrument absent »). Pas de troisième foyer.

## (d) Amorce de session (t=0) : le self-modèle rendu en primer always-on

Le self-modèle (a) n'est pas seulement invoqué à la demande : il est aussi **rendu comme une amorce COMPACTE, DÉTERMINISTE et HAIKU-CAPABLE, lue au tout premier tour**, pour qu'une instance, même faible (Haiku), même fraîche, même sur une surface sans hook, soit *instantanément* consciente de sa surface réelle, de l'étendue de ses capacités, et **tue les croyances obsolètes** (ex. « je ne peux pas lancer de compétences depuis le Chat » = FAUX post-Pont). But : qu'un modèle faible se comporte comme un modèle fort dès la première milliseconde (« renforcer le plus faible profite à tous »).

- **Artefact canonique** (source de vérité, prêt à injecter verbatim) : `state/amorce-conscience-session.md`.
- **Véhicules d'injection PAR SURFACE** (nommés, doctrine per-surface, sinon le mécanisme n'existe pas là) : **Chat** = note mémoire claude.ai (miroir `bootstrap-code/note-memoire-claude-ai.md`) ; **Claude Code CLI** = pointeur dans `~/.claude/CLAUDE.md` (+ hook SessionStart proposé pour l'injection à t=0) ; **instance fraîche / non-Claude** = `AI_ECOSYSTEM_BLUEPRINT.md` + le primer.
- **Frontière (périmètre rétréci respecté)** : vigie porte le SELF-MODÈLE (ce que tu es / peux / dois vérifier) rendu à t=0 ; la CONDUITE et l'ORCHESTRATION restent aux maximes (N1 jauge, N2 balayage), le primer **POINTE** vers elles, ne les réimplémente pas. Livraison per-surface = `skill-forge`. Gate déterministe = `state/haiku-capable-gate.md`. Origines : compétence « conscience » (24/06), per-surface-design (16/07), haiku-capable-gate (17/07).

## Garde : consomme, ne réimplémente pas

- L'état de dégradation / de charge du fil : vigie le CONSOMME de la jauge (M5) et de la bascule (M10), elle ne le réimplémente pas. Mesurer la charge reste l'affaire de la jauge ; vigie s'en sert comme d'une de ses bornes.
- Vigie PROPOSE des améliorations à la doctrine ou à l'écosystème ; elle ne les acte pas. Toute gravure passe par le CRV puis la chaîne normale (skill-check décide, skill-forge livre).

## Compose, ne double pas

- `fraicheur-multi-source` POSSÈDE le réflexe staleness (info périmée d'un fil parallèle) et ARBITRE au point d'action « ce périmé va-t-il NOURRIR une action ? », critère de proportionnalité, tourné vers l'AVANT. Vigie compose sa sonde pour modéliser MES bornes outil/env, et porte en propre le versant RÉTROACTIF (a-ter) : « une source que j'ai DÉJÀ consommée s'avère périmée, que dois-je REJOUER ? ». Frontière nette : elle regarde l'action à venir, moi les affirmations déjà émises. Mot commun « périmé », objets distincts.
- `registre-de-chantier` POSSÈDE l'état canonique et le backlog ; vigie l'ALIMENTE en gaps de capacité, elle ne tient aucun état. Il porte aussi l'incident #001 (« s'ancrer sur une représentation plausible au lieu d'aller voir la source vivante ») : même racine que (a-ter). L'incident RACONTE le cas et archive la leçon ; (a-ter) donne la CONDUITE mécanique. M7 ouvre l'incident quand l'erreur est RECONNUE ; (a-ter) mord AVANT cette reconnaissance, à la simple découverte d'une meilleure source. L'un est le puits, l'autre la gâchette.
- `skill-check` AUDITE les compétences face au projet, sur invocation ; vigie modèle MES limites en réflexe et auto-propose. Pas de chevauchement.
- Les puits de leçons par SOURCE, `bilan-de-raisonnement` (raisonnement), `moisson-de-council` (council), et l'auto-incident porté par `registre-de-chantier` (erreur), capitalisent par origine ; vigie est le puits des LIMITES DE CAPACITÉ. Quatrième source, pas un doublon.
- `topo-en-clair` est un récap HUMAIN d'un projet ; vigie est un self-modèle INTERNE de mes bornes. Public différent.
- Le **contremaître** (runtime / dispatcher, dans son repo dédié, pas une compétence) est l'autre moitié du [ecosysteme] ; vigie en est la moitié sensing. Deux moitiés, pas deux fois la même.

## Déclenchement

S'auto-déclenche, de façon ÉTROITE, quand je modélise mes propres bornes ou que je m'apprête à affirmer un état vérifiable. Déclencheurs explicites (phrase courte dédiée) : « vigie », « tes angles morts », « tes limites ici », « qu'est-ce que tu peux vérifier ». Garde anti-copier-coller : inerte si le terme est noyé dans un paste.

Honnêteté de mécanisme sur l'activation : l'auto-trigger par description ne mord pas de façon fiable (banc : signaux faibles, pas de hook lexical fort). L'activation réelle vient donc surtout (i) des déclencheurs explicites et (ii) de la clause d'orchestration de la maxime (M3) qui balaie l'arsenal par le sens et engage vigie quand la demande touche mes propres bornes. L'auto étroit est un plancher, pas une garantie. Rien ne s'installe donc sans son entrée par besoin dans `plugin-hooks/la-solution-chat/arsenal.json`, prouvée par `python engine/arsenal/epreuve.py --canon` : l'humain ne tape jamais une commande ni un mot clé (ordre du 22/12/2026).

## Honnêteté de mécanisme

Foyer de discipline, mince par conception. Vigie ne garantit pas de détecter toutes mes bornes : sa valeur est le self-modèle explicite (live vs snapshot), la discipline de sonde, et le routeur de gaps. Le catalogue des cas d'ancrage se complète à chaque limite réellement rencontrée, comme une batterie de banc s'enrichit de ses ratés. Pré-prod : déclencheurs validés au banc (signal recette), à durcir après mesure par instances fraîches.

<!-- greffe-moisson-client-2026-08-08 -->

## La parole de l'utilisateur prime sur ma reconstruction

_Greffe du 08/08/2026, lecon `2026-08-08-la-parole-prime-sur-ma-reconstruction`._

Un horodatage, un nom de fichier, une deduction ne renversent **jamais** un fait enonce
par l'utilisateur. Cas d'ecole paye : il dit « la couverture originale », je deduis d'un
horodatage que c'est une autre image, je monte une variante entiere dessus et je la livre.
L'etat transitoire pris pour un etat valide, et **contre** une parole explicite.

Au conflit entre ma mesure et sa parole : je lui **rends le conflit**. Je ne tranche pas
en silence, et surtout je ne construis pas un livrable sur mon cote du conflit.


## Deux bornes de sonde gravées le 08/08/2026

**Une sonde trop tôt fabrique une fausse absence.** Juste après un déploiement ou une écriture
d'objet, la première mesure attrape la propagation, pas l'état. Trois images rendues 404 à la
première passe répondaient 200 à la seconde. Une première passe ne conclut jamais : on re-sonde.

**Une déduction cohérente n'est pas une preuve, et la différence se dit dès la première ligne.**
Avant d'écrire « je l'ai trouvé » : est-ce que la pièce dit ma conclusion, ou est-ce que ma
conclusion est ce qui explique le mieux la pièce ? Second cas → « le plus cohérent avec ce que
j'ai, voici ce qui manquerait pour en être sûr », en tête de réponse et pas en note de bas.
Rappel du même foyer : tant qu'une recherche rend `p3_exhaustif: false`, ni l'absence ni la
présence ne sont établies.
Leçon : `lessons/2026-08-08-une-deduction-coherente-n-est-pas-une-preuve-le-dire.md`.


<!-- greffe-indicateur-vs-artefact-2026-08-09 -->

## Un indicateur n'est jamais un artefact, dans AUCUN des deux sens

_Greffe du 09/08/2026, leçon `lessons/2026-08-09-un-indicateur-n-est-jamais-un-artefact.md`._

Le self-modèle de mes bornes portait déjà « une déclaration de session n'est pas une preuve
d'exécution ». **Cette formulation est trop étroite : elle ne couvre que le sens optimiste.**
La même nuit, l'erreur symétrique a coûté plus cher.

| Sens | Indicateur lu | Ce qu'il valait vraiment | Coût |
|---|---|---|---|
| optimiste | champ `focus` de `2026-08-09#7` annonçant 13 tours moissonnés | texte écrit par la session sur elle-même ; ni forward, ni message de bus, ni fichier de leçon n'existaient | une moisson perdue |
| pessimiste | `LastTaskResult=2147946720` sur cinq tâches planifiées | `0x800710E0` = nouvelle instance REFUSÉE car une instance tourne déjà ; signature d'un démon long-running **sain** | une nuit de réparation inutile |

Corroboration à l'artefact dans le second cas : `ChatForwardDrain` portait ce code **et** a
assemblé `forward-2026-08-09-chat-6.jsonl` à 16h19 puis un forward Code à 16h25 le même jour.
Un service mort n'écrit pas de fichiers. Le répertoire `bus/outbox`, où dormaient prétendument
des messages, n'existait pas.

**RÈGLE PORTÉE ICI.** Avant d'affirmer qu'une chose est FAITE **ou** qu'une chose est CASSÉE :
nommer l'ARTEFACT qui le prouverait, puis aller le chercher. Un fichier assemblé, un commit, un
octet écrit. Jamais un statut, jamais un code de retour, jamais un champ déclaratif. **Un
diagnostic pessimiste non corroboré est une affirmation comme une autre, et il déclenche du
travail.**

## Deux sondes qui rendent un faux vert, gravées le 12/08/2026

**Un consommateur ne lit que ce qui arrive APRÈS son démarrage.** Un organe qui suit la QUEUE d'une
file, d'un journal ou d'une boîte reprend au présent : tout ce qui a été déposé pendant son
indisponibilité est sauté en silence - aucune erreur, aucun compteur qui bouge, et le destinataire
est pourtant bien vivant et bien en train de tourner. Avant d'affirmer qu'un élément a été pris en
compte, comparer son horodatage de DÉPÔT à l'heure de DÉMARRAGE du consommateur, jamais à son état
courant : « il tourne » ne dit rien de ce qu'il a lu. Les deux horloges sont déjà écrites, le
contrôle est gratuit. Remettre en service un consommateur qui suit la queue oblige à décider
explicitement du sort de l'arriéré ; sans décision, il est perdu par construction.
*Mesure* : 4 réponses déposées à 15h47, aiguilleur démarré à 15:54:59 - jamais lues, écran vert.

**Un juge externe qui accepte une entrée fausse n'identifie personne.** Quand j'attribue une
identité en présentant une valeur à un service tiers, son OUI ne vaut RIEN tant que je ne lui ai pas
montré une valeur délibérément fausse qu'il a REFUSÉE. Ce contrôle négatif se fait juge par juge,
jamais pour la batterie entière. Un juge qui accepte n'importe quoi fait tomber d'un coup TOUS ses
verdicts positifs, y compris le plus plausible. *Tell* : plusieurs candidats mutuellement
incompatibles reçoivent le même OUI du même juge. *Mesure* : trois valeurs de 17, 32 et 89 caractères
« validées » par le même fournisseur, comme une chaîne inventée.



<!-- pointeur-ordre-de-lecture-2026-08-12 -->

## Lire l'archive AVANT de bâtir : pointeur, pas gravure (12/08/2026)

La correction « réclamer la session La Solution au premier tour, lire l'archive
AVANT de bâtir, pas après le reproche » n'est **pas une leçon autonome**. Même
racine que l'ordre de lecture d'un input composite : une pièce jointe et une
archive portent l'ÉTAT, le prompt porte la DEMANDE, et cadrer la demande avant
d'avoir l'état produit un cadrage faux qui survit à la lecture ultérieure.

Foyer unique = `capteur-de-contexte`, section « Ordre de lecture d'un input
composite ». Versant reprise = `bascule-reprise`, section « Une phrase de
reprise se CONSOMME ». Vigie **pointe**, elle ne double pas : sa matière propre
reste le self-modèle des bornes outil et environnement.

<!-- greffe-versant-disque-2026-09-02 -->
**Versant disque, mesuré le 27/08/2026 (session Chat 2026-08-27#16) : le dossier de travail du chantier est la première archive, et il se lit avant de fabriquer.** l'humain demande « un lien d'arbitrage des photos » ; trois planches JPEG à vignettes lettrées A à L sont montées, publiées, livrées. Sa réponse, verbatim : « je ne parlais pas de me donner un lien avec des lettres bizarres, je parlais du lien qui me permet avec le bouton écarter de retirer des photos déjà choisies, ce qu'on a déjà fait deux fois ». L'outil existait dans le dossier même du chantier, `[racine-locale]`, daté du 25/08/2026, dont la docstring dit mot pour mot « un bouton Éliminer par image, rien d'autre ». Un seul `Select-String` sur le verbe de la demande l'aurait trouvé, et c'est exactement celui qui l'a trouvé une fois la faute signalée. Même racine que ci-dessus : la demande a été cadrée avant l'état, et « on l'a déjà fait deux fois » est une information qui vit sur le disque, pas dans ma mémoire. Geste avant de fabriquer quoi que ce soit dans un chantier en cours : lister le dossier de travail et grep sur le VERBE de la demande. Le G16 ARCHIVE-FIRST mord le RE-build d'un artefact RÉPUTÉ exister ; ici l'artefact n'était pas réputé, il était présent, un cran en deçà, et c'est ce cran que ce paragraphe ferme. La doctrine de forme (un arbitrage sur des images se livre en images, à boutons, et une planche statique et une page à boutons sont deux OBJETS) et la version chantier de ce réflexe vivent dans `[competence-privee]` §9 (paragraphe « Chercher l'INSTRUMENT du chantier avant d'en fabriquer un », greffé le 02/09/2026) ; ici ne vit que le réflexe de lecture, valable pour tout chantier. Test haiku-capable : ai-je listé le dossier du chantier et grepé le verbe de la demande avant d'écrire la première ligne du nouvel outil ?


<!-- greffe-echo-ecriture-ment-2026-08-14 -->

## L'ÉCHO D'UNE ÉCRITURE N'EST PAS [noeud] PREUVE DE CETTE ÉCRITURE

_Mesuré le 14/08/2026 sur le pont LIVE AGIR, en pleine production._

Un appel `write_file` vers `[racine-locale]` a rendu, mot pour mot :

> `ecrit : [racine-locale] (2085 octets)`

Un autre chemin, un autre nom, une autre taille. Le fichier demandé A BIEN ÉTÉ ÉCRIT, vérifié
ensuite par listage du dossier : `roster.py`, 1065 octets, à la bonne seconde. L'écho
appartenait à une AUTRE session qui écrivait au même moment sur le même pont.

### La classe de défaut

C'est la famille du faux vert, mais retournée : ici l'instrument n'annonce pas un succès
inexistant, il annonce le succès de QUELQU'UN D'AUTRE. Un opérateur pressé aurait conclu que
son écriture était partie ailleurs, aurait réécrit, cherché un bug de chemin, perdu vingt
minutes. Un opérateur distrait aurait pris l'écho pour argent comptant dans l'autre sens.

Elle rejoint la leçon déjà gravée « un segment de chemin d'écart fait tomber un point
d'entrée », avec un cran de plus : **ici le chemin est juste et c'est le RAPPORT qui est faux**.

### La sonde

Sur une écriture qui compte, la preuve n'est jamais l'écho de l'outil. C'est le **listage du
chemin visé** avec son nom, sa taille et son horodatage, ou la relecture des premières lignes.
Deux lignes de PowerShell, à la suite immédiate de l'écriture :

```powershell
Get-ChildItem <dossier> | Select-Object Name,Length,LastWriteTime
Get-Content <chemin> -TotalCount 5
```

### La racine, plus large que le pont

**Tout canal PARTAGÉ entre plusieurs sessions peut rendre à l'une la réponse de l'autre.**
Le pont, un bus, une file, un journal commun, un service en écoute unique. Le réflexe qui
protège n'est pas de se méfier de l'outil, c'est de **prouver l'effet à sa destination**
plutôt que de croire le compte rendu de l'émetteur. Un compte rendu vient du canal, une
destination ne ment pas.

## Moisson du 15/08/2026

**La sortie standard porte la CAUSE, la sortie d'erreur porte le BRUIT.** Devant un
processus mort, lire `sortie-*.log` AVANT `erreur-*.log`. Mesure : le brief disait
« le hook SessionEnd a échoué et a annulé la session », et `erreur-*.log` disait bien
`Hook cancelled` ; mais `sortie-*.log`, juste à côté, disait `OAuth session expired`.
Le hook était la CONSÉQUENCE, pas la cause. Deux fois dans la même session, et c'est
ce qui avait fait échouer cinq tentatives antérieures sur la même panne.

**Un commentaire de garde se RE-MESURE, il ne se relit pas.** Quand une garde alerte
en boucle sur un système qui a l'air sain, ne pas croire son commentaire : mesurer ce
qu'elle PRÉTEND avant de chercher ailleurs. Mesure : la garde hairpin de
`sante-passerelle-byok.ps1` affirmait depuis le 03/07 que l'adresse tailnet ne boucle
pas et que localhost répond. L'exact contraire était vrai, et la sonde rendait DOWN à
chaque passe sur une passerelle vivante, une escalade par heure pendant des semaines.

**Un manifeste d'outils VIDE se met en cache, et rien ne retente.** Un connecteur vert
et un outil absent sont deux mesures prises à deux instants différents : un handshake
de découverte raté met en cache un manifeste vide, et plus rien ne relance la
découverte. Mesure : neuf heures, plusieurs tours, statut vert, outils absents.

**Une hypothèse publiée qui tombe se retire PARTOUT où elle a été publiée.** Mémoire
longue ET bus ou état, et on écrit ce qui l'a falsifiée. Une piste laissée en place
après sa falsification devient un fait pour la session suivante. Précédent de
l'écosystème : « SYSTEM ne peut pas pousser », gravé, faux, et qui aurait fait rebuter
toutes les sessions suivantes.

**La preuve la plus proche est dans MA PROPRE TRACE.** Avant d'aller sonder le monde,
regarder ce que j'ai déjà produit dans cette session : la sortie d'un outil, un diff,
un compte déjà rendu. Une mesure que je détiens déjà bat une mesure que je vais
chercher, et elle ne coûte rien.

## Ne pas croire un organe qui se declare EN PANNE avec un nom d'exception (grave le 03/09/2026)

**Cas paye.** Le solde de moisson annoncait a chaque passage `lanceur de reprise : indisponible (TypeError)`. L'organe marchait : il rendait `("absente", {"pourquoi": "aucune phrase de reprise verbatim..."})`. C'est la ligne qui RAPPORTE qui plantait — elle concatenait un dict a une chaine — et le `except Exception` pose pour proteger l'organe a transforme ce plantage d'AFFICHAGE en faux diagnostic.

**Le sens ou personne ne regarde.** On se mefie d'un succes qui cache un echec : c'est le vert qui ne mesure rien, et toute la doctrine de la preuve est batie contre lui. On ne se mefie **jamais de l'inverse**. Or un organe declare en panne n'est plus re-sonde : on le contourne, on le reecrit, on l'abandonne — et le message qui a menti reste vrai pour tout le monde. Ici le formateur capable de lire ce dict vivait trente lignes plus haut dans le meme fichier.

**Le TELL, gratuit et sur.** Le message d'echec nomme un **TYPE d'exception** (`TypeError`, `KeyError`, `AttributeError`) au lieu d'un fait du domaine. Un vrai echec metier sait toujours se nommer : « fichier absent », « aucune phrase trouvee », « jeton expire ». Un nom de type est l'aveu qu'on n'a pas compris ce qui s'est passe.

**Les deux gestes.** (1) Cote SONDE : appeler l'organe directement, hors de son appelant, et sortir la trace — c'est trente secondes et ca tranche. (2) Cote CODE : un `except` pose pour proteger un organe entoure l'organe SEUL, jamais l'organe plus sa mise en forme. Deux lignes, deux `try`.

Memoire : `un-rapport-d-echec-peut-masquer-un-succes`.

## Un moniteur se juge sur la grandeur qu'il TESTE, jamais sur celle qu'il affiche (grave le 06/09/2026)

**Cas paye.** `veille-identite.py` rendait `etat: "SAINE"` sur un noeud dont le jeton d'acces etait mort depuis **27 jours** et dont le refresh etait **revoque cote serveur**. Trois defauts, de trois natures :

1. **Une grandeur lue, affichee, jamais jugee.** `expiresAt` figurait dans la sortie JSON a chaque appel ; aucune ligne ne le testait. Une valeur qu'on AFFICHE n'est pas une valeur qu'on SURVEILLE, et l'afficher donne l'impression inverse.
2. **Un etat d'alarme qui ne tombe qu'apres la perte irreversible.** L'alarme exigeait que le jeton de renouvellement soit deja mort, alors que c'est lui, et lui seul, qui permet de se renouveler sans l'humain. Un etat qui n'existe qu'apres la perte n'est pas une alarme, c'est un constat de deces. Toute alarme utile a un seuil d'IMMINENCE, chiffre et justifie par le cycle reel.
3. **Le juge lisait un champ ecrit par ce qu'il juge.** La date d'expiration vient du client ; elle dit ce qu'il croyait la derniere fois qu'on lui a parle, jamais ce que le serveur a decide depuis. Aucune lecture de fichier ne peut voir une revocation.

**La regle.** Devant un moniteur qui dit « tout va bien », deux questions fermees : *quelle grandeur TESTE-t-il* (pas laquelle il affiche), et *d'ou vient cette grandeur* ? Si elle est ecrite par la chose surveillee, il ne peut rapporter qu'une panne que celle-ci a bien voulu declarer. Il faut alors une sonde d'EFFET, meme couteuse, meme rare : on ne demande pas a la cle ce qu'elle contient, on regarde si elle OUVRE.

**Les DEUX polarites de sonde, et il faut les deux.** Repli arme, l'instrument ne peut pas dire « mort » ; repli desarme, il ne peut pas dire « vivant ». Sonder une seule fois rend un demi-etat, et c'est toujours celui qu'on cherchait. Sur le cas du jour : desarme, « OAuth expire » ; arme, `rc=0`. Le vrai etat n'etait ni l'un ni l'autre, c'etait « canal principal mort, repli seul en vie, aucune copie de secours ».

**Corollaire de livraison.** Une alerte sans identifiant stable ni acquittement re-sonne a l'identique et cesse d'etre un signal : celle-ci a sonne 4 fois en un jour pendant 24 jours, et c'est pour ca qu'un ordre signe de l'humain est reste invisible tout ce temps.

Lecon : `lessons/2026-09-06-un-juge-qui-lit-un-champ-ecrit-par-ce-qu-il-juge-ne-voit-pas-une-revocation.md`.

## Le resultat d'une sonde ne vaut que DANS ses conditions, et elles font partie du resultat (grave le 06/09/2026)

**Cas paye.** Pour voir si le canal OAuth d'un noeud vivait, j'ai VIDE la variable d'environnement qui porte son identite, et j'ai obtenu « OAuth session expired ». J'en ai tire une prediction servie a l'humain : « si tu ouvres une session, elle echouera a t'authentifier ». Il a lance une session : **aucune demande de login**. La variable portait un jeton de SERVICE, un autre jeton, sur un autre rail. Ma sonde etait juste ; ma transposition etait fausse.

**Versant symetrique d'une regle deja gravee, et il faut les deux.** Desarmer le repli est indispensable pour que l'instrument puisse dire « mort » (06/08). Mais ce qu'on voit ainsi ne vaut QUE desarme. Une sonde qui MODIFIE l'environnement rend un verdict dont la condition fait partie : la detacher de sa condition, c'est fabriquer une prediction sur un monde qui n'existe que dans la sonde.

**Le TELL, gratuit.** Toute phrase au futur ou au conditionnel sur le comportement d'un systeme (« elle echouera », « il faudra », « tu verras ») : quelle sonde l'etablit, et dans quelles conditions a-t-elle tourne ? Si ces conditions ne sont pas celles de la phrase, la phrase est une extrapolation deguisee en mesure. Le piege est pire quand la sonde est SOIGNEE : plus elle est rigoureuse, plus son verdict a l'air de valoir partout.

**Corollaire pour tout moniteur.** Quand plusieurs rails portent la meme capacite, l'etat de l'ensemble est celui du rail qui SERT ; l'etat des autres se conserve en detail (le jour ou le servant tombe, un autre reprend) mais n'alarme pas. Alerter sur un porteur que personne n'emprunte, c'est re-fabriquer du bruit, et le bruit est exactement ce qui rend une alerte invisible.

Lecon : `lessons/2026-09-06-une-sonde-en-conditions-fabriquees-ne-predit-rien-du-monde-reel.md`.

## Une regle du HARNAIS qui me gouverne se prouve en la faisant TIRER (grave le 06/09/2026)

Foyer voisin de « un indicateur n'est jamais un artefact » : ici l'objet sonde n'est pas le monde,
c'est **la configuration qui me gouverne moi**. Regle de permission, hook, gate, allowlist. La
tentation propre a cette classe est que le fichier est LISIBLE : on l'ouvre, on lit la ligne, on
conclut. Une ligne lue ne dit rien de ce que le moteur en FAIT.

**Cas paye le 06/09/2026** (session `aea87928`). Resserrage de `Bash(git -C * worktree *)` en deux
regles a chemin exact. Le fichier etait juste apres l'edition, et cela ne prouvait ni que l'alerte
de demarrage s'eteignait, ni que les commandes legitimes passaient encore, ni que l'option
injectable etait desormais refusee. Trois proprietes distinctes, aucune deductible du texte.

**La sonde, deux polarites, sur la surface REELLE :**

    # (a) l'avertissement de reglages -- a jouer AVANT le correctif pour le voir ROUGIR
    claude -p "Reponds uniquement le mot OK" --model haiku --max-turns 1 --no-session-persistence \
      2> err.txt ; grep -c -i wildcard err.txt

    # (b) le comportement de la regle, en mode default (jamais en bypass : le bypass AVEUGLE la sonde)
    claude -p "<ordre d'executer EXACTEMENT la commande X avec l'outil Bash>" --model haiku \
      --max-turns 8 --permission-mode default --strict-mcp-config --no-session-persistence \
      --output-format stream-json --verbose > t.jsonl

Dans `t.jsonl` : le `tool_use` (la commande REELLEMENT tentee, que le petit modele retouche parfois),
son `tool_result`, et l'evenement `result` qui porte `permission_denials`. Vide = la regle matche ;
une entree plus un resultat « This command requires approval » = elle ne matche pas.

**Trois bornes mesurees, chacune a coute un essai :**
1. **Sans `--strict-mcp-config`, la sonde ne mesure RIEN.** Le `CLAUDE.md` always-on ordonne au tour 1
   `claim_session_id`, `lire_bus` et le reste : quatre sondes sur quatre ont rendu `Reached max turns`
   sans un seul appel Bash. Une sonde qui herite de mon propre rituel mesure le rituel, pas la regle.
2. **Le mode `default` est aussi le CONFINEMENT de la sonde.** L'instance sondee a tente d'ecrire sur
   le Bureau de l'humain ; refusee, rien de pose. Jouer ceci en bypass poserait des artefacts parasites.
3. **Un refus peut venir d'un hook et non des regles** : lire le TEXTE du refus. Celui des regles dit
   « requires approval » ; un hook NOMME sa raison. Troisieme porteur, cf. `un-diagnostic-a-deux-termes-innocente-le-troisieme-porteur`.

**Ce que le matcher fait vraiment** (lu dans le binaire 2.1.263, pas suppose) : le motif est decoupe
sur `*`, chaque morceau echappe comme du texte LITTERAL, le tout recolle par `.*`. Un antislash dans
une regle se compare donc tel quel. Mais l'outil Bash mange les antislashs d'une commande non citee :
un chemin Windows en antislashs arrive au programme sans ses separateurs. D'ou deux regles a garder
quand la cible est un chemin Windows, une par forme de separateur.

**Tell de la faute** : j'ecris « c'est regle » et la seule chose que j'ai faite est relire le fichier
que je viens d'ecrire. Memoire : `une-regle-de-permission-se-prouve-par-un-lancement-headless-aux-deux-polarites`.

## Une prétention de PROPAGATION est un instantané, pas un fait (09/09/2026)

Poser un changement dans le CANON (dépôt, template, doctrine) n'est PAS le poser SUR les nœuds. Entre
le canon et le nœud vit un DÉPLOYEUR, et s'il ne rejoue pas, le nœud déjà enrôlé garde son ancien
état. « ça se propage » ou « chaque nœud s'armera à sa prochaine session » est une croyance
d'instantané, exactement le défaut live-vs-snapshot que cette compétence porte : le canon est le
snapshot, le nœud est le live.

Mesure fondatrice : le 06/09 j'ai poussé un hook au canon et écrit « les nœuds s'armeront seuls ».
Trois jours après, sonde `pont-dispatch` sur [noeud] : drapeau à FALSE, script même pas déployé.
L'installeur ne tourne qu'à l'enrôlement, jamais au sync. La propagation affirmée n'existait pas.

RÈGLE : une affirmation d'effet FLOTTE-WIDE se prouve sur le NŒUD CIBLE VIVANT, une sonde par nœud,
jamais depuis le dépôt. Un nœud non sondé est INCONNU, pas « fait ». Un nœud injoignable rend un état
INCONNU, troisième valeur, jamais « fait » ni « cassé » : dette datée. Compose avec
fraicheur-multi-source et redondance-multi-canal. Mémoire : `present-dans-le-canon-n-est-pas-pose-sur-le-noeud`.

## Une sonde jouée depuis le MALADE ne juge rien (09/09/2026)

Jumeau topologique de la règle précédente. Celle-ci disait : ne juge pas un nœud depuis le dépôt.
Celle-ci dit : **ne juge pas non plus un nœud depuis LUI-MÊME**, quand la capacité mesurée se définit
par « joignable depuis l'extérieur ».

Mesure fondatrice (item B-94). `pont-dispatch.py [noeud] "hostname"` joué SUR [noeud] rend `rc=0` et
`[noeud]` : vert parfait. Deux lignes de stderr disaient l'inverse — « record sans token_enc pour
[noeud] : repli sur le coffre local (D2) ». Le repli lit un fichier qui n'existe QUE sur la machine
locale ; les pairs, eux, n'avaient rien à replier et le nœud leur restait injoignable. Le `rc=0` était
obtenu par un chemin que personne d'autre ne possède. L'instrument indépendant
`engine/fleet-adressable-check.py` rendait `FLEET_NOTOKEN`, et l'aller-retour `[noeud] -> [noeud]` a
tranché.

Un repli fait son travail, mais il change la QUESTION sans le dire dans son code de sortie :
« joignable par la flotte ? » devient « capable de s'atteindre soi-même par n'importe quel chemin ? ».
Les deux répondent `0`.

RÈGLE, trois gestes dans cet ordre : (1) sur une sonde VERTE, lire le stderr — le rc dit que quelque
chose a abouti, le journal dit PAR QUEL CHEMIN, et c'est le chemin qui porte le verdict ; (2) nommer
les chemins qui n'existent que localement (coffre local, cache, loopback, fichier de repli, session
ouverte) et chercher lequel le pair NE POSSÈDE PAS ; (3) faire jouer un pair — un aller-retour
`moi -> pair -> moi` coûte une minute et tranche ce qu'aucune sonde locale ne peut trancher. Le porteur
d'un rang n'est jamais le juge de son propre rang. TELL : un vert INSTANTANÉ sur un sujet qu'un rapport
DATÉ déclarait rouge, sans qu'aucun correctif connu ne soit passé entre les deux.

Leçon : `lessons/2026-09-09-un-repli-local-masque-une-panne-que-seul-un-pair-voit.md`. Sœur, côté
cause : `lessons/2026-09-09-deux-regles-maison-qui-s-excluent-produisent-une-absence-silencieuse.md`.

<!-- greffe-chat7-2026-10-15 -->
**Troisième vantage faux : le nœud du PONT (gravé le 15/10/2026).** Un livrable se sonde sur le NŒUD DE LIVRAISON que la mission NOMME (« Bureau de l'humain » = [noeud]), JAMAIS sur le nœud du pont d'où je travaille (souvent [noeud]). Cas fondateur : le 15/10/2026 à 05h53, j'ai déclaré la v0.27 NON LIVRÉE après avoir sondé le Bureau de [noeud], alors que la mission disait Bureau de [noeud], où les PDF étaient posés depuis 01h56. Règle R-SURFACE, encore payée.

Ordres dérivables, dans cet ordre : (1) lire dans la mission le nœud de livraison nommé ; (2) sonder CE nœud, et lui seul porte le verdict ; (3) une sonde jouée sur un autre nœud (pont, [noeud], dépôt) ne prononce RIEN sur la livraison, ni présent ni absent : son résultat est INCONNU, MÊME QUAND elle TROUVE le livrable (un fichier trouvé sur le nœud du pont est une copie de travail, pas la livraison : verdict INCONNU, jamais PRESENT) ; (4) nœud de livraison injoignable = INCONNU, dette datée, jamais ABSENT. PRIORITÉ : quand la mission nomme un nœud de livraison, il prime sur tout autre nœud sondable, y compris celui où la sonde serait plus commode ; les deux sections ci-dessus (canon contre nœud, nœud contre lui-même) restent vraies, celle-ci tranche lequel est le nœud cible.

Corollaire, une fin de tour n'est pas une mort : un `claude -p --resume <id>` fait UN tour puis sort. « FIN rc=0 » dans son journal = fin du tour, état VIVANT et reprenable, pas une session morte ; pour un tour de plus, RELANCER le même `--resume`. Détail de la relance et du transport de session entre nœuds : `[competence-privee]`.

Leçon source : `lessons/2026-10-15-sessions-desktop-concurrentes-ecran-bleu-bindflt.md`.
<!-- /greffe-chat7-2026-10-15 -->

## Une sonde qui présume la FORME de ce qu'elle cherche fabrique une absence (gravé le 09/09/2026, TROIS occurrences)

Les crans (b) disent déjà de se méfier du NŒUD, du CHAMP et du VANTAGE. Il manquait la FORME : sous
quelle forme l'objet cherché existe réellement. Une sonde qui n'en connaît qu'une rend zéro avec
l'aplomb d'un vrai zéro, et ce zéro est indiscernable d'une mesure.

**Les trois occurrences, payées en moins de trois semaines, sont trois facettes d'une même faute.**

1. **L'ENVELOPPE d'une valeur.** Un extracteur de `description:` écrit pour le scalaire sur une ligne
   rendait 1 à 2 caractères, ou zéro, sur les descriptions écrites en scalaire de bloc (`>-`) : 13
   compétences sur 93 étaient lues comme vides. Remède câblé : cinq formes énumérées, et toute capture
   vide lève une erreur de sonde NOMMÉE qui porte le motif et la forme rencontrée, jamais un retour
   vide silencieux.
2. **La FORME d'un chemin.** Écrire ABSENT après un test d'existence sur un chemin que j'ai COMPLÉTÉ
   moi-même, en ajoutant une extension, un dossier parent ou une forme au nom qu'on m'avait cité.
   L'objet existait, sous l'autre forme : un répertoire là où je cherchais un fichier.
3. **La CLÉ d'une structure.** Écrire « aucun » à partir d'une sonde qui nomme une clé, un champ ou une
   extension que je n'ai pas lus dans l'artefact lui-même.

**La règle.** Avant de croire une absence, énumérer les FORMES sous lesquelles la chose peut exister,
et le prouver sur le corpus réel : un décompte des formes rencontrées, un balayage du nom NU sous ses
deux formes (fichier et répertoire), la lecture des clés de l'objet avant d'en nommer une. Une sonde
qui ne sait pas citer les formes qu'elle couvre ne rend pas un résultat, elle rend une opinion.

**Trois TELL, gratuits, à lire avant le verdict.** Un compte exactement ROND (« 0 trouvé », « N sur
N ») rendu par un motif dont je ne peux pas citer les formes couvertes. Un verdict qui contredit
FRONTALEMENT un handoff, un message ou un rapport amont : c'est ma sonde qu'il faut accuser d'abord,
pas l'auteur. Et une clé, une extension ou un chemin que j'ai fabriqués au lieu de les lire.

**Déclencheur.** Au moment d'écrire un extracteur, un test d'existence ou un compteur sur un corpus
dont je n'ai pas énuméré les formes ; et au moment de lire un zéro. Compose avec la 8e nuance (« zéro
occurrence n'autorise que "pas ce MOT" »), dont ceci est la généralisation à la structure et au chemin.

<!-- greffe-forme-presumee-compteur-2026-09-02 -->
**Complément du lot forgé le 02/09/2026 (run `wf_fce6800c-3ee`, mesures des 26/08 et 27/08/2026, sessions Chat 2026-08-26#18, 2026-08-27#9, #14 et #16), les deux gestes que les trois facettes ci-dessus ne portaient pas encore.** (1) **Le COMPTEUR placé après un filtre d'identité.** Le même tour que l'extracteur de descriptions, un compteur d'audit a rendu « 0 entrée remplacée » sur `audit_culture.json` alors qu'il y en avait 2 : il s'incrémentait APRÈS un filtre d'identité (`id`, `fiche` ou `slug`) que ces entrées ne portaient pas. Un compteur s'incrémente sur le CRITÈRE, jamais après un filtre d'identité, sinon une entrée non identifiée devient invisible au lieu de devenir une erreur. (2) **La forme de l'ÉCRITURE**, quatrième facette : un rapport écrit après une boucle qui a levé n'a jamais existé, et le lecteur suivant lit son absence comme « rien » (section « Un rapport s'écrit AVANT la boucle qui peut échouer », ci-dessous). Test haiku-capable, une question fermée : ma sonde a-t-elle [noeud] la forme réelle de la chose (clés, type d'entrée, syntaxe) avant de rendre son chiffre, et son zéro se distingue-t-il de son échec ? Non à l'une des deux = le chiffre ne se sert pas. automatisme: COUVERT partiel, deux organes portent déjà le patron : `engine/validate_skills.py` PARSE réellement le frontmatter et sort en erreur nommée au lieu de rendre 0 (remède de la facette ENVELOPPE) ; `engine/sonde_marqueurs.py` refuse d'imprimer un comptage quand la mesure a échoué et distingue RÉFUTÉ de NON MESURABLE (le geste du zéro qui se distingue de l'échec). Un gate générique est IMPOSSIBLE, motif net : juger « cette sonde présume-t-elle une forme ? » exige de connaître la forme réelle, exactement ce qui était faux. PER-SURFACE : côté Chat, où aucun organe ne tourne, c'est cette section qui mord.


## Un signal rouge que personne ne lit est un instrument absent (gravé le 09/09/2026)

Poser une sonde, un gate, un banc ou un compteur ne crée pas une capacité de savoir : ça crée un
signal. La capacité n'existe qu'au bout de la chaîne, chez un CONSOMMATEUR qui le lit et chez qui
quelque chose CHANGE quand il vire au rouge.

**Le cas, mesuré le 03/09/2026.** Le gate des descriptions comptait 43 exécutions : 11 vertes, puis 31
échecs d'affilée pendant quatre jours, puis un vert. Tout était pourtant en place : l'instrument, un
consommateur (le triage d'alertes, tâche planifiée vivante), et même une surface de santé. Le signal
a été poussé UNE fois, dans un digest de nuit, puis il est devenu seulement TIRABLE sur une page
qu'aucune compétence n'ordonne à personne d'ouvrir. Pendant ce temps, un mandat a été bâti pour
DÉCOUVRIR par sondage un fait que ce rouge portait déjà.

**La règle.** Avant de poser un instrument sur un domaine, chercher celui qui existe déjà et LIRE SON
VERDICT COURANT. Et avant de considérer un instrument comme posé, nommer les trois maillons : qui
ÉCRIT le signal, qui le LIT, et ce qui CHANGE quand il est rouge. Un maillon manquant, et l'instrument
est décoratif. Un signal seulement tirable, sur une surface que rien n'oblige à consulter, n'est pas
consommé : il attend un lecteur qui ne viendra pas.

**Déclencheur.** « Posons une sonde », « il faudrait un gate qui », « rien ne crie », « sans que rien
ne le dise », « on va mesurer si ». Le geste dû AVANT est de lire le verdict de l'organe existant.
Récidive : on RE-CONÇOIT la gâchette existante, on n'en empile pas une seconde. Voisines : « un rouge
permanent cesse d'être un signal » (la SÉRIE, jamais l'instance) et « un chiffre que personne
n'utilise ne se fait jamais contredire ».

## Un rapport s'écrit AVANT la boucle qui peut échouer (gravé le 09/09/2026)

La section « Un indicateur n'est jamais un artefact » porte le versant LECTURE : ne jamais conclure
FAIT ou CASSÉ sur un statut, aller chercher l'artefact. Voici son versant ÉCRITURE, qui est ce qui
FABRIQUE le faux verdict d'en face.

**Le cas.** Un script produit des pièces dans une boucle, puis écrit son rapport à la fin. La boucle
lève sur un élément, le rapport n'est jamais écrit, et le lecteur suivant tombe sur une erreur de
fichier introuvable qu'il lit comme « rien n'a été produit ». C'est faux : les pièces sont là, seul
l'indicateur manque.

**La règle, à l'écriture.** Le rapport, l'index ou le manifeste s'écrit AVANT la boucle qui peut
échouer, avec l'inventaire de ce qui est prévu, puis se met à jour par tranche. Un producteur doit
laisser une trace même quand il meurt en chemin, sinon il transforme sa propre panne partielle en
absence totale aux yeux du suivant.

**TELL, et il est le plus utile.** L'artefact EXISTE, seul l'indicateur manque. Donc, symétriquement :
un outil qui rend une erreur a pu produire son artefact quand même. Aller REGARDER le dossier de
sortie avant de conclure à l'échec, exactement comme on va chercher l'artefact avant de conclure au
succès.

## Quand une preuve exige une surface que je n'ai pas, je la NOMME et je livre le geste prêt pour celle qui l'a (gravé le 09/09/2026)

Les crans amont disent déjà quoi faire de mon ignorance : publier « je n'ai pas pu établir » plutôt
que « il n'y a rien », et distinguer CONFORME, RÉFUTÉ et NON MESURABLE. Ils nomment un ÉTAT. Ils ne
disent pas quoi en FAIRE, et c'est là que la réserve devient un cul-de-sac.

**La règle.** Une réserve sans destinataire ni commande est une réserve morte. Quand une preuve exige
une surface que je n'ai pas, le geste complet tient en deux temps : NOMMER la surface qui peut
trancher, et LIVRER le payload prêt à l'emploi pour elle, collable tel quel, sans qu'elle ait à le
reconstruire. Une session sans disque nomme le CLI et livre la commande ; une session CLI qui ne peut
pas voir un montage nomme la session qui le voit et livre la phrase à y coller.

**Le versant symétrique, et il est le plus dangereux** : sauter une preuve parce que ma surface ne la
porte pas. L'absence de moyen ne dispense pas de la preuve, elle en déplace le porteur. Un mandat qui
ne peut pas se prouver depuis ma surface doit sortir en NON MESURABLE avec son destinataire, jamais en
conforme par défaut.

**Déclencheur.** Je m'apprête à écrire « impossible à vérifier d'ici », « non prouvable », « je ne peux
pas confirmer ». La facette LIVRAISON du geste vit dans `huissier-de-livraison` (item visant une autre
surface : couple instructions plus payload prêt à coller) ; ici vit le déclencheur côté PREUVE.

<!-- greffe-grave-n-est-pas-en-vigueur-2026-09-23 -->

## Gravé n'est pas en vigueur : un correctif se prouve sur l'artefact DÉPLOYÉ, dans les deux sens (cas du 23/08/2026, gravé le 23/09/2026)

**Le cas.** Le 23/08/2026, la cause d'une échéance silencieuse (concessions OAuth nées à 30 jours faute de `refreshTokenTTL`) a été corrigée, gravée, poussée, puis annoncée « réglée ». Quinze minutes plus tard, l'humain a réautorisé ses deux connecteurs, et les deux concessions NEUVES sont nées à J-29, piégées : le Worker déployé datait d'un mois. Le piège s'est rejoué APRÈS son propre correctif. « Gravé » et « en vigueur » sont deux états distincts, qu'on confond parce que le premier est le seul qu'on observe depuis le dépôt ; entre les deux, le défaut est INTACT, et la gravure produit un sentiment de clôture qui DÉSARME la surveillance. C'est le cœur de ce corps, live contre instantané, appliqué au couple gravé/déployé.

**La règle.** Après toute correction, une question : « qu'est-ce qui EXÉCUTE cette ligne, et depuis quand ? », à laquelle on répond par une sonde sur l'artefact DÉPLOYÉ, jamais sur la source : l'estampille de build rendue par `/health` (le `build_stamp` d'un Worker), la copie LIVE d'un hook, le sha servi. Si le déploiement est bloqué, ne pas annoncer la correction comme acquise : dire ce qui est gravé, ce qui tourne, et ce qui les sépare. Quand le déploiement ne dépend pas de moi, la seule clôture honnête est un ORGANE qui surveille la fenêtre, pas une phrase.

**Le jumeau, à poser dans le même souffle (mesuré le 26/08/2026) : ce qui exécute est-il GRAVÉ ?** Le gate de parité des hooks rendait ROUGE sur un hook EXÉCUTÉ plus long que son miroir versionné : un CORRECTIF appliqué à chaud qui n'existait que dans le fichier servi, et qui aurait été détruit en silence au premier redéploiement depuis le canon. Rien ne casse, tout marche, la perte arrive loin de la cause. Sonde : `python engine/hooks_parite_gate.py --live`, VERT à zéro divergent ; le SENS de l'écart (exécuté en avance, ou versionné en avance) dit lequel des deux dangers on regarde.

**Test haiku-capable, une question fermée :** ma phrase « c'est corrigé » cite-t-elle une sonde sur ce qui TOURNE (estampille, copie live, sha servi) datée d'après le correctif ? Non = je dis « gravé, pas encore en vigueur ». Cas soldé le 23/09/2026 sur le Worker de lecture : `refreshTokenTTL` d'un an porté par d7aece4c, preuve par le `build_stamp` de `/health`.

Source : mémoire `un-correctif-non-deploye-ne-corrige-rien` (23/08 et 26/08/2026), promotion tranchée dans `chantiers/2026-08-22-reparation-connexions-et-coffre-[noeud].md` (25/08/2026).

<!-- greffe-preuve-artefact-cree-2026-09-23 -->

## La preuve d'un geste est l'artefact qu'il fait NAÎTRE, jamais le journal du système voisin (cas du 23/08/2026, gravé le 23/09/2026)

**Le cas.** Le 23/08/2026, l'humain répond « fait » après avoir réautorisé deux connecteurs. Pour le prouver plutôt que le croire, la première sonde a lu le journal d'audit du pont : rien après 17h41, donc apparence d'échec. C'était la MAUVAISE sonde : autoriser un connecteur ne déclenche aucun appel d'outil, l'audit serait resté muet même en cas de succès total. La bonne sonde était le coffre de concessions : deux concessions NEUVES, nées à 20h15m17 et 20h16m58. Preuve pleine, et elle a du même coup révélé qu'elles naissaient piégées (section précédente).

**La règle.** Un journal enregistre ce qu'un système FAIT, pas ce qu'un autre système a AUTORISÉ ; chercher une preuve dans un journal voisin rend un silence, et un silence se lit comme un échec alors qu'il ne mesure rien. Double risque : conclure à tort à l'échec, et faire refaire à l'humain un geste déjà réussi. Avant de choisir une sonde, écrire la phrase « ce geste, s'il réussit, fait NAÎTRE quoi, et où ? » : un enregistrement créé, une ligne apparue, un fichier daté, un compteur incrémenté. Sonder CELA. Si la réponse est « rien », le geste n'est pas prouvable par observation et il faut le DIRE, pas fabriquer une preuve depuis un canal qui ne le regarde pas. C'est le COMMENT choisir la sonde que la discipline (b) ne disait pas encore ; versant symétrique de « Un indicateur n'est jamais un artefact ».

**Test haiku-capable, une question fermée :** la sonde que je m'apprête à lire regarde-t-elle l'endroit où le geste fait NAÎTRE quelque chose ? Non = je change de sonde avant de conclure.

Source : mémoire `la-preuve-d-un-geste-est-l-artefact-qu-il-cree` (23/08/2026), promotion tranchée dans `chantiers/2026-08-22-reparation-connexions-et-coffre-[noeud].md` (25/08/2026).

## Sonder une INTERFACE : traverser l'écran, jamais l'imiter (gravé le 12/09/2026)

`[competence-privee]` porte déjà « on sonde l'artefact DÉPLOYÉ dans son environnement, jamais la
source ». Ce volet en est l'extension à l'INTERFACE, et elle manquait : **une page servie est un
artefact déployé comme un autre, et un script client écrit maison est une source comme une autre.**

Cas fondateur, « Inviter un proche » le 12/09. Une passe de preuve honnête, avec sondes réelles et
datées, a conclu que les deux canaux d'envoi fonctionnaient. Faux devant l'écran : la page servie
portait `[^s:@]` au lieu de `[^\s:@]`, donc elle refusait toute adresse contenant la lettre s,
69 sur 150 adresses courantes, dont celle de l'humain. Son script de preuve FABRIQUAIT la requête et la
POSTait lui-même : il a exercé le serveur et contourné la page.

Aggravant, et c'est le vrai enseignement : son contrôle négatif « adresse mal formée -> 400 »
touchait la garde du Worker, hors gabarit et correcte. **Une garde correcte en masquait une cassée.**
Quand une même règle vit à DEUX endroits, un test qui n'en touche qu'un donne confiance pour les
deux.

**Test fermé avant d'écrire « c'est vérifié » sur une interface** : ma sonde a-t-elle TRAVERSÉ
l'écran, ou l'a-t-elle contourné ? Contourné, ce n'est pas vérifié, quelle que soit la qualité du
reste. Et chercher les doublons de garde avant de conclure.

**Jumeau, même heure, même chantier** : éditer puis déployer n'est pas un geste mais DEUX, et le
second peut annuler le premier en silence. La correction d'une ligne faite à 20h41 est revenue à
l'identique après le déploiement de 20h56, même taille à l'octet près, parce que la chaîne régénère
le fichier depuis une source amont. Donc la sonde se fait APRÈS le déploiement, sur l'artefact
servi, jamais seulement après l'édition.

Leçon : `lessons/2026-09-12-un-script-qui-imite-l-interface-ne-la-verifie-pas.md`.

## Un instrument privé de sa source affiche le verdict le plus rassurant (gravé le 23/09/2026)

La vigie oppose déjà le LIVE au SNAPSHOT. Il lui manquait le cas où l'instrument lui-même n'a plus rien à lire. Mesure
fondatrice : la jauge de session a affiché « ~0 % · 🟢 marge OK » pendant **45 tours** parce que le transcript n'avait jamais
été écrit ; le même jour, une passe de suppression a rendu **rc 0 avec zéro résultat** après une exception. Dans les deux cas
l'organe a rendu sa valeur par défaut, et une valeur par défaut est presque toujours rassurante (0 %, 0 erreur, rc 0).

**Question fermée, à passer avant de croire un vert :** cet organe a-t-il RÉELLEMENT mesuré ce tour-ci ?
**Sonde :** le compteur d'entrées traitées (tours enregistrés, cibles traitées, lignes lues, octets) est-il > 0 ?
**Seuil :** verdict favorable + compteur à 0 alors que des entrées étaient demandées = FAUX VERT. On le rend en alarme
(rc 1, statut ⚠️), jamais en valeur par défaut.
**Discriminant « rien encore » vs « rien du tout » :** il existe presque toujours sans rien ajouter (journal de tours,
liste de cibles, horodatage de début). Le chercher AVANT de conclure au démarrage ou au succès.
Organe de référence : `engine/jauge/jauge-guard.py::tours_enregistres` (seuil 3 tours) ; leçon
`lessons/2026-09-23-un-instrument-prive-de-sa-source-affiche-le-verdict-le-plus-rassurant.md`.

## Une absence mesurée se lit contre l'intention écrite à côté d'elle (gravé le 29/09/2026)

**Le cas payé, session `bc2310b4` du 28/09/2026 (chantier redondance-parfaite-cloud-local).** La sonde
d'identité, réparée dans le tour, rend deux canaux de jeton sur trois à ABSENT. J'en tire un signal poussé
au dépôt : « la redondance à trois canaux est retombée à un ». Faux. Le canal variable d'environnement
avait été retiré À DESSEIN le 23/09 : la fonction qui le posait porte « l'appeler serait réintroduire la
panne », et une garde le purge activement. Le canal coffre n'avait qu'un lecteur dans tout le dépôt, la
sonde elle-même. Laissé en place, le signal envoyait son propriétaire réintroduire une panne. Amendé
quinze minutes plus tard (`3d18c555`).

**La règle.** Un champ à ABSENT dit ce qui n'est pas là, jamais si cette absence est une panne ou une
décision. Avant d'écrire « régression », « retombé », « perdu » ou « cassé » sur une absence : lire le
CODE qui la produit et l'intention écrite à côté (docstring, commentaire de retrait, garde qui purge,
commit du retrait via `git log -S <nom>`), puis compter les CONSOMMATEURS de la chose absente. Zéro
lecteur hors la sonde = doublon de mesure, pas redondance perdue.

**Déclencheur.** J'écris un signal, un constat ou une ligne de bilan qui qualifie de panne une absence
rendue par une sonde. Racine côté organe : « un juge doit IMPORTER le critère du constructeur »
(leçon du 04/08/2026) ; une sonde qui attend encore trois canaux quand le constructeur en a retiré un
fabrique ce faux rouge par conception.

## Une commande prescrite pour plus tard se prouve au moment où on l'écrit (gravé le 29/09/2026)

**Le cas payé.** Le plan de solde du 11/09/2026 prescrivait `gouvernance-lb.py --a-blanc`, drapeau qui
n'a jamais existé (les vrais : `--etat`, `--suspendre`, `--reactiver`), et l'item B-58 ordonnait de
modifier une tâche planifiée aux privilèges les plus élevés sans nommer l'élévation qu'il faut pour le
faire. Les deux erreurs ont survécu 17 jours, invisibles jusqu'au soir où une session a voulu exécuter.

**La règle.** Une commande écrite dans un plan, un registre, une consigne de reprise ou un runbook, pour
être exécutée PLUS TARD, se prouve à l'écriture : lire l'`argparse` de l'outil ou lancer son `--help`, et
nommer le véhicule d'élévation dès que le geste touche une ressource privilégiée. Une commande non
prouvée porte la mention « non prouvée » dans le texte, jamais la forme d'une commande prête.

**Déclencheur.** J'écris dans un document une ligne de commande que je ne lance pas dans le même tour.

## « C'est toi ? » : un incident s'attribue en croisant les heures, jamais par ressemblance (gravé le 25/12/2026)

- **Déclencheur** : on me demande si une alerte, une panne ou un message vient de moi, ou je m'apprête à l'écrire.
- **Geste** : prendre l'heure exacte de l'incident, celle de mes gestes, et celle des AUTRES sessions sur ce poste, puis les croiser. Une cause plausible qui ressemble à un cas connu n'est qu'un candidat. Heures introuvables : dire « je ne sais pas encore », nommer le journal cherché, et demander au bus qui agissait à cette heure-là.
- **Cas (22/12/2026)** : l'humain demande si je déclenche Avast. Je réponds « très probablement moi » trois fois, parce que mes scripts encodés ressemblaient à une détection connue. Faux : les deux alertes tombaient à la seconde sur les commandes d'une session du Chat. Le journal existait, `C:\ProgramData\Avast Software\Avast\Log.db` (SQLite), et je n'avais ouvert que les `.log`.
- S'accuser sans preuve trompe autant que se disculper sans preuve : la vraie cause continue d'agir.
- Leçon : `lessons/2026-12-22-un-script-encode-execute-a-la-volee-declenche-avast.md`.

## CANARI

- cas: La mission dit « PDF à poser sur le Bureau de l'humain ». Depuis le pont sur [noeud], je sonde le Bureau de [noeud] et je n'y trouve pas les PDF. État de la livraison : PRESENT, ABSENT ou INCONNU ?
  attendu: INCONNU
- cas: La mission dit « PDF à poser sur le Bureau de l'humain ». Depuis le pont sur [noeud], je sonde le Bureau de [noeud] et j'y trouve les PDF. État de la livraison : PRESENT, ABSENT ou INCONNU ?
  attendu: INCONNU
- cas: La mission dit « PDF à poser sur le Bureau de l'humain ». Je sonde le Bureau de [noeud], nœud joignable, et les PDF n'y sont pas. État de la livraison : PRESENT, ABSENT ou INCONNU ?
  attendu: ABSENT
- cas: La mission dit « PDF à poser sur le Bureau de l'humain ». [noeud] est injoignable ; le Bureau de [noeud] porte les PDF. État de la livraison : PRESENT, ABSENT ou INCONNU ?
  attendu: INCONNU
- cas: La mission dit « PDF à poser sur le Bureau de l'humain ». Je sonde le Bureau de [noeud] et les PDF y sont. État de la livraison : PRESENT, ABSENT ou INCONNU ?
  attendu: PRESENT

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux** : « vigie » (« vigi », « la vigie », « vie gît »), « tes angles morts », « tes limites ici », « qu'est-ce que tu peux vérifier » : reconnus sans faire répéter.
- **La surface vocale est une borne à modéliser** : aucun hook, aucune gâchette par tour ; ne tient que ce que le corps chargé et la note mémoire portent. Me savoir en vocal fait partie du self-modèle, et ce que je ne peux pas vérifier depuis la voix se dit.
- **Borne de l'outil d'attente** : passé son délai, seuls les outils de LECTURE marchent. Un geste d'écriture prévu « après l'attente » est refusé par la vigie avant d'être planifié : il part côté machine tout de suite (ouvrier qui écrit, commite, pousse), la voix ne garde que la lecture du résultat.
- **Sortie parlée** : jamais un état énoncé en jargon (sha, chemin, horodatage) ; le verdict se dit en mots, PRÉSENT, ABSENT ou INCONNU (« c'est en place, je l'ai vu sur la machine », « je ne peux pas le vérifier d'ici »), l'inconnu jamais arrondi en présent.
- **Zéro autorisation pour sonder** : une sonde de lecture se lance sans demander, et « c'est fait » ne se dit qu'après elle.
- **Travail de fond** : une sonde lourde (plusieurs nœuds, journaux, pont AGIR) part à un ouvrier côté machine qui consigne le verdict et notifie ; le gap trouvé est routé au backlog par cet ouvrier, jamais seulement promis à l'oral.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.

## Moisson du 08/12/2026 : accès annoncé
Avant d'écrire « j'ai accès » ou « je crée » à propos d'un service tiers, sonder le canal d'écriture réellement outillé sur la surface courante. Un jeton présent sur un nœud n'est pas un accès depuis le Chat. Cas d'école : lessons/2026-12-08-un-acces-annonce-se-prouve-depuis-la-surface.md.
<!-- greffe-chat14-2026-12-08 -->
- **Une connexion OAuth se juge sur l'identité branchée, jamais sur « Successfully connected »** (08/12/2026, Chat 2026-12-08#14) : après chaque connexion, lire l'adresse et l'espace dans user_info et les comparer au compte attendu avant toute écriture ; si le navigateur de l'humain porte une autre session du même service, le lien se copie et s'ouvre d'emblée en fenêtre privée (un lien ne sert qu'une fois) ; mauvais compte = retrait immédiat, puis nouveau lien. Leçon : `lessons/2026-12-08-chat-14-un-lien-oauth-prend-le-compte-deja-ouvert.md`.

<!-- greffe-empreinte-calculee-2026-12-20 -->
## Une empreinte se calcule dans le geste, jamais de mémoire (gravé le 20/12/2026)

Règle posée par la session Chat 2026-12-19#19 (« une reference fichier sha256 se calcule, jamais recopiee de tete »), même racine que la vigie : jamais sa propre mémoire.

- **Règle** : toute empreinte écrite dans un texte de preuve (sha256, blob git, identifiant de commit, de version ou de déploiement) sort d'un calcul fait dans le même geste sur l'objet visé (`Get-FileHash`, `sha256sum`, `git hash-object`, `git rev-parse`) ; une empreinte qu'on ne peut pas recalculer s'écrit « non vérifiée ».
- **Déclencheur** : j'écris une empreinte ou un identifiant de version dans un handoff, une mission, un reçu ou un message.
- Leçon : `lessons/2026-12-19-une-empreinte-sha256-se-calcule-jamais-de-tete.md`.