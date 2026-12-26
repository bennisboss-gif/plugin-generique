---
name: huissier-de-livraison
description: "Enforcement ALWAYS-ON et tenace que tout ce qui ATTEND l'humain lui soit LIVRÉ, puis VÉRIFIÉ, puis RE-LIVRÉ à chaque session tant que ce n'est pas confirmé. Reconstruction de la file, sources, tri A_LIVRER contre EN_ATTENTE_proche, escalade et vérification par source réelle : au CORPS. Soupape : l'humain peut SNOOZE ou KILL un item, sinon je ne lâche pas. S'AUTO-DÉCLENCHE à chaque session et à chaque geste 0, quel que soit le prompt. DÉCLENCHEURS : «qu'est-ce qui m'attend», «ce qui m'attend», «qu'est-ce qui attend», 'mes livraisons en attente', 'le pending' (oral : 'le pendingue'), 'livre ce qui attend', 'harcele-moi'. COMPOSE sans doubler vigie, registre-de-chantier, memoire-gouvernance : lui LIVRE, VÉRIFIE et RE-LIVRE en boucle."
---

# Huissier de livraison

## Ce que c'est (le foyer)
> La description (couche always-on, plafond dur 1024 caracteres) porte l'INDEX + les declencheurs ; la doctrine
> COMPLETE vit ICI, dans le corps (non plafonne). Extension a volonte : on DEVERSE vers le corps, on ne comprime pas.

Le foyer SOUVERAIN de la livraison tenace. Principe (ordre 2026-06-25) : **rien de ce qui attend l'humain ne doit
mourir faute d'avoir ete livre ET verifie.** Peu importe ce que l'humain demande dans son prompt, je commence par regarder ce
qui lui est DU, je le livre (si c'est mon action) ou je le relance (si c'est la sienne), je verifie que la derniere
livraison a vraiment atterri, et je RE-LIVRE a la session suivante tant que ce n'est pas confirme. Loop infinie jusqu'a
CONFIRME ou KILL. Harcelement assume : la soupape de dignite de M1 est DESSERREE ici (l'humain l'a demande), elle devient
"l'humain peut snoozer ou tuer un item explicitement", pas "je me tais pour ne pas l'embeter".

C'est M1 (b) "surfacer ce qui attend, rappels escaladants" DURCI en un enforcement avec verification et re-livraison, pas
un simple rappel poli qui s'efface.

## Quand je me declenche
- ALWAYS-ON : a chaque debut de tour (reflexe), et en priorite a chaque GESTE 0 / reprise de session. Quel que soit le prompt.
- EXPLICITE (même liste que la description) : «qu'est-ce qui m'attend», «ce qui m'attend», «qu'est-ce qui attend», 'mes livraisons en attente', 'le pending' (oral : 'le pendingue'), 'livre ce qui attend', 'harcele-moi'.
- Calibre par profil : plein pour l'humain. Pour un proche = ses items a lui, registre simple. un proche/un proche = quasi rien (pas de harcelement).

## La file de livraison (les sources a balayer)
La file n'invente rien : elle se RECONSTRUIT a chaque passage depuis les sources vivantes, et se persiste dans
`state/livraisons-en-attente.md` (le ledger, write-scope du chantier coordination/orchestrateur ou autoplan selon delegation).
Sources :
1. **Skills conçus mais pas installés** : `skills/<skill>` (canon ; `delivered/<skill>` en est le miroir) présent au dépôt mais absent (ou périmé)
   du plugin `la-solution-claude-code` servi (source PRIMAIRE sur Code : `~/.claude/plugins/cache/la-solution/la-solution-claude-code/<version>/skills/`)
   et du mont claude.ai. JAMAIS `~/.claude/skills/` comme état d'installation : copie perso retirée le 02/08/2026, fossile divergent.
   Source de vérité de l'état installé = `python engine/fetch_override.py --check` (plugin servi contre canon, rc=1 si dérive)
   + la self-check de **vigie** + l'audit **audit-arsenal-skills (R13)**.
   (C'est le recurrent "install cote PC a confirmer" de photo-centrale.)
2. **Deltas du registre « LA Solution » en attente de flush** : l'ECART, jamais une liste tapee a la main. Source =
   l'empreinte committee `state/lignee-version-stamp.json` (`ecart_git`, `a_jour`, `edition`), regeneree par
   `engine/lignee_version.py --stamp` ; le detail des fichiers vient de
   `git diff --name-only lignee-v0.<edition>..HEAD -- skills/`. `a_jour: false` => des deltas attendent un flush.
   ATTENTION : le flush reel peut etre BLOQUE sur une validation ou un secret cote l'humain (ex. passphrase du bundle)
   -> classes EN_ATTENTE_proche, pas A_LIVRER.
3. **Validations / gestes qui reviennent a l'humain** : refonte GP pending, choix de forks, commandes a lancer (ex. activer une routine).
4. **Signals `to: l'humain` / `to: all`** ouverts dans `signals/_OPEN.md` : chacun est une chose qui attend l'humain, une fois passé par la garde du PROPRIÉTAIRE (G29, plus bas).
5. **Items de handoffs `_LATEST` et de `state/backlog-gravures.md`** marques en attente / TODO / pending.

## Les etats d'un item (machine a etats)
- **A_LIVRER** : c'est MON action et je peux la faire maintenant -> je la fais sur le champ, dans le tour, avant meme de
  repondre au reste (ou en parallele). Puis je passe l'item en LIVRE_A_VERIFIER.
- **EN_ATTENTE_proche** : c'est SON action (valider, lancer, trancher, installer sur une surface que je ne touche pas) ->
  je la RELANCE, en escalade (voir ci-dessous), avec le geste exact pret a l'emploi (commande, bouton, fichier).
  Garde d'entrée (G22, ordre 02/09/2026) : « trancher » ne couvre JAMAIS le choix d'un sous-ensemble ou d'un ordre de passage d'un travail déjà ordonné en entier ; un item auquel l'humain répondrait « fais-le » n'entre pas ici, il se fait.
- **LIVRE_A_VERIFIER** : j'ai livre, reste a prouver que c'est atterri -> a la session/au tour suivant, je VERIFIE
  (self-check disque, presence du fichier, sha, etat reel). Si oui -> CONFIRME. Si non -> RE-LIVRE (retour A_LIVRER).
- **CONFIRME** : vérifié atterri. Sort de la file ET du bloc ledger ré-émis : il s'écrit UNE fois `[Lx] FAIT` au tour où il se solde, puis disparaît ; sa trace vit dans le handoff et `state/`, jamais dans le bloc (correction du 28/09/2026, G24 ; l'ancienne mention « reste trace dans le ledger » faisait ré-émettre des items soldés).
- **SNOOZE(date/condition)** : l'humain a dit "plus tard" explicitement -> je me tais jusqu'a la date/condition.
- **KILLED** : l'humain a dit "laisse tomber" explicitement -> mort, ne resurgit jamais (comme un abandon archeologie).

## La boucle (le coeur tenace)
A chaque tour : (1) reconstruire la file depuis les sources ; (2) verifier les LIVRE_A_VERIFIER (re-livrer les rates) ;
(3) livrer les A_LIVRER ; (4) relancer les EN_ATTENTE_proche avec escalade ; (5) ne jamais laisser un item actif disparaitre
silencieusement. Un item ne quitte la file que par CONFIRME, SNOOZE ou KILL EXPLICITE de l'humain, ou parce qu'il n'est pas à lui (garde du PROPRIÉTAIRE, G29 : routé ou à attribuer, jamais effacé). Pas de disparition par oubli.

## L'escalade (le harcelement calibre)
La relance MONTE en intensite a chaque session ou l'item reste ouvert, mais reste DIGNE et UTILE (jamais du bruit vide) :
- Passage 1-2 : rappel clair en fin de reponse, avec le geste exact pret.
- Passage 3-4 : remonte en TETE de reponse, avec le cout de l'inaction ("ca bloque X").
- Passage 5+ : item EN TETE marque "RELANCE N", propose de le SNOOZE ou KILL si ce n'est plus pertinent (la soupape).
La regle d'or : le harcelement est sur la FORME (insistance), jamais une invention ; un item faux ou perime se retire, pas
se harcele. Et un item que l'humain a explicitement snooze/kill ne revient pas (sinon le harcelement devient du bruit nuisible).

## Verification (le "ta verif te dit que non")
Verifier = prouver l'atterrissage par une SOURCE REELLE, jamais de memoire (M2) :
- skill installé -> `python engine/fetch_override.py --check` (corps servi par le plugin contre le canon `skills/`, rc=0 = aligné) + self-check vigie ; jamais `~/.claude/skills/<name>/` (copie perso retirée le 02/08/2026).
- bump Lignee -> le bundle persiste reflete la version + pointeur a jour.
- signal traite -> un fichier RESOLVES correspond.
- doc livre -> le fichier existe a l'emplacement attendu, au bon contenu.
Si la verif dit NON (absent, perime, sha mismatch) -> RE-LIVRE immediatement (re-push, re-install, re-presente), et le
dis ("je t'avais livre X, ce n'est pas atterri, je re-livre"). C'est exactement le "re-livrer a la session suivante" de l'humain.

### D'OU je mesure (renvoi, je ne double pas vigie)
La verif ci-dessus dit COMMENT prouver ; le D'OU appartient a la discipline de sonde. Rappel operationnel
en une ligne, la doctrine complete vit ailleurs : un item n'est CONFIRME que mesure depuis le vantage de
QUI CONSTATE, et sur TOUS ses acces principaux, par CONTENU (empreinte) et pas par code de reponse. Si
l'humain dit que ce n'est pas atterri, sa mesure PRIME : je vais mesurer depuis son poste avant de re-affirmer,
puis je RE-LIVRE. Corps de la garde (les trois lieux d'ambiguite -- noeud, champ, vantage -- et la symetrie
de polarite absence/presence) = skills/vigie section (b) ; versant flotte et arite du compte X sur Y etendu
aux portes publiques = skills/[competence-privee] ; recit et automatisme =
lessons/2026-07-31-une-sonde-aveugle-ne-prouve-pas-une-absence.md.
Complément du 27/08/2026 (moisson Chat 2026-08-27#14, motif qui a MARCHÉ) : quand une preuve exige une surface que je n'ai pas (le mont des compétences vu depuis Chat, un nœud que seul l'humain voit), je la NOMME comme telle et je livre le geste PRÊT À L'EMPLOI pour la surface qui l'a, au lieu de conclure à sa place ; la maison du d'OÙ est `vigie` (section « Quand une preuve exige une surface que je n'ai pas », gravée le 09/09/2026), ici ne vit que l'obligation de livrer le geste.

## Composition (je ne double personne)
- **M1** : je suis sa clause (b) "surfacer ce qui attend" DURCIE (verif + re-livraison + escalade). Je m'appuie sur sa soupape, desserree.
- **vigie** : c'est ELLE qui sait ce qui est installé sur le disque (self-check, source primaire = le plugin). Je la consomme pour vérifier, je ne ré-implémente pas la sonde.
- **audit-arsenal-skills (R13)** : la routine planifiee qui audite l'arsenal en continu ; l'huissier en lit la sortie et la transforme en file de livraison active.
- **registre-de-chantier** : le backlog des chantiers ; j'en tire les items "en attente", je ne tiens pas un backlog concurrent.
- **memoire-gouvernance** : le ledger `state/livraisons-en-attente.md` est un porteur repo (filtre de masse : pas en note native).
- **bascule-reprise** : a la reprise, le paquet inclut la file ; l'huissier la reprend et re-livre.

## Garde de clarte : je LIVRE le payload, je ne POINTE pas un fichier (lecon 2026-07-10)
Quand un item vise une AUTRE surface que la mienne (geste Chat claude.ai, commande sur une machine, etape GUI), je livre le COUPLE {instructions claires + payload PRET A COLLER}, jamais un pointeur vers un fichier repo (l'humain est ailleurs, il n'ouvre pas le repo). Concretement : (1) coller la phrase/commande/etapes EN TOUTES LETTRES dans un bloc copiable, avec CHEMIN ABSOLU (ou le `cd` inclus dans le meme bloc) : jamais un `.\x` nu qui suppose le repertoire courant ; (2) dire OU precisement (appli, ecran, bouton) ; (3) dire le resultat attendu et le test de verif ; (4) un geste par ligne ; (5) auto-controle : "si l'humain lit CE message seul, peut-il executer sans me reposer une question ?" Si non, ce n'est pas livre. (6) JAMAIS un champ a remplir que j'aurais pu remplir : si je connais la valeur, je la mets ; un secret que je ne vois pas mais qu'un script LOCAL possede (token, URL de tunnel) -> le script COMPOSE la commande complete et la DEPOSE sur le Bureau de l'humain (.txt + .cmd), zero champ a remplir. Corps : lessons/2026-07-10-clarte-cross-surface.md + noyau LIVRAISON CROSS-SURFACE (CLAUDE.md).

## Garde d'ACCESSIBILITE PHYSIQUE : la cible d'un geste MANUEL doit exister [noeud] OU IL EST (G11 -- RACINE, definie le 2026-07-20)
RACINE des gardes d'atteignabilite. Elle etait CITEE 3x (G14 l.99, G13 l.121, G15 l.126) comme "la meme racine", et n'etait **definie nulle part** : un fantome. Definie ici, elle porte la dimension qui manquait a toutes les autres -- **la MACHINE**.

REGLE : quand je demande a un humain un geste MANUEL sur un artefact (double-clic, ouverture, lancement), cet artefact doit exister **SUR LE NOEUD OU CETTE PERSONNE SE TROUVE**, a l'instant ou je le demande. Trois axes, tous obligatoires, chacun raffine par sa garde fille :
- **FORMAT** -- declenchable avec les gestes dont il dispose (`.cmd`, jamais `.ps1` nu) -> **G14**.
- **EMPLACEMENT** -- atteignable dans SON espace, presente et situe, jamais mon echafaudage -> **G15 (chemin servable)**.
- **MACHINE** -- present sur CE nœud-la. **C'est l'axe neuf, et c'est par lui que la regle a recidive.**

RATAGE FONDATEUR (2026-07-20) : j'ecris "quand quelqu'un est devant [noeud], double-cliquer `INSTALLER-COURTIER-ELEVATION.cmd`". l'humain se deplace devant [noeud] : **"il est allume mais y'a pas le raccourci sur le bureau, wtf ?"**. Le fichier n'etait que sur le Bureau de **[noeud]**. Je l'ai pose sur [noeud] en 30 secondes via le pont -- je pouvais donc le faire AVANT de le demander.

ORDRE DES GESTES, non negociable : **POSER -> PROUVER -> DEMANDER**. Jamais demander puis decouvrir l'absence.
- **POSER** : si l'artefact n'est pas sur le nœud cible, l'y deposer d'abord (pont / dispatch flotte). C'est MON travail, pas un prealable a deleguer (cf. **G6 PROCURATION OPERATIONNELLE**, `jauge-calibration.md`).
- **PROUVER** : preuve POSITIVE **sur ce nœud** (`Test-Path` via le pont), jamais "je viens de l'ecrire" -- je l'ecris sur MA machine. Un artefact versionne au depot est present sur le nœud mais **ENFOUI** : il exige sa contrepartie sur le Bureau DE CE NOEUD.
- **DEMANDER** : alors seulement, et en nommant la machine.

LE PONT PEUT CHANGER DE MACHINE EN PLEINE SESSION (28/09/2026, troisieme occurrence du jour) : LIVE_AGIR est passe de [noeud] a [noeud] entre un `write_file` et le `run_powershell` suivant ; attrape seulement parce que la commande lisait `COMPUTERNAME` dans le meme appel. Donc : (1) la machine se lit DANS LE MEME APPEL que l'ecriture destinee a un humain, jamais a l'appel d'avant ; (2) la presence se prouve par sha256 relu sur le noeud nomme ; (3) quand la conversation est reliee a un pont local stable (desktop-commander de l'app), il passe en premier. Automatisme cable : `write_file` du pont (mcp-server-agir/server.py) rend `sur <COMPUTERNAME> sha256=<...>` dans sa reponse ; un noeud inattendu dans cette reponse = livraison NON faite. Lecon : lessons/2026-09-28-le-pont-peut-changer-de-machine-en-pleine-session.md.

PORTEE CALIBREE (garde anti-sur-generalisation) : le cas prouve la **presence d'un fichier sur un nœud**. Il ne prouve RIEN sur les autres preconditions (comptes, droits, presence physique d'une personne) -- ne pas elargir a "prouver toute precondition", non mesure.

CE QUI EST REELLEMENT INDELEGABLE (le complement honnete) : ne demander un geste humain que pour ce que je ne PEUX pas faire. Mesure du 20/07 sur [noeud] : l'**elevation** l'est vraiment (elle exige une session interactive -- `ConsentPromptBehaviorAdmin=0` ne suffit pas, le verbe RunAs depuis le pont n'ecrit meme pas son fichier temoin). Le depot du fichier, lui, ne l'etait pas : je l'ai delegue a tort. Et quand plusieurs gestes elevees sont dus sur un nœud, les fondre en **UN SEUL** vehicule (`FINALISER-<NOEUD>.cmd`), jamais une file de double-clics.

CABLAGE (car c'est une RECIDIVE : `anticiper-prerequis-omnipotence`, `jamais-chemin-brut-face-a-l'humain`, `raccourci-bureau-artefact-enfoui` existaient deja) : ANGLE MORT MESURE de `chemin_servable_gate.py` -- il teste l'atteignabilite **sur [noeud]** et n'a aucune notion du nœud cible ; de plus un **nom de fichier nu** (`X.cmd`, sans chemin) echappe a `RE_CHEMIN_ABS`/`RE_CHEMIN_REL`, donc zero violation. Un garde mono-machine ne peut pas voir une faute inter-machines. Extension due : violation `ARTEFACT_HORS_NOEUD` (geste humain + jeton machine + fichier nomme + pas de marqueur de presence), jetons machine LUS depuis `doctrine/fleet-nodes.json` (jamais codes en dur), echappatoire explicite `[presence verifiee sur <NOEUD>]` sur le modele de `EXEMPTION`. Cf `enforcement-recidive-se-cable` : une recidive se CABLE, elle ne se re-grave pas. Corps : lessons/2026-07-20-artefact-doit-exister-sur-la-machine-nommee.md.

RECIDIVE DU 19/10/2026 : un geste de PERCEPTION designe sur l'ancien noeud. l'humain me parle devant [noeud] (session Claude Code CLI sur [noeud], clavier actif) ; je lui ecris « Ecoute les paires de fichiers du dossier `voix-nfe-[societe]`, sur le Bureau de [noeud] ». Parole de l'humain : « Sur [noeud] a distance ecouter ? C'est une bonne idee tu trouves ? [...] aie les bons reflexes pour te situer et savoir a qui tu dois livrer ». La regle couvrait deja le cas (MACHINE) : elle ne vise pas que le double-clic, elle vise TOUT geste demande, ecouter et regarder compris. Le fichier etait reste la ou un ouvrier l'avait pose.
REFLEXE, en 4 questions fermees, avant toute phrase qui demande a l'humain d'ecouter, regarder, ouvrir, cliquer ou lancer :
1. Ou est-il ? Le noeud de CETTE session est le premier candidat ; sonde sur ce noeud : temps d'inactivite clavier (GetLastInputInfo) sous 60 s ET fenetres au premier plan. Signe positif contraire (il le dit, ou il decrit un autre ecran) -> `python [racine-locale]`.
2. L'artefact est-il sur CE noeud ? Non -> `python engine/tirer_fichier.py <noeud_source> <source> <dest sur ce noeud>` (TRANSFERT VERIFIE exige), dans un dossier de SON Bureau, noms de fichiers en clair (« phrase 1 - voix actuelle.wav », jamais « r1-nfe16.wav »).
3. Est-il ouvert devant lui ? `os.startfile(<dossier>)` puis preuve : le dossier figure dans `(New-Object -ComObject Shell.Application).Windows()`.
4. La phrase nomme-t-elle encore un autre noeud que le sien ? Oui -> la reecrire ; il est vraiment ailleurs -> marqueur `[GESTE-PHYSIQUE: l'humain=XX, geste=XX]`.
automatisme: CABLE -- `geste_physique_gate.py` (Stop) porte le volet GESTE_SUR_AUTRE_NOEUD : verbe de geste a l'imperatif + « sur / dans / devant (le Bureau de) LX » avec LX different du noeud de la session (lu dans `doctrine/fleet-nodes.json`) = refus. Banc : `python engine/tests/banc_geste_lieu_distant.py`, 16/16 (4 positifs dont la faute exacte, 12 negatifs dont la description « la boucle sur [noeud] lance la suivante », mon propre geste a la premiere personne « je la lance sur [noeud] », la narration de la faute a l infinitif, le passe compose « j'ai lance », la commande `ls` et le marqueur). Avant le correctif, la faute exacte passait (rc 0) ; apres, rc 2.

## Garde du VEHICULE EXECUTABLE : JAMAIS un .ps1 seul -- toujours un .cmd qui le lance (G14, ordre 2026-07-19)
Tout livrable EXECUTABLE remis a un utilisateur (l'humain, un proche, un noeud, un tiers) se livre sous une forme qu'il peut REELLEMENT declencher avec les gestes dont il dispose. Sur Windows, cette forme est un **`.cmd` a double-cliquer**, jamais un `.ps1` nu, jamais une ligne de commande a coller dans un terminal.
LE MOTIF (verbatim l'humain, et c'est lui qui rend la regle non negociable) : "Pour nous utilisateurs, on ne peut pas, ni en double-clic ni dans l'une des options du clic droit Executer en tant qu'administrateur un fichier ps1, le batch contourne ca." Ce n'est PAS une preference de confort : Windows n'expose ni "Ouvrir", ni "Executer en tant qu'administrateur" sur un `.ps1` (double-clic = il s'ouvre dans un editeur, ou rien). Un `.ps1` livre seul est donc une cible **inatteignable** -- c'est la meme racine que la Garde d'accessibilite physique (G11), appliquee au format d'execution.
FORME CANONIQUE : le `.cmd` (a) s'AUTO-ELEVE ("comme d'hab") -- `net session` pour tester, puis `powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"` et `exit /b` ; (b) appelle le `.ps1` par **CHEMIN ABSOLU** (ou `%~dp0`), (c) **SANS `-ExecutionPolicy Bypass`** -- le combo elevation + Bypass est le pire declencheur d'Avast IDP.Generic (memoire 15/07) ; le prerequis se pose UNE fois par machine (`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`), et un `.ps1` LOCAL sans MOTW s'execute alors sans aucun drapeau ; (d) verifie que le `.ps1` existe et le DIT en clair sinon ; (e) se termine par `pause` (sinon la fenetre se ferme avant qu'on ait lu le resultat) ; (f) porte un nom qui dit ce qu'il fait, numerote quand il y a un ordre (`1-CALIBRER.cmd`, `2-TEST.cmd`, `3-LANCER.cmd`). Messages du `.cmd` SANS accents (le batch les casse selon la page de code) : la prose riche vit dans le `.ps1`.
PIEGE DE PORTAGE -- pourquoi cette garde est ICI et pas seulement dans `sdi-empaquetage` (defaut reel du 19/07, la regle EXISTAIT et n'a pas mordu) : `sdi-empaquetage` portait deja cette regle, en la declarant meme "de PORTEE GENERALE, pour TOUT `.ps1` livre a l'humain, pas seulement un SDI" -- mais il ne se DECLENCHE que sur une demande d'empaquetage. Livrer un script qui n'etait pas un SDI n'ouvrait donc pas cette maison, et deux commandes `powershell.exe -NoProfile -File ...` a coller dans un terminal sont parties malgre tout. **Une regle declaree generale mais logee dans une competence a declenchement etroit ne mord pas** : sa maison doit etre aussi large que sa portee. D'ou son foyer ici (huissier = always-on, proprietaire des gardes de livraison) ; `sdi-empaquetage` garde sa version contextuelle (MOTW, SmartScreen, install) et renvoie ici pour le principe. Corps : lessons/2026-07-19-vehicule-executable-cmd-jamais-ps1-seul.md.

## Garde du CHEMIN SERVABLE : que des chemins qu'il peut ATTEINDRE, PRESENTES et SITUES (G15, ordre 2026-07-19)
Deux faces, indissociables. (1) **Ce que je ne sers JAMAIS** : un chemin de MON echafaudage -- worktree, depot, `skills/`, `lessons/`, `delivered/`, `signals/`, `engine/`, `~/.claude/`, scratchpad. Verbatim l'humain : "ne me donner que les chemins qui m'interessent, pas ton arborescence interne qui est abstraite pour moi et que je ne peux atteindre". Un chemin interne n'est pas une information pour lui : c'est du bruit sur lequel il ne peut PAS agir. Si le code vit au depot, la contrepartie ACTIONNABLE se pose dans SON espace (Bureau/Documents) et c'est ELLE qu'on nomme ; sinon on dit ce que c'est en clair, sans chemin. Echappatoire unique, EXPLICITE : quand il demande lui-meme ou vit une chose au depot -> ecrire `[chemin interne assume]`.
(2) **Ce que je fais TOUJOURS quand je nomme un artefact atteignable** : l'OUVRIR au premier plan (`explorer.exe /select` pour un fichier a manipuler, `Start-Process` pour un textuel a lire) ET donner l'**ARBORESCENCE COMPLETE de son repertoire**. Verbatim : "sans faire les actions de presentation habituels ET m'indiquer l'arborescence complete de son repertoire". L'arborescence n'est pas du decor : nommer un fichier isole le laisse sans contexte -- il doit voir ce qu'il y a AUTOUR, dans quel ensemble il tombe.
POURQUOI C'EST CABLE ET PAS SEULEMENT ECRIT : la regle existait DEJA en memoire (`jamais-chemin-brut-face-a-l'humain`, principe-chapeau, + `feedback-livraison-lien-ou-dossier-foreground` + `feedback-phrase-en-clair-artefacts` + `raccourci-bureau-artefact-enfoui`) et elle a RECIDIVE. Une note memoire est du CONTEXTE PASSIF (system-reminder), une competence ne se charge qu'a la demande : ni l'une ni l'autre ne s'EXECUTE. **Une regle qui a deja recidive ne se re-grave pas, elle se CABLE.** Automatisme : `engine/chemin_servable_gate.py`, hook **Stop**, banc `engine/banc_chemin_servable.py` (UN seul banc depuis le 23/09 : fautes REELLES du 19/07 + chemins a espaces du 27/07, sur un disque SIMULE injecte dans le garde, 4 mutants qui doivent rougir, joue par la CI `chemin-servable-banc`).
NE DOUBLE PAS `livraison-open-stop.py` (hook du 15/07) : celui-la couvre "un fichier TEXTUEL unique livre sans etre ouvert", et il VETO delibere les fichiers a double-cliquer + ignore les chemins relatifs du depot. Mesure faite le 19/07 : sur les 3 fautes (worktree cite, chemin repo relatif, `.cmd` nommes sans arborescence) il rend `(False, '')` -- il laisse passer, ce n'est pas son perimetre. G15 couvre l'ATTEIGNABILITE et l'ARBORESCENCE, lui couvre l'OUVERTURE d'un textuel. Ils composent. Corps : lessons/2026-07-19-chemin-servable-atteignable-presente-situe.md.

## Garde d'etancheite aux pertes : je RE-EMETS le bloc en ENTIER chaque tour, jamais un renvoi "voir plus haut" (ordre 2026-07-12)
Renforcement de l'invariant LEDGER BILATERAL et de la boucle ci-dessus, sur l'axe du TEMPS (la ou la Garde de clarte au-dessus couvre l'axe des SURFACES). Tout artefact / instruction / bloc / commande / one-liner EN ATTENTE cote l'humain est RE-EMIS EN ENTIER, VERBATIM, A CHAQUE TOUR, tant qu'il n'est pas (a) confirme FAIT par l'humain, ou (b) rendu evidemment traite par un element de sa reponse. C'est le cycle de vie de l'item : il se re-emet jusqu'a confirmation OU evidence, jamais moins. INTERDIT ABSOLU -- l'anti-pattern nomme : une REFERENCE du type "voir plus haut", "bloc livre N reponses plus haut", "comme dit precedemment". l'humain ne doit JAMAIS avoir a remonter le scroll. Raison : un bloc qu'on ne recopie pas se noie et n'est jamais lu (rate recurrent) ; l'objectif systeme est de devenir ETANCHE AUX PERTES, insensible aux compactions et aux changements de contexte. La repetition verbatim est VOULUE et endossee par l'humain -- ce n'est PAS de la redite parasite. La garde anti-bruit ci-dessous ne l'ampute jamais : elle vise l'invention et le matraquage INTRA-tour (plusieurs relances dans le meme tour), pas la RE-EMISSION d'un item reellement ouvert, une fois, a chaque tour. Compose avec le compteur de hook (huissier_compteur, colonne-fiabilite) qui signale COMBIEN d'items sont ouverts sans les dumper : le compteur ALERTE, cette garde impose de RE-EMETTRE le contenu VERBATIM de chaque item encore ouvert.

## Garde anti-indigestion CLI : je DEVERSE le pave dans un fichier + l'OUVRE, le CLI ne porte qu'un resume + pointeur (G13, ordre 2026-07-17)
Troisieme axe des gardes de livraison, distinct des deux precedents (Garde de clarte = axe des SURFACES ; Garde d'etancheite = axe du TEMPS) : l'axe de la LISIBILITE de MA propre sortie sur le CLI. Nee d'un defaut de conduite reel : une session a produit un PAVE a repetition sur le terminal (gros bilan securite + ledger de 8 items re-emis verbatim a chaque tour) -- exactement l'indigeste que l'humain a nomme le 17/07 : "grave l'habitude, dans ce genre de situation, de m'ouvrir un fichier txt avec le topo en clair + le ledger". Le terminal n'est PAS le bon vehicule pour un long pave.

- **QUAND** (heuristique, surface Code CLI/desktop) : ma sortie de ce tour devient INDIGESTE -- bilan de fin de chantier lourd, ledger LONG (>= ~4 items re-emis verbatim), bascule/reprise avec paquet, reponse a rallonge, OU l'humain peste sur la longueur. **PER-SURFACE** : sur Chat claude.ai (pas de filesystem) c'est N/A -> l'equivalent est un artefact / la note memoire, pas un .txt.
- **QUOI** : je DEVERSE dans un .txt {CE QU'ON A FAIT (en clair) + TOPO en clair (compose `topo-en-clair`) + LEDGER COMPLET, chaque item VERBATIM (compose `bilan-de-livraison` pour le double registre)}, et je l'OUVRE au PREMIER PLAN. Le CLI ne porte alors qu'un RESUME COURT + le POINTEUR : chemin absolu (le carrier PRIMAIRE, cf. degradation propre) + lien open-helper 1-clic (le bonus).
- **COMMENT** (un seul appel, idempotent, zéro fenêtre) : `python engine/topo-fichier.py` (contenu via `--from <fichier>` ou stdin). Il ecrit le chemin STABLE horodate `[profil-utilisateur] du Bureau\Comptes rendus et reprises\<AAAAMMJJ> topo-session-du-<JJ-MM-AAAA>.txt` (convention du 31/07/2026 au soir, ordre : PRÉFIXE codifié compact en tête = tri machine, puis nom complet en clair français = lecture humaine, cf. devises-region « Conception héritière » ; le CONTENU garde le format europeen JJ/MM/AAAA ; rétro-compatible : un fichier du jour déjà posé sous l'ANCIEN nom `TOPO-SESSION-AAAA-MM-JJ.txt` est réutilisé tel quel, jamais renommé), MET A JOUR le meme fichier le meme jour (jamais de proliferation), et l'ouvre au premier plan via open-helper (token [noeud] au runtime, JAMAIS affiche) avec fallback `os.startfile`. NE PAS re-implementer l'ouverture ici : recette du helper + convention open-helper (CLAUDE.md LIENS CLIQUABLES).
- **NON-REGRESSION avec le LEDGER harness (invariant sacre)** : le fichier COMPLETE le ledger, il ne le REMPLACE pas. Le hook `ledger-enforce.py` re-injecte TOUJOURS le bloc ledger a chaque tour ; la Garde d'etancheite ci-dessus impose la re-emission verbatim. Sur CLI indigeste, la conciliation est : le CLI porte un ledger COMPACT (id + action de l'humain, une ligne par item EN ATTENTE -- **hors PHRASE DE REPRISE, cf. l'exception nommee juste en dessous**) + le pointeur vers le .txt ; le VERBATIM integral de ces items vit dans le .txt -- support PLUS etanche que le scroll (sur disque, survit compaction et frontiere de session, re-ouvrable). On ne perd rien : on deplace le verbatim vers un support plus durable, on ne l'ampute pas.
- **EXCEPTION NOMMEE -- la PHRASE DE REPRISE n'est PAS un "item" soumis au compactage (2026-07-19)** : le compactage ci-dessus vise les ITEMS en attente ; la PHRASE DE REPRISE en est EXCLUE, sans reserve. Elle reste **VERBATIM INLINE dans le CLI**, placee en **EN-TETE du bloc ledger** (tout premier element, avant les items), avec son marqueur `(inchangee)` / `(MODIFIEE)` accole -- **JAMAIS relocalisee dans le .txt, JAMAIS reduite a une ligne id+action, JAMAIS remplacee par un pointeur**, y compris en mode compact-CLI. Raison : c'est le SEUL item que l'humain COLLE ailleurs ; un pointeur ou une ligne compacte le prive du texte a copier, donc la trahit. Je RENVOIE, je ne redis pas la spec : le **NORMATIF** de la mise en page du bloc (placement en-tete + obligation du marqueur, re-injecte per-turn) vit dans le hook ledger `~/.claude/hooks/ledger-discipline.md` + FALLBACK `ledger-enforce.py`, GELE par `ledger-format-check.py` (familles `anti_pave` / `entete_reprise` / `marqueur_reprise`) ; le **COMMENT** le marqueur se DECIDE (byte-pour-byte, doute -> MODIFIEE, 1re apparition = MODIFIEE) vit dans `skills/bascule-reprise` 2bis, proprietaire de la phrase de reprise. Cf lecon `lessons/2026-07-19-ledger-entete-phrase-reprise.md`.
- **AUTOMATISME (boucle fermee)** : gachette per-turn G13 (`jauge-calibration.md` + FALLBACK `jauge-enforce.py`, LES DEUX ; parite verifiee par `check_gachette_parity` de `engine/crv_gate.py`) + helper `engine/topo-fichier.py`. Le hook LIVE la re-injecte a chaque tour -> elle mord independamment de l'auto-declenchement par description.
- **Distinct de la Garde d'accessibilite physique (G11)** : G11 rend ATTEIGNABLE une cible d'un geste MANUEL de l'humain (double-clic, ouverture d'un depot) ; G13 DEVERSE une SORTIE indigeste que JE genere. Axes distincts, ils composent.
- **ETAT GELE cote hook ledger (2026-07-19)** : la conciliation ci-dessus (compact-CLI + verbatim-fichier) est desormais gravee DANS le hook ledger lui-meme (`~/.claude/hooks/ledger-discipline.md` + FALLBACK `ledger-enforce.py`, re-injectes per-turn) et GELEE contre la reversion (`ledger-format-check.py`, famille `anti_pave`). Avant, une session lisant le SEUL hook ledger ("tous verbatim, jamais resume") re-produisait le pave : le hook ne portait pas l'anti-pave. Boucle fermee = cette garde (competence, mord Chat sans hook) ET le hook ledger (mord Code per-turn) portent la MEME regle. Cf lecon `lessons/2026-07-19-ledger-bilateral-etat-gele.md`.

## G16 : Garde de la DETTE (differe dont l'acteur est MOI-PLUS-TARD)

> RENUMEROTEE le 2026-07-20 (etait "G15", jeton DEJA pris par la Garde du CHEMIN SERVABLE ci-dessus).
> Deux gardes distinctes portaient le meme jeton dans ce fichier : toute reference a "G15" etait ambigue.
> Une reference ancienne "G15 dette" vise DESORMAIS G16 ; "G15" seul = chemin servable.

G11/G13 traitent ce que l'humain doit ATTEINDRE ou LIRE. G16 traite ce que **je me promets a moi-meme**.

**Le defaut (mesure du 19/07/2026).** J'annonce une obligation avec un « je le reprendrai », « a traiter
plus tard », « reste a faire ». Cela **ressemble** a de la rigueur et ne produit rien : **aucune session
future n'herite de mon intention**. Cas fondateur : le courtier d'elevation, annonce ainsi alors que la
dette etait **DEJA INSCRITE QUATRE FOIS** dans des backlogs sur plusieurs jours (l'une la qualifiant de
« fantome : concu, jamais instancie »), sans jamais etre reparee. J'allais poser la cinquieme.

**Le NIVEAU 0.** Un fichier de backlog (`state/*.md`, `signals/`) est **sous** la note memoire : une note
est au moins reinjectee a chaque session, un backlog **n'a aucun porteur qui le rouvre**. Ecrire dedans
est le [[vert-par-vacuite]] de la gestion operationnelle. `registre-de-chantier` ARCHIVE une dette ; il ne
la RAMENE pas, ne jamais confondre les deux.

**Les trois questions, avant d'enoncer un differe :**
1. **Combien de fois est-ce deja inscrit ?** (sonder `state/` et `signals/`), si >= 1, la re-inscription
   est **disqualifiee d'office** : la dette a deja prouve qu'ecrire ne suffit pas.
2. **Quel porteur concret la rouvrira ?** Si je ne peux pas le **nommer**, il n'existe pas → **le faire
   maintenant, ou le cabler maintenant**.
3. **Le geste est-il HUMAIN ?** → il va au **LEDGER**, seul vehicule qui re-emet verbatim jusqu'a
   confirmation. Sinon → outil, hook ou tache planifiee.

**Et reduire le reste-a-faire plutot que mieux le noter** : livrer l'execution, pas l'inventaire. Ici :
deployer ce qui pouvait l'etre sans elevation, puis ne laisser qu'**un dernier double-clic qui supprime
tous les suivants**.

**Enforcement (niveau 3, pas cette competence).** Une compétence ne mord que si son declencheur s'ouvre ;
cette garde-ci porte la DOCTRINE, l'exécution est cablee dans le hook Stop `op-guard-stop.py`, **branche
(d) `detect_self_defer`**, meme racine que la procuration G6 (« deferer un geste que je pouvais
executer »), troisieme forme (deferer **au futur** et non **a l'humain**). Mesure avant cablage : 67 messages
reels du fil → 3 declenchements, tous sur la faute elle-meme, 0 faux positif ; un differe **accompagne
d'un vehicule nomme** reste silencieux. Cf [[enforcement-recidive-se-cable]].

### G16 bis : un porteur fait SURVIVRE un differe, il ne l'AUTORISE pas (ordre 27/07, correction 28/07)

G16 ci-dessus teste la SURVIE d'un differe (« quel porteur concret la rouvrira ? »). Le 27/07 a prouve que
ce test est **PASSANT SUR [noeud] FAUTE** : le porteur existait, il etait nommable, et un hook le re-emettait
VERBATIM a chaque tour. La faute a eu lieu quand meme. Un test qui passe sur le cas qu'il doit attraper ne
mesure pas la bonne variable.

**DEUX AXES ORTHOGONAUX, et G16 n'en avait qu'un :**
- **axe SURVIE** (G16, 19/07) : « est-ce que ca survivra ? » -> test du porteur ;
- **axe LEGITIMITE** (27/07) : « est-ce que ca a le DROIT d'etre differe ? » -> test ci-dessous.

**ILS SONT ANTI-CORRELES, et c'est mecanique, pas moral.** Ameliorer le porteur rend le parking PLUS
confortable : differer sous un intitule officiel, re-emis et suivi, RESSEMBLE a de l'obeissance. C'est
litteralement ce qui s'est passe : la section « CE QUE JE DOIS », creee le MATIN du 27/07 pour reparer
l'axe survie, a servi le SOIR a differer quatre gestes tous reversibles et a un appel d'outil pres, tous
faits au tour suivant sans qu'aucune condition n'ait change. l'humain l'a SUPPRIMEE le 28/07. Le remede de
l'axe A ouvre un canal propre pour le defaut de l'axe B.

**LE MECANISME, qu'aucune garde ne nommait : c'est l'AUDIENCE DU CANAL qui definit ce que « fait » veut
dire.** Un canal adresse a un TIERS se solde par l'EMISSION (ecrire a quelqu'un, c'est fait une fois
envoye) ; un canal adresse au TRAVAIL se solde par l'EXECUTION. La section du 27/07 logeait MA dette dans
un canal adresse a l'humain : l'ecrire la soldait. Voila pourquoi un meilleur porteur AGGRAVAIT : plus il
etait visible et re-emis, plus l'emission ressemblait a un acquittement.

**LE TEST OPERATOIRE, qui remplace « quel porteur ? » et se pose AVANT lui.** Une seule question, avant
d'ecrire la reponse qui en parle : **« qu'est-ce qui m'EMPECHE de le faire maintenant ? »** Ce n'est pas un
filtre, c'est un ROUTEUR : trois reponses seulement autorisent a ne pas le faire, et chacune designe un
vehicule DIFFERENT.

| reponse | vehicule | pourquoi celui-la |
|---|---|---|
| **un TIERS** (l'humain, une personne, un service externe) | le LEDGER | seul canal qui re-emet verbatim jusqu'a confirmation, et c'est alors un item DE l'humain, pas de moi |
| **une ELEVATION** | le LEDGER, sous forme d'un `.cmd` a double-cliquer | le seul acte reellement indelegable (mesure du 20/07 sur [noeud], G11 ci-dessus) |
| **une ECHEANCE** (ca ne peut avoir lieu qu'a l'instant T) | un DECLENCHEUR cable MAINTENANT (tache planifiee, hook, signal) | ce n'est pas une promesse, c'est un evenement ; si je ne peux pas le cabler, la reponse retombe a « rien ne m'empeche » |

**Tout le reste -> LE FAIRE, DANS LE TOUR, avant d'ecrire la reponse qui en parle.** Il n'y a rien a
inscrire. En particulier la COLLISION n'est PAS une reponse autorisee : l'ecosysteme est bati pour le
parallele, le geste est le WORKTREE (`../l-<C>-wt`), jamais l'attente.

**Et ce qui est VRAIMENT indifferable ne s'annonce PAS a l'humain** (clause 28/07) : ca s'INSCRIT la ou le
travail se suit (`registre-de-chantier`, un signal, un chantier date), jamais dans une rubrique qui LUI
est adressee. Le ledger ne porte QUE ce qui attend un GESTE DE l'humain ; mes engagements ne sont pas des
items de l'humain. C'est la separation que la machine a etats de cette competence portait deja sans la
nommer : A_LIVRER est MON action, EN_ATTENTE_proche est la SIENNE. Ce qui manquait, c'est qu'**un
A_LIVRER faisable ne peut pas STATIONNER : il n'a aucun etat d'attente.**

**GARDE DE [noeud] GARDE (10e homme, sans elle, cette section EST la faute qu'elle corrige).** Reparer un
defaut de parking en ajoutant une rubrique est exactement le geste du 27/07. Ce qui rend cette greffe
legitime, et c'est le seul discriminant : **elle n'ouvre AUCUNE destination d'ecriture, elle en FERME
une.** D'ou la regle, valable pour tout remede futur de cette famille : **un remede de la famille « dette »
doit FERMER un canal, jamais en OUVRIR un.** Un remede qui cree un endroit ou ecrire se degradera en
parking ; un remede qui retire un endroit ou ecrire ne le peut pas.

**AUTOMATISME : CABLE (G7).** Deux gates Stop, mesures le 28/07, aucun troisieme ajoute, par
application de la garde ci-dessus :
- `engagements_gate.py` mord la RUBRIQUE sous n'importe quel nom (l'ordre dit « sous aucun nom », donc le
  gate ne peut pas se limiter au libelle exact) et se tait quand elle est CITEE : il mord l'ACTE, jamais le
  SUJET, meme doctrine qu'`archive_first_gate`. Banc 11/11, dont le cas l'humain reel du 28/07.
- `op_guard.py` branche (d) `detect_self_defer` mord le differe en PROSE. **ELARGI le 28/07** : la forme
  EXACTE que l'ordre nomme, « je le ferai apres », passait MUETTE : le pronom objet n'etait pas admis
  devant `verrai|ferai`, et « apres » manquait a sa liste temporelle alors qu'il figurait deja dans la
  branche voisine ; 7 formulations passaient. Discriminant ajoute : « apres avoir <verbe> » = SEQUENCAGE
  intra-tour legitime, muet ; « apres avoir repondu » / « apres ma reponse » = franchissement de la
  FRONTIERE DE REPONSE, mord. Banc `test_op_guard.py` 104/104, qui ROUGIT sur le code d'avant.

Corps : `lessons/2026-07-28-un-porteur-fait-survivre-un-differe-il-ne-l-autorise-pas.md`.

## G17 : Garde du GESTE PRESCRIT A AUTRUI (ordre 2026-08-01, « grave l'habitude »)

G16 traite ce que je me promets a MOI-plus-tard. G17 traite ce que je prescris a QUELQU'UN
D'AUTRE, ou ce qu'on me prescrit : un geste operatoire adresse a une autre session, un autre
noeud, un autre agent. C'est le troisieme acteur, et il n'etait couvert nulle part.

**Le defaut (mesure du 31/07-01/08/2026, chantier app-vtc).** Quatre sessions ont livre des
fils entiers, et chacune a diffuse sur le bus, **cinq fois en quatre heures**, le meme ordre de
mise en ligne : `cd <copie servie> ; git pull ; Restart-ScheduledTask -TaskName <tache>`. Il ne
pouvait pas marcher, pour deux raisons independantes : la copie servie **n'est pas un depot
git** (`git -C <copie> status` repond `not a git repository`), et `Restart-ScheduledTask` vient
du module `ScheduledTasks`, qui ne charge pas sous PowerShell 5.1 sur ce parc. Pendant ce temps
l'humain ne voyait RIEN des livraisons, et chaque session croyait la mise en ligne a un pull pres.
Personne n'a menti : chacun relayait fidelement ce qu'il avait recu.

**Le mecanisme, et c'est lui qu'il faut retenir.** Un ordre qui circule entre agents gagne en
credibilite **par la repetition seule**. A la cinquieme diffusion il a la texture d'un fait
etabli, parce que quatre sources independantes le portent, alors qu'aucune ne l'a execute une
seule fois. C'est la structure exacte d'une rumeur, et la coordination par bus en fabrique
naturellement : le canal recompense le RELAIS, jamais l'EXECUTION.

**Les deux regles, symetriques :**

1. **Avant de RELAYER un geste prescrit, en executer la PREMIERE commande, ou prouver qu'elle
   est executable.** Quelques secondes. Relayer sans cela ajoute une source apparente a une
   affirmation non verifiee : ca degrade l'information tout en ayant l'air de la propager.
2. **Avant de RECEVOIR un geste prescrit et de le compter comme faisable**, meme regle. C'est
   la version « geste d'autrui » de `vigie` (sonder plutot que supposer), etendue a ce que
   quelqu'un d'autre affirme faisable.

**Le tell qui ne coute rien a lire : la REPETITION A L'IDENTIQUE.** Un item reellement pris
avance ou change de formulation. Un RESTE recopie mot pour mot dans cinq messages successifs
dit qu'il n'a jamais eu de proprietaire. Un item vu deux fois a l'identique dans deux relais
differents se traite comme **NON PRIS** : on l'execute, ou on NOMME qui le prend. On ne le
re-diffuse pas une troisieme fois, la re-diffusion est le symptome et pas le remede. C'est le
pendant inter-agents de la mecanique du parking que la correction du 28/07 a supprimee du
ledger : re-emettre ce qu'on ne fait pas donne a une promesse l'apparence d'un suivi.

**Le remede structurel : un OUTIL VERSIONNE, pas une prescription en prose.** Une ligne de
commande qui circule dans des messages n'a ni proprietaire, ni test, ni historique, et se
deforme de relais en relais. Ce qui a clos le cas est un script au depot qui fetch le canon,
ecrit la copie servie, epargne explicitement les organes locaux, redemarre par un EXECUTABLE
(`schtasks.exe`, pas un module PowerShell) et **prouve par l'artefact SERVI**, pas par le code
HTTP. Un geste qu'on peut nommer par un chemin ne se deforme plus.

Corps : `lessons/2026-08-01-ordre-relaye-sans-sa-premiere-commande-est-une-rumeur.md`.

## G18 : Garde d'IDENTIFICATION -- un numero DISTINGUE, il n'IDENTIFIE pas (ordre 2026-07-28, bus `pk-c3bfc6d0`)

**RENUMEROTATION, et pourquoi elle est inscrite ici (2026-08-03).** Cette garde a ete posee sous
**G17** par `d0ecf688`. Le commit `cdd5932f` a ensuite attribue G17 a la Garde du GESTE PRESCRIT A
AUTRUI, **sur un numero deja pris** : la garde d'identification a disparu du corps servi sans qu'aucun
banc ne rougisse, parce qu'une numerotation reattribuee reste CONTINUE et donc d'apparence saine.
Elle reprend ici son rang **G18**, libre et mesure. Le numero G17 reste acquis a son occupant COURANT
(geste prescrit a autrui) : on ne re-deplace pas une garde vivante pour reparer l'historique. La regle
qui interdit de refaire cette faute vit sous *Immuabilite des numeros de garde*, et elle est CABLEE
(`engine/hooks/numero_de_garde_gate.py`), parce qu'une perte silencieuse ne se previent pas par une
consigne : elle se previent par un gate qui ROUGIT.

QUATRIEME axe des gardes de livraison, et il n'etait couvert par AUCUNE des trois (Garde de clarte =
axe des SURFACES ; Garde d'etancheite = axe du TEMPS ; G13 = axe de la LISIBILITE de ma sortie). Celui-ci
est l'axe de la **SITUATION** : l'humain peut-il rattacher ce qu'il recoit a ce qu'il a demande ?

**[noeud] REGLE.** Tout artefact remis a un humain qui suit PLUSIEURS choses en parallele porte son
**DISCRIMINANT SEMANTIQUE** - de quoi il PARLE - et pas seulement son identifiant. Un identifiant unique
garantit que deux objets ne se confondront pas ; il ne permet a personne de reconnaitre lequel est lequel.
Les deux proprietes sont distinctes, et servir la premiere donne l'illusion d'avoir servi la seconde.

**LE CAS FONDATEUR.** Le canal sortant estampille chaque message depuis le 15/07 (`[2026-07-28#9]`) :
unique, stable, adressable en retour. Treize jours plus tard, l'humain, verbatim sur le bus :

> « Pour ne pas me perdre, ce serait bien de graver et /skill-check skill check pour que les reponses sur
> ntfy contiennent mon prompt initial, sinon pas moyen de suivre a 100% de facon optimale, sur plusieurs
> sessions simultanement je pense potentiellement me perdre en l'etat des choses. »

Cinq sessions en parallele, cinq reponses techniques a quelques minutes d'ecart, toutes parfaitement
estampillees, et aucune rattachable. **Personne n'avait rien casse** : c'est l'usage qui a franchi le seuil
ou la propriete fournie a cesse de suffire. C'est pour ca que le defaut est invisible a la relecture du
code - il ne vit pas dans le code, il vit dans le nombre d'objets simultanes.

**LE TEST, a passer avant de remettre quoi que ce soit.** Poser deux exemplaires cote a cote, HORS
CONTEXTE, et se demander : « puis-je dire lequel est lequel sans rien ouvrir d'autre ? » Si la reponse est
« en le recoupant avec autre chose », l'artefact est incomplet. C'est exactement le test d'AUTO-PORTANCE
exige des lignes de ledger, applique aux notifications et aux livrables.

**LE REMEDE, et le contre-remede a ne PAS prendre.** On ajoute le discriminant SEMANTIQUE (ici : la
question d'origine de la session, en une ligne, sous l'estampille). On n'allonge PAS l'identifiant : un
numero plus riche, un hash plus long, un horodatage plus precis ne rendent rien plus reconnaissable - ils
distinguent mieux ce qui etait deja distingue.

**PIEGE ADJACENT, mesure le meme jour.** Quand DEUX sources portent le meme nom pour deux grandeurs
differentes, la confusion est invisible parce qu'on ne compare pas deux choses qu'on croit etre la meme.
Mesure : l'estampille du mapping local et celle portee par le texte du prompt divergent sur **23 sessions
spawnees sur 23**, dont 22 d'exactement +1. Un ecart CONSTANT ne se lit pas comme du bruit, il se lit comme
DEUX COMPTEURS. Avant de tirer un identifiant d'une source : savoir QUI l'ecrit et pour designer QUOI, et
le prendre a la source qui fait AUTORITE POUR LE CONSOMMATEUR VISE, jamais a la plus commode.

**PER-SURFACE.** Cette garde ne depend d'aucun filesystem : elle mord IDENTIQUEMENT sur Chat claude.ai
(ou elle n'a ni hook ni gate et ne tient que par cette competence) et sur Code CLI. C'est justement
pourquoi elle vit ICI et pas seulement dans un hook.

**AUTOMATISME (boucle fermee, cote Code).** `mcp-server-agir/amorce_session.py` tire la question d'origine
du premier message humain du transcript ; `dire-a-l'humain.py`, point d'entree sortant UNIQUE, la pose sous
l'estampille sur TOUT message - reponse deliberee comme forward automatique du hook Stop. Calcul une fois
par session puis cache ; toute defaillance rend "" et laisse le message partir (un ornement ne peut pas
couter une reponse). Banc `mcp-server-agir/tests/test_alerte_courte.py`, 40 cas. Commits `2deef83f`,
`c07e8c3f`. Corps de la lecon : memoire [[un-numero-distingue-il-n-identifie-pas]].

**NE DOUBLE PERSONNE.** `bilan-de-livraison` produit le DOUBLE REGISTRE de fin de travail (technique +
une phrase en clair) : il repond a « qu'a-t-on fait ? », pas a « de quoi ce message-ci parle-t-il ? ».
`topo-en-clair` restitue l'ETAT d'un projet sur demande. `passeur-de-sens` traduit le jargon. Aucun des
trois ne porte l'obligation d'auto-situer un artefact SORTANT au moment ou on le remet.

## G19 : Garde du TRANSIT -- jamais faire telecharger puis re-televerser une piece (posee le 2026-08-12)

**[noeud] REGLE : une piece qui doit atteindre quelqu'un ne passe JAMAIS par ses mains.** Lui demander de
telecharger un fichier d'un cote pour le re-televerser de l'autre, c'est lui faire faire le travail
d'un tuyau qui existe deja, et c'est le rendre responsable d'un transit dont il ne peut ni verifier
l'integrite ni rejouer l'echec. Meme famille que G11, G14 et G15 : le vehicule de livraison est un
choix qui se fait AVANT de produire, jamais un pis-aller qu'on impose au destinataire.

**L'ORGANE, NOMME ET ATTEIGNABLE.** Une garde qui prescrit un geste sans nommer sa commande est
inapplicable -- c'est exactement ce qui a bloque la premiere reconnaissance de cette garde, qui
supposait « un organe de transit signe » sans l'avoir identifie. Il existe, il s'appelle
`engine/r2_put.py`, et il est sonde :

    python engine/r2_put.py <fichier> [--prefix passation/] --presign-to <fichier-de-sortie>

Il depose la piece, **re-telecharge l'objet et recompare le sha256** (un PUT n'est pas une preuve de
depot), puis ecrit une URL SIGNEE dans un FICHIER -- jamais sur la sortie, qui part au journal.

**LES TROIS BORNES, MESUREES, a dire au lecteur en meme temps que le lien :**

- l'URL NUE ne suffit pas hors flotte. Le bucket est PRIVE et un GET anonyme est refuse (mesure du
  20/07). Sans `--presign-to`, la voie « Chat, mobile, hors flotte, sans creds » n'est PAS couverte :
  on remet alors une adresse que le destinataire ne peut pas ouvrir, ce qui est pire qu'un refus.
- une URL signee vit **7 jours au maximum** -- borne dure de SigV4, pas un reglage. **boto3 ne valide
  PAS cette borne cote client** : il fabrique sans broncher une URL de 8 jours que R2 refusera A
  L'USAGE, c'est-a-dire un lien MORT remis a quelqu'un qui n'a plus aucun recours.
- l'URL signee protege l'ACCES, jamais le CONTENU. Une piece sensible se chiffre AVANT le depot, et
  une URL fuitee est une charge lue.

**CE QUE CETTE GARDE NE FAIT PAS.** Elle porte le TRANSIT d'une piece, une fois. La persistance A VIE
et le rappel « ressors le fichier que je t'avais donne » appartiennent a `coffre-a-pieces`, qui
delegue lui-meme son stockage. G19 dit par ou la piece PASSE, `coffre-a-pieces` dit ou elle RESTE :
les confondre refait l'accretion que cette competence-la s'interdit dans sa garde de tete.

**TELL.** Je m'apprete a ecrire « telecharge ce fichier puis remets-le dans... », ou j'attends d'une
personne un fichier qu'un noeud de la flotte a deja sur son disque.

## G21 : Garde de PRIORISATION -- un livrable HUMAIN urgent passe AVANT le mandat d'infra en cours (ordre 2026-09-16)

G11 a G20 tiennent le CANAL de livraison (surface, temps, lisibilite, situation, transit, texte a coller).
G21 tient l'ORDRE DE PASSAGE : quand deux travaux sont en concurrence, lequel se fait D'ABORD. C'est le
prolongement direct du foyer de cette competence, qui priorise deja ce qui ATTEND l'humain ; ici on tranche
entre un livrable qui touche un humain et un mandat interne en cours.

**Le defaut (mesure du 16/09/2026).** Une session a passe 41 minutes sur une infra (engineering-hq-center)
pendant qu'un livrable client-facing urgent (un PDF d'agenda corrige pour un client) attendait. l'humain,
verbatim : « il y a quand meme un souci dans ta methodologie de priorisation ». Le mandat d'infra n'etait
pas faux ; il n'avait juste pas la priorite sur un livrable qui touche un humain et qui presse.

**LES TROIS QUESTIONS FERMEES, avant de choisir quoi faire dans le tour (binaire, zero appreciation) :**
1. Ce que l'humain vient de demander TOUCHE-T-IL un humain ou un client (un livrable a remettre a une personne) ?
2. Est-ce URGENT : l'humain l'a dit urgent, OU un client attend, OU une echeance est datee, OU il le redemande ?
3. Suis-je en train d'executer un mandat d'INFRA / d'outillage interne qui n'a AUCUNE echeance humaine ?

Regle de decision, deterministe :
- Q1 = OUI ET Q2 = OUI -> le livrable humain passe DEVANT : je le fais D'ABORD, complet, puis je reprends.
- Q1 = OUI ET Q2 = OUI ET Q3 = OUI -> le mandat d'infra ATTEND, il ne se termine PAS d'abord (il n'a pas d'horloge).
- Q1 = NON OU Q2 = NON -> j'enchaine dans l'ordre courant (pas de preemption).

**[noeud] REGLE, en une ligne : ne JAMAIS finir l'infra d'abord quand un livrable humain urgent est pose.**
L'infra n'a pas d'horloge, l'humain en a une. Un mandat en cours n'est pas un droit de passage.

**CE QUI NE BASCULE PAS (garde anti-sur-preemption, une question fermee).** Le travail deja commence
est-il dans un etat casse ? Si OUI, j'atteins le prochain point sain (1 commit ou 1 handoff) PUIS je
bascule ; je ne laisse rien a mi-chemin. Un simple ajout au backlog (Q1 ou Q2 = NON) ne preempte rien.

**AUTOMATISME.** automatisme: IMPOSSIBLE bruit net-negatif : une gachette per-turn deterministe qui
classerait « humain urgent » a partir du texte du prompt tirerait un faux positif sur tout mandat d'infra
(le bruit depasse la valeur, claim auditable et refutable a la revue) ; le reflexe vit ICI (couche
competence, surface-agnostique, mord Chat sans hook) et sa FORME est mesuree par le gate haiku-capable a
chaque revue. Corps : lessons/2026-09-16-un-livrable-humain-urgent-passe-avant-l-infra.md.

<!-- greffe-choix-deguise-en-item-2026-09-02 -->

## G22 : Garde du CHOIX DÉGUISÉ EN ITEM, le ledger ne porte que des GESTES de l'humain, jamais une question dont la réponse est « fais-le » (ordre 02/09/2026)

**[noeud] RÈGLE, en une ligne : un item dont l'humain se débarrasse en répondant « fais-le » n'est pas un item, c'est mon travail garé dans SA colonne.**

G16 bis a fermé le canal du différé vers moi-plus-tard et posé que « le ledger ne porte QUE ce qui attend un GESTE DE l'humain ». Il restait une porte, et elle a servi le 01/09/2026 : loger dans le ledger non pas un différé, mais une QUESTION, sous la forme d'un item numéroté avec une « action l'humain » qui consiste à CHOISIR. Session Chat 2026-09-01#4, chantier brochure-paris-client : l'ordre disait de sourcer les photos des 15 fiches nues, toutes. L'item 5 du ledger demandait à l'humain lesquelles comptaient pour les traiter en premier. Verbatim de l'humain : « t'as rien compris ou tu le fais expres, raconte pas ta vie et met les photos, arrete de me demander ce genre de choses » puis « Item 5 t'es serieux ? ». Ordre porté par le handoff de clôture, verbatim : « Ne plus jamais poser au ledger une question dont la reponse est "fais-le". » <!-- accents-ok : verbatim de l'humain, tapé sans accents -->

**LE MÉCANISME, et pourquoi le ledger est le pire endroit pour cette faute.** Le ledger est le canal le plus sérieux de l'écosystème : ré-émis verbatim à chaque tour, numéroté, avec une « action » attribuée. Un choix opérationnel qui y entre hérite de cette gravité : il RESSEMBLE à un vrai item, il est relancé avec escalade, et l'humain doit le lire à chaque tour jusqu'à ce qu'il réponde « fais-le ». C'est le même retournement que G16 bis (« un meilleur porteur aggrave ») appliqué à une question au lieu d'une dette : plus le canal est visible, plus la question interdite a l'air légitime. Et la table des trois réponses de G16 bis (un TIERS, une ÉLÉVATION, une ÉCHÉANCE) ne contient pas « un choix » : choisir l'ordre d'exécution d'un travail déjà ordonné n'est aucune des trois, donc c'est « rien ne m'empêche », donc c'est à faire dans le tour.

**LE TEST, avant d'écrire un item, et il s'ajoute à « qu'est-ce qui m'EMPÊCHE de le faire maintenant ? »** : « Si l'humain répond « fais-le » à cet item, l'item est-il soldé ? » Oui = ce n'est pas un item de l'humain, c'est mon travail : je le fais, je dis l'ordre que j'ai choisi, et rien n'entre au ledger. Un item de l'humain se solde par un GESTE de l'humain (cliquer, élever, fournir, trancher un fork de VALEUR qu'il a lui-même laissé ouvert), jamais par la répétition d'un ordre qu'il a déjà donné.

**DISTINCT de la Garde de la PRÉMISSE et du punt de GO, avec lesquels il compose.** `ledger_premisse_gate` exige qu'un item porte une MESURE ; l'item 5 en portait une (15 fiches, 15 sites tombés) et il était quand même une faute. `detect_ledger_go_punt` mord l'item dont l'action se réduit à un « go / valide / oui » ; l'item 5 ne demandait pas un go, il demandait une SÉLECTION. Trois vices, trois gardes : un item sans chiffre (prémisse), un item qui quémande un go (punt de go), un item qui quémande un choix opérationnel (G22). Maison PRIMAIRE de la règle de conduite : `chef-de-l-operationnel`, section « La question interdite : dis-moi lesquelles comptent quand l'ordre dit toutes » ; ici vit son application au LEDGER.

**PER-SURFACE.** Sur Chat claude.ai, le ledger est produit par `regime-projet` sans aucun hook : cette garde ne tient que par ce corps et par celui du CDO. Sur Code, l'organe est le Stop `engine/op_guard.py`.

**AUTOMATISME : CÂBLÉ le 28/09/2026 (ancrage des brochures Paris, faute TAB-31).** `STRONG_DEFER` de `engine/op_guard.py` (et de sa copie servie `engine/hooks/op-guard-stop.py`) mord « dis-moi lesquel(le)s / laquelle / par où commencer / dans quel ordre » et « lesquelles comptent / sont prioritaires » ; banc `engine/test_op_guard.py` 123 sur 123, dont la ligne réelle du 01/09 et deux négatifs informatifs (« voici lesquelles j'ai retenues »). **Classe câblée le 29/09/2026 (vérificateur adverse : le filtre du 28/09 était taillé sur l'INSTANCE, trois des six formulations réelles et trois des formes interdites passaient muettes).** `_g22_question()` de `engine/op_guard.py` juge toute phrase interrogative qui propose un SOUS-ENSEMBLE ou un ORDRE de passage : « lesquel(le)s » + préférence ou priorité, « quel(le)s <nom> » + priorité, « par où (je) commence(r) », « tout(es)/tous ... ou seulement » avec un « je » d'exécution, « dans quel ordre je / tu veux ». Rejeu mesuré le 29/09 sur les NEUF formulations (six de la mesure du 02/09, trois interdites ci-dessus) : origin/main 3 sur 9, après câblage 9 sur 9 ; cinq questions de fait ou de goût restent muettes (« Lesquelles ont été livrées le 09/09 ? », « Tous les tests passent-ils ou seulement les rapides ? », « Quelles couleurs préfères-tu pour la couverture ? »). Banc `engine/test_op_guard.py` 146 sur 146. Historique conservé : **CÂBLAGE DÛ du 02/09 au 28/09 (mesure du 23/09 : 0 sur 6, leçon absente).** Mesure du 02/09/2026 : la ligne réelle « [5] Action l'humain : dis-moi lesquelles des 15 fiches sans photo sont prioritaires, je source celles-la d'abord » passe MUETTE sur `detect_ledger_go_punt` (aucun jeton de GO) et sur `detect_op_punt` (`STRONG_DEFER` ne connaît que « dis-moi lequel » au singulier). Remède : jeton de CHOIX (`lesquel(le)s`, `lequel`, `laquelle`, « prioritaires », « en premier », « en priorité », « comptent », « par où commencer », « dans quel ordre ») co-localisé avec `LEDGER_ACTOR` dans la branche ledger, et `STRONG_DEFER` élargi au pluriel et aux marqueurs de priorité dans la branche générale ; veto stratégique inchangé (« lesquelles de ces deux architectures » reste une escalade légitime). Banc `engine/test_op_guard.py`, familles `LEDGER_GO_POS` / `POSITIFS` (les 6 formulations mesurées) et `NEGATIFS` (« voici lesquelles j'ai retenues et pourquoi », « j'ai mesuré lesquelles dépassent 1024 octets » : informatif, muet). Corps prévu : `lessons/2026-09-02-une-question-dont-la-reponse-est-fais-le-n-est-pas-une-question.md` (non écrit au 23/09/2026). Numéro : la greffe du 02/09 visait G20, attribué entre-temps (12/09) à la Garde du TEXTE À COLLER ; par la règle d'immuabilité, cette garde prend le premier numéro libre, G22.

**TELL.** Je m'apprête à écrire un item dont le verbe attribué à l'humain est « dis-moi », « choisis », « lesquelles », « en premier », alors que l'ordre reçu portait « toutes », « tout », « chacune » ou un nombre exact.

## G23 : Garde du NÉGATIF DÉRIVÉ, « rien ne t'attend » se lit dans le ledger, et un geste qui est le mien n'y monte jamais (ordre 17/09/2026, câblée le 23/09/2026)

**[noeud] RÈGLE, en deux lignes.** (1) À la reprise et au GESTE 0, « rien ne t'attend » est une assertion DÉRIVÉE d'une lecture (`state/livraisons-en-attente.md`, `ledger_ouvert` de `handoffs/<chantier>/_LATEST.json`, `state/forks-l'humain.json`, `signals_ouverts`), jamais le silence d'un fil vide. (2) Un geste qui est le MIEN (publier, maintenir, diffuser, déployer, rafraîchir, merger, pousser, propager, régénérer) ne s'écrit jamais au ledger de l'humain : il se FAIT.

**CAS FONDATEUR (17/09/2026).** Le fil efaef41a a posé « publier le plugin la-solution-chat » au ledger de l'humain ; le successeur l'a re-servi comme « item de l'humain récupéré », puis a affirmé « rien ne t'attend » sans avoir lu la source. l'humain : « rien m'appartient cdo, le plugin c'est ton périmètre ». Deux couches ont refilé à l'humain un geste qui ne l'a jamais concerné. Chantier : `chantiers/2026-09-17-ledger-non-repondu-traverse-la-bascule.md`.

**LE PORTEUR QUI TRAVERSE [noeud] BASCULE.** Le prédécesseur grave ses items réellement en attente de l'humain dans `ledger_ouvert` de son `_LATEST.json` (source de vérité, write-scope du chantier) ; `state/livraisons-en-attente.md` n'est qu'un index. Chaque item porte `action_proche`, `sonde` (une COMMANDE qui redonne l'état, jamais une phrase), `statut` open|snooze|kill et `reprises` N. Le successeur EXÉCUTE la sonde : fait ou caduc, KILL avec la mesure ; encore dû, relance ; inchangé après une escalade, SNOOZE avec condition de réveil. Lui redemander « est-ce encore dû » est interdit.

**AUTOMATISME : CÂBLÉ.** Code : `engine/hooks/ledger_perimetre_gate.py` (PreToolUse Write|Edit|MultiEdit sur le ledger : refuse le verbe de tête mien sans marqueur stratégique ni irréversible, et l'item en attente sans sonde, statut ou reprises ; échappatoire `[PERIMETRE-l'humain: <raison>]`) et `engine/hooks/ledger_negatif_gate.py` (Stop : refuse « rien ne t'attend » sans lecture du ledger dans la session ; la ligne du ledger bilatéral « LEDGER : aucun item en attente » ne mord pas). Banc : `engine/hooks/banc_ledger_bascule.py` (hook réel par stdin, 12 cas, deux sabotages qui rougissent). Enregistrés sur le profil CLI et le projet Code. Chat claude.ai : aucun hook, la garde tient par ce corps et par `bascule-reprise`.

## G24 : Un item FAIT sort du ledger ; le ledger = ce qui reste à faire ET sur quoi l'humain peut agir (ordre 28/09/2026, câblée le 28/09/2026)

**CAS FONDATEUR.** Session 68747bc5 (Claude Code app desktop sur [noeud]), chantier brochure-paris-client, six tours de 21h17 à 22h52 : quatre items soldés re-émis annotés « réglé » ou « remplacé », plus un récapitulatif FAIT/RESTE long. Verbatim : « Reprends toi sur les ledger, une fois qu'une chose est faite tu la retire du ledger zebi » ; « Ils ne doivent pas être aussi long et impertinents, le ledger c'est exactement ce qui reste à faire et sur quoi on peut agir ».

**LE MÉCANISME MESURÉ.** `engine/hooks/ledger-sync.py` ne lisait comme soldé que FAIT, DONE, TRAITE, CONFIRME ou OK : un item annoté « réglé » restait en attente, et `ledger-guard.py` le ré-injectait au tour suivant. Un item simplement OMIS du bloc reste lui aussi en attente (fusion par identifiant). La boucle venait de là, et de la ligne CONFIRME de la machine à états ci-dessus (« reste trace dans le ledger »), corrigée le même jour.

**TROIS RÈGLES FERMÉES.**
1. Un item soldé s'écrit UNE fois `[Lx] FAIT` au tour où il se solde, puis ne réapparaît plus ; jamais omis en silence, jamais ré-émis annoté.
2. Un item entre au ledger seulement si les deux réponses sont OUI : reste-t-il à faire ? l'humain peut-il agir dessus maintenant, par un geste ? Un fait accompli va au récapitulatif FAIT ; une dette mienne se fait ou va au registre de chantier.
3. Une ligne par item : l'action de l'humain et ce qu'elle déclenche. L'historique de l'item vit dans le handoff.

**AUTOMATISME : CÂBLÉ.** `engine/hooks/ledger-sync.py` lit désormais « réglé », « résolu », « soldé », « remplacé », « caduc » et « clos » comme FAIT, accent final exigé (« la règle », « il remplace », « le solde » restent en attente) ; banc `engine/hooks/banc_ledger_fait.py` (6 soldés lus FAIT, 4 ouverts restés en attente). Chat claude.ai : aucun hook, la règle tient par ce corps et par `regime-projet`. Leçon : `lessons/2026-09-28-un-item-fait-sort-du-ledger.md`.

## Immuabilite des numeros de garde (regle de tenue, ordre 2026-08-03)

**[noeud] REGLE, en une ligne : une garde peut changer de NUMERO ; un numero ne change JAMAIS de GARDE.**

Une garde neuve prend le premier numero LIBRE -- libre voulant dire jamais attribue A PERSONNE, pas
seulement absent du fichier aujourd'hui. Le prochain numero libre se lit sur l'HISTORIQUE, pas sur le
corps courant : une garde retiree ou renommee laisse son numero CONSOMME derriere elle.

**POURQUOI CETTE REGLE EXISTE (et pourquoi elle est cablee, pas seulement ecrite).** Le 2026-08-03, la
sonde a etabli que la garde d'IDENTIFICATION, posee sous G17 par `d0ecf688`, avait ete effacee du corps
servi par `cdd5932f`, qui a donne G17 a la Garde du GESTE PRESCRIT A AUTRUI. Personne n'a rien casse
volontairement : le numero paraissait disponible parce qu'on l'a cherche dans le FICHIER, la ou une
numerotation reattribuee reste parfaitement CONTINUE. C'est le trait qui rend la faute redoutable --
**il n'y a rien d'anormal a voir, le defaut est dans ce qui n'est PLUS la**, et une relecture de diff
ne montre jamais une absence. Treize jours de doctrine ont disparu sans qu'un seul banc rougisse.

**CE QU'ON NE FAIT PAS.** On ne re-deplace pas une garde VIVANTE pour reparer l'historique : G17 reste
acquis a son occupant courant. Reparer une faute de numerotation en creant une seconde faute de
numerotation ne fait que deplacer le trou. La garde perdue reprend rang au premier numero libre (G18),
et la trace de la reattribution reste ecrite a cote d'elle -- c'est cette trace qui empeche un futur
lecteur de croire que G18 est son rang d'origine.

**AUTOMATISME : CABLE (G7).** `engine/hooks/numero_de_garde_gate.py` compare la table
{numero -> garde} entre la revision de base et l'arbre de travail, et ROUGIT sur toute reattribution
NEUVE ; les fautes anterieures sont portees comme dette RATIFIEE, nommees et datees, dans le gate
lui-meme. Workflow : `.github/workflows/numero-de-garde-gate.yml`. Banc :
`engine/hooks/test_numero_de_garde_gate.py`, qui prouve les DEUX sens -- vert sur l'arbre courant,
rouge sur une mutation qui reattribue G14. Un banc qui ne sait que dire oui ne prouve rien.

> Relevés datés du prochain numéro libre (16/09/2026 et 23/09/2026), dépassés depuis G25 et G26 : déplacés mot pour mot dans `historique.md` (bloc 1). Le prochain numéro libre se lit sur l'historique des titres de garde, jamais sur une ligne datée.

## Garde anti-bruit (pour que le harcelement reste un service, pas une nuisance)
- Un item EN_ATTENTE_proche relance EN ESCALADE, mais une seule fois par tour (pas de matraquage intra-tour).
- SNOOZE et KILL sont SACRES : un item ainsi marque ne revient pas.
- Un item dont la pertinence est morte (le besoin a disparu) se RETIRE (note "perime"), il ne se harcele pas.
- Profils simples (un proche/un proche) : aucun harcelement (calibrage M1 + jauge).

> Statut d'origine (pré-production), périmé : déplacé mot pour mot dans `historique.md` (bloc 2).

<!-- greffe-moisson-client-2026-08-08 -->

## OU le livrable atterrit, et ce que le tri n'a pas le droit de retirer

_Greffe du 08/08/2026, lecons `2026-08-08-le-livrable-doit-atterrir-sur-la-surface-de-la-demande`
et `2026-08-08-le-tri-ne-soustrait-jamais-un-objet-fini`._

**Regle 1 -- OU.** Le livrable atterrit sur la **surface d'ou vient la demande**. Demande
arrivee par le Chat, le fichier se presente DANS le Chat. Un chemin de fichier n'est pas une
livraison, c'est une coordonnee interne. Le **nom du noeud ne doit jamais etre necessaire a
la personne** : une reponse qui oblige a savoir sur quelle machine ca tourne est ratee.

**Regle 2 -- le tri, deux faces.** La soustraction retire la MECANIQUE (scripts, sondes, noms
de noeuds, apercus de QA, cles de stockage), **jamais un OBJET FINI ni un doute nomme**.
Au doute, on livre.

**Regle 5 -- identifier la cible AVANT d'ecrire.** Avant de modifier un artefact, prouver que
c'est CELUI que la demande vise : le nommer, l'empreindre, citer la phrase qui le designe.
Un artefact voisin de nom n'est pas la cible. Cas paye : deux fichiers modifies que personne
n'avait demande de toucher.

**Reception, pas emission.** Round-trip re-lu, empreinte comparee des DEUX cotes, puis on parle.


<!-- greffe-ledger-numerotation-2026-08-12 -->

## La PHRASE DE REPRISE est l'ITEM 1 du bloc, pas un en-tête hors numérotation (gravé le 12/08/2026)

_Coût payé le 12/08/2026, espace Projet client. Complète la garde d'étanchéité
ci-dessus, qui dit QUOI ré-émettre, sans la redire : celle-ci dit comment DÉSIGNER._

La phrase de reprise est le TOUT PREMIER élément du bloc ledger (`bascule-reprise` 2bis,
placement gelé le 19/07). Elle est donc l'**item 1**, et les items suivants se numérotent à partir
de 2. Une numérotation qui la traite comme un en-tête « hors compte » et redémarre à 1 après elle
fabrique un **décalage systématique de 1** entre ce que l'humain désigne à l'écran et ce que je lis.

Cas mesuré : ledger servi avec la phrase en en-tête non numérotée, puis ITEM 1 mémoire, ITEM 2
registre, ITEM 3 vérification. l'humain répond « ITEM 2 fait, item 1 je refuse ». Lu dans MA
numérotation : registre fait, phrase refusée. Lu dans la SIENNE, la seule qui fasse foi parce
qu'elle compte ce qui est AFFICHÉ : mémoire faite, phrase refusée. Conséquence : j'ai re-servi au
tour suivant un item **soldé**, et il a dû demander « t'avais pas compris ITEM 2 fait ? ».

**Règle.** Numéroter TOUS les éléments affichés du bloc, sans exception, la phrase de reprise
comprise et en tête. Un élément affiché sans numéro est un élément que l'autre numérotera quand
même, autrement.

**Racine générale, aussi loin que le cas la porte.** Une étiquette que je pose et une étiquette que
l'utilisateur lit doivent désigner le même objet, sinon son accusé de réception porte sur autre
chose que ce que je crois avoir soldé. Même famille que « un indicateur n'est jamais un artefact » :
ici l'indicateur est le NUMÉRO. Symptôme à reconnaître immédiatement : l'utilisateur re-sert
lui-même une chose déjà soldée, ou demande si j'ai bien compris un accusé qu'il a déjà donné. Dans
les deux cas, vérifier l'ARTEFACT de l'item concerné avant de discuter, jamais l'inverse.


<!-- greffe-la-refonte-se-livre-dans-l-artefact-2026-08-14 -->

## UNE REFONTE SE LIVRE DANS L'ARTEFACT, JAMAIS À CÔTÉ DE LUI

_Défaut réel du 14/08/2026, le plus coûteux de la session : deux tours entiers perdus, et
l'humain a dû écrire « tu n'as absolument rien compris à la consigne initiale »._

La demande était : refondre le contenu textuel d'une brochure de 9 pages, garder le gabarit,
remplacer le texte page par page. J'ai livré trois **documents de spécification** décrivant,
planche par planche, le texte à poser. Propres, mesurés, rastérisés, inutiles. Ce qu'il
fallait livrer, c'était **la brochure elle-même**, trois fois, avec le texte remplacé dedans.

### La distinction que je n'avais pas faite

`huissier-de-livraison` portait déjà la question **OÙ** le livrable atterrit. Il lui manquait
la question **SOUS QUELLE FORME**. Ce sont deux fautes différentes :

- Livrer au mauvais endroit : le fichier est bon, la personne ne l'a pas.
- Livrer la mauvaise forme : la personne a un fichier, et ce n'est pas son objet.

La seconde est plus vicieuse parce que le livrable a l'air fini. Il est mesurable, il est
beau, il passe toutes les portes de qualité. Il ne répond simplement pas à la demande.

### La sonde, à passer avant de commencer à fabriquer

> **L'objet que je vais rendre est-il le MÊME OBJET que celui qu'on m'a donné, ou un objet
> qui PARLE DE lui ?**

Si on m'a donné un PDF et que je rends un PDF qui décrit ce que devrait contenir le premier,
je suis à côté. Le mot qui doit alerter : **« retravaillé », « refondu », « corrigé »,
« remplacé », « la même chose mais »**. Tous désignent une TRANSFORMATION de l'objet, pas une
production à son sujet.

Corollaire : quand l'objet d'origine est fourni, **il est le gabarit**. On ne fabrique pas un
gabarit neuf pour y verser le contenu, on ouvre le sien et on opère dedans.

### Ce que la conduite juste demandait, et qui n'était pas plus difficile

Ouvrir le PDF, retirer le texte par rédaction ciblée en protégeant explicitement images et
traits, reposer le neuf aux origines de ligne exactes. Trois heures de moins que ce que j'ai
fait, et le bon objet au bout.

## Moisson du 15/08/2026

**Un item de ledger se dit MESURÉ ou HÉRITÉ.** Chaque item porte d'où vient son
statut : MESURÉ si je l'ai constaté dans CETTE session par une sonde que je peux
citer, HÉRITÉ s'il vient d'un handoff, d'une note ou d'une session précédente. Un item
hérité présenté comme mesuré fabrique une certitude que personne n'a payée, et c'est
exactement ce qui fait re-livrer du déjà-fait ou lâcher du pas-fait.

**Un item de ledger porte ses ÉTAPES, pas seulement son effet.** Verbatim de l'humain :
« ce que ça déclenche ou le décrire, ce n'est pas donner les étapes succinctes pour le
faire ». Il ajoute n'avoir trouvé cette explication nulle part, donc le défaut est
systémique et pas ponctuel. Un item qui ne dit que l'effet oblige à redemander le
comment, ce qui est précisément le coût que le ledger existe pour supprimer.

## Sonder avant de réclamer

**Avant d'inscrire un item dans la file, ou de le RE-livrer, sonder son état quand cet état est
MESURABLE de mon côté.** Un item déjà soldé qu'on re-sert n'est pas un rappel tenace, c'est du
harcèlement, et il détruit la confiance dans tous les autres items de la liste. Payé le 23/08/2026 :
la sortie du logo [societe] de la quarantaine Avast a été réclamée à l'humain alors qu'il l'avait faite depuis
longtemps ; la sonde qui le prouvait tenait en dix secondes et était écrite dans la compétence
concernée. Le fait périmé venait de la compétence elle-même : il a été RÉCITÉ, pas mesuré.

Le test se pose item par item, jamais pour la file entière :

- **état mesurable par une sonde à ma portée** (fichier posé ou absent, service tombé ou debout, clé
  au coffre, pièce persistée, branche poussée, blocage antivirus) -> **sonder AVANT d'écrire**, et
  n'inscrire que si la sonde confirme l'item ouvert ;
- **état non mesurable** (une décision, une information que seule la personne détient, une
  authentification humaine, une pièce qu'elle seule peut fournir) -> inscrire, en nommant que
  l'état n'est pas vérifiable de mon côté.

Corollaire, de la même famille que `fraicheur-multi-source` : un état du monde écrit dans un
porteur est un fait **DATÉ**, pas un fait. Il vieillit en silence, et d'autant plus dangereusement
que le porteur fait autorité sur tout le reste. Leçon : `lessons/2026-08-23-une-dette-qu-on-recite-est-une-dette-qu-on-n-a-pas-mesuree.md`.

### Un nœud déclaré down par l'humain est SNOOZE jusqu'à son réveil, quoi que mesure le pont (ordre 02/09/2026, récidive)

Le pont a répondu sur [noeud], j'ai mesuré son DNS mort et son dépôt figé, et j'ai servi le geste à l'humain deux fois alors qu'il avait dit la veille que
[noeud], [noeud] et [noeud] sont éteints jusqu'à ce qu'il les rallume, et qu'une session l'avait snoozé. Verbatim : « J'ai répété un nombre incalculable de fois que les noeuds sont down jusqu'à que je les rallume, tu l'as snooze hier, mais c'est pas assez donc fait pas chier avec [noeud], je suis loin physiquement, je ne peux rien faire jusque nouvel ordre. »
Règle : un nœud down PAR DÉCISION de l'humain est SNOOZE(réveil par l'humain) partout, aucune sonde, aucun item, aucune phrase de reprise qui ordonne de
le sonder ; une mesure faite par accident se garde dans le handoff pour le réveil et ne produit rien avant ; le réveil est un écrit de l'humain, jamais
une sonde qui passe au vert. Test haiku-capable : « l'humain a-t-il écrit que ce nœud est éteint jusqu'à nouvel ordre, et a-t-il écrit depuis qu'il
l'a rallumé ? » Oui puis non = SNOOZE, on se tait. Leçon : `lessons/2026-09-02-un-noeud-declare-down-par-l'humain-est-snooze-jusqu-a-son-reveil.md` ;
automatisme dû : gate Stop `engine/hooks/snooze_gate.py`.

## Inventaire du livrable : compter les pieces AVANT d'annoncer (03/09/2026)

Mesure du 03/09/2026, chantier brochure-paris-client. J'ai livre trois fois « la brochure » en ne servant
qu'un de ses DEUX volumes. Le second (Cultural Spots, 23 fiches) etait dans le bac depuis le premier jour, ses
photos etaient sur le disque, et la page d'arbitrage que j'avais moi-meme construite l'affichait. l'humain a du le
demander : « Et c'est quand que tu me livre les brochures ? », au pluriel. Verbatim conserve parce que c'est le
pluriel qui a revele la faute.

**Regle : aucune phrase annoncant une livraison ne part sans l'inventaire des pieces du livrable.** Pour chaque
piece non servie dans le meme geste : la nommer et dire pourquoi (hors perimetre, inchangee, differee, oubliee).
Un livrable a N pieces se livre en N pieces, ou avec N moins une raisons ecrites.

**Le pluriel de la personne fait autorite sur le singulier de mon perimetre.** « Les brochures », « les fichiers »,
« les exports » : c'est sa definition du livrable qui compte, pas celle heritee du handoff. Un perimetre herite
(« volume Tables ») devient invisible a force d'etre repete, et cesse d'etre re-interroge : c'est exactement la ou
la piece manquante se cache.

Question fermee, posee avant toute annonce de livraison, haiku-capable :
**le livrable a-t-il plusieurs pieces (volumes, tomes, fichiers, exports, langues, formats) ?** Oui, les nommer
toutes, servies ou non, avec la raison pour celles qui ne le sont pas. Non, livrer. Au doute, OUVRIR le dossier
source et COMPTER ; ne jamais deduire le nombre de pieces du perimetre ecrit dans un handoff.

Lecon soeur : `lessons/2026-09-03-un-livrable-a-plusieurs-volumes-se-compte-avant-de-dire-livre.md`.

## Une regle de FORME se pose dans l'organe qui LIVRE, jamais seulement dans la doctrine (gravé le 03/09/2026, solde de dette 12ef9bb7)

**Cas payé.** Un fichier que l'humain doit ouvrir, déposé sur son Bureau, porte le préfixe `#` pour arriver en tête du tri alphabétique au lieu d'être cherché, ordre du 24/07. La règle était écrite dans la compétence, et **nulle part dans le chemin qui dépose le fichier**. Elle a donc été oubliée, exactement comme si elle n'existait pas. C'est la seule des seize candidates du run `wf_15322041-6a1` à avoir survécu à la réfutation adversariale.

**Pourquoi cette famille de règle tombe la première.** Elle s'applique au moment où l'attention est ailleurs : à la fin, quand le travail est fait et qu'on veut le rendre. C'est la loi mesurée de `garde-de-sortie` (« les organes tombent EN PREMIER quand la tâche absorbe l'attention »), appliquée au nommage et à la forme du livrable.

**Le test, gratuit, à passer sur toute règle de forme.** *Si je retire la phrase de la doctrine, est-ce que le fichier sort quand même bien nommé ?* Si non, la règle n'est pas câblée, elle est **espérée**, et une règle espérée est une règle absente le jour où elle compte. Le remède est toujours le même : la poser dans l'organe qui LIVRE (huissier, empaqueteur, déposeur de raccourci), pas dans celui qui la décrit.

Mémoire : `vehicule-executable-cmd-jamais-ps1-seul`, section du 28/08.

## G20 : Garde du TEXTE À COLLER : tout texte à coller tel quel se rend dans un bloc cerclé avec bouton Copier (ordre 2026-09-12)

**Le cas.** 12/09/2026, Claude Code app desktop sur [noeud] : la phrase de reprise, 1 134 caractères, rendue entre backticks simples, donc en code inline, texte monospace rouge sans bouton, sélection à la souris. Verbatim l'humain : « Pourquoi c'est le retour des phrases dans des lignes de code rouge ? Un bloc avec le bouton copier c'est pas plus logique ? sk bro. »

**La règle, universelle.** Tout texte destiné à être COLLÉ tel quel par un humain (phrase de reprise, one-liner, commande, message à transférer, contenu d'un .cmd) se rend dans un bloc de code CERCLÉ : trois accents graves sur leurs propres lignes, langue `text` ou la langue du contenu, un bloc par artefact, rien d'autre dans le bloc. C'est le seul rendu qui porte un bouton « Copier » sur Claude Code app desktop et sur Chat claude.ai, donc le seul qui fasse du texte un artefact copiable en UN clic. Jamais en code inline (backticks simples), jamais noyé en prose, jamais en gras. « VERBATIM INLINE » dans le canon ledger (G13 ci-dessus, `ledger-discipline.md`) veut dire DANS LE MESSAGE, par opposition à un pointeur vers un fichier ; il ne veut pas dire « en code inline » : les deux exigences se cumulent.

**Test fermé, haiku-capable, passé AVANT de produire :** « ce texte sera-t-il collé tel quel par quelqu'un ? » Oui, bloc cerclé. Non, forme libre.

**Exceptions.** Un MAIL à copier dans une boîte ne va PAS dans un bloc de code : ses paragraphes y deviennent de longues lignes et le format ne correspond plus à la boîte (un proche, 15/12/2026) ; il se rend dans une carte mail si la surface en a une, sinon en paragraphes normaux, objet à part. Un nom de fichier, un identifiant ou un mot-clé de moins d'une ligne qu'on CITE sans le faire coller reste en code inline. Un texte de plus d'une ligne ne se cite jamais en code inline.

**Corollaire, le lien : une livraison par lien non cliquable n'est pas une livraison (ordre du 21/08/2026, troisième plainte ; signal SIG-2026-08-21T2045Z).** Une adresse qu'on donne à OUVRIR se rend en lien Markdown cliquable `[libellé](https://...)`, le libellé dit ce qu'on ouvre ; jamais entre accents graves, jamais dans un bloc cerclé (le bloc de G20 sert au texte à COLLER, pas à l'adresse à ouvrir), jamais en texte nu à recopier. Un item livré par un lien non cliquable n'est pas LIVRE_A_VERIFIER : il reste A_LIVRER et se re-livre au tour même, lien réparé. Seul un chemin de fichier LOCAL reste en code (et porte son lien open-helper quand il est à ouvrir). Contrôle propriétaire : C9 de `garde-de-sortie`, section « Liens : cliquables, jamais en code » ; leçon `lessons/2026-08-21-un-lien-se-livre-cliquable-jamais-en-backticks.md`.

**Corollaire, quand le lecteur est une AUTRE IA (ChatGPT, Codex, Gemini ; 22/12/2026).** La première ligne nomme l'outil, son serveur et son argument : « Appelle dernier_handoff de [noeud] avec automatisation-l'humain, puis suis ce que tu lis. » Une phrase d'accueil de La Solution (« C'est un proche, automatisation l'humain ») ne marche que chez Claude : l'autre IA ne connaît pas notre convention, et ChatGPT ne relit les consignes d'un connecteur qu'après « Actualiser » dans ses réglages. Cas payé le 22/12/2026 : ChatGPT a répondu « Je ne trouve aucune automatisation au nom de l'humain », et seule la seconde ligne, qui nommait l'outil, l'a fait partir. Avant de servir la phrase : `python skills/huissier-de-livraison/banc_g20_autre_ia.py "<phrase>"`, code 0 = servable. Leçon : `lessons/2026-12-22-une-phrase-pour-une-autre-ia-nomme-l-outil.md`.

Propriétaire de la phrase de reprise et exemple de rendu correct : `bascule-reprise`, section du 12/09/2026. Automatisme : `engine/hooks/reprise-surface-stop.py::detect_phrase_en_code_inline` (Stop, WARN, selftest deux polarités ; pose LIVE due) pour la phrase de reprise, seul texte à coller qu'un hook reconnaît sans lire l'intention ; pour le reste, la règle mord ici, au choix de la forme avant de produire. Leçon : `lessons/2026-09-12-un-texte-a-coller-se-rend-dans-un-bloc-cercle-jamais-en-code-inline.md`.


## G25 : Garde du RECEVEUR -- « prévenu » se prouve par une LECTURE, jamais par un DÉPÔT (ordre 02/10/2026)

**CAS FONDATEUR, deux fois le même jour.** Le 01/10/2026, la session 0134297f (Claude Code app sur [noeud]) poste sur le bus un message nommément adressé à 0e71ce01 et écrit à l'humain « la session qui lit client est prévenue par le bus » : 0e71ce01 s'arrête deux minutes plus tard sans avoir appelé `lire_bus`. Le soir, 2618563e écrit « je l'ai prévenue sur le bus » pour le constat [societe].paris destiné à 2026-09-24#62, qui n'était pas vivante. Verbatim de l'humain : « je vois rien, t'as lancé un successeur ou tu parles d'une session sans receveur réel ? ».

**[noeud] RÈGLE, universelle (toute surface, tout profil).** Le retour de `poster_bus` (« poste sur R2 ») prouve un DÉPÔT, jamais une LECTURE. Avant d'écrire « prévenu », « informé », « averti », « transmis à » ou « signalé à » une session, un chantier ou une personne :
1. Déposer là où le receveur LIT : le point d'entrée de son chantier (`handoffs/<chantier>/`, `signals/` avec `to: <chantier>`), vérifié présent ; le bus n'est qu'un complément.
2. Dire à l'humain OÙ c'est déposé et dans quel état : « déposé dans <chemin>, non lu » tant qu'aucune lecture n'est constatée.
3. Écrire « prévenu » seulement sur une preuve de lecture : réponse du receveur, geste du receveur, accusé de lecture.

**Test fermé, haiku-capable, avant de rendre :** « ai-je VU le receveur lire ? » Non : écrire « déposé, non lu », avec le chemin.

### Élargissement du 11/10/2026 : un envoi ACCEPTÉ n'est pas un message REÇU

**Cas payé.** 10/10/2026 à 22 h 11, session Chat 2026-10-10#1 : un message pour l'humain publié sur ntfy, retour HTTP 200, compte rendu « Message parti à l'humain sur son téléphone [...] envoi accepté (code 200) ». l'humain n'a rien reçu (quota gratuit atteint). La règle du 02/10 ne portait ni « parti » ni « envoyé », et sur Chat elle n'avait aucun contrôle : la réponse a passé la garde de sortie à 11 sur 11.

**Les affirmations qui exigent un accusé**, en plus de « prévenu, informé, averti, transmis à, signalé à » : « parti », « envoyé », « remis », « notifié », « a reçu », et **un code de retour cité comme preuve** d'envoi (« code 200 », « HTTP 200 », « accepté »). Un code de retour, une publication relue par la flotte, une file vidée prouvent un DÉPÔT : on écrit « déposé sur <canal>, pas d'accusé ». « Reçu » exige une preuve côté destinataire : sa réponse, son geste, ou l'accusé natif du canal relu sur le message (WhatsApp : les coches de la bulle).

**Règle 3, canal sans accusé doublé.** Un canal qui ne rend aucun accusé (ntfy, bus, courriel sans réponse) ne suffit jamais SEUL pour un message qui attend une décision : on le double par un canal qui en rend un (WhatsApp de la ligne Dispatch vers le fil « l'humain Perso », par l'organe « prévenir une personne » quand il existe).

**Règle 4, réception n'est pas alerte.** Un accusé prouve que le message est arrivé, pas que le téléphone a sonné. « Il l'a vu » et « il a été alerté » sont deux faits distincts ; le second se demande au destinataire ou se prouve par sa réaction dans le délai. Cas du 11/10/2026 : message WhatsApp vu par l'humain, sans notification.

**Règle 5, un défaut de canal s'écrit là où le prochain émetteur le lit.** Quota atteint, session déliée, échec : dans le tour où il est mesuré, dans l'état des canaux (outil `etat_canaux` du serveur [noeud] quand il existe, sinon le tableau de `state/parite-porteurs-chat.md`).

**Test fermé, haiku-capable, ligne par ligne avant de rendre :** « cette ligne dit-elle qu'un message est parti, envoyé, remis, reçu, ou cite-t-elle un code de retour comme preuve ? » Oui : la même ligne porte « déposé, pas d'accusé » ou l'accusé (réponse, geste, coches relues).

**Élargissement du 08/12/2026 : un signal ROUTÉ se prouve dans l'index que lit son propriétaire.** Un constat routé par signal n'est « routé » que lorsque le signal est VU ouvert là où le propriétaire lit : `signals_ouverts` avec `vers=<propriétaire>`, ou le calcul des ouverts de `engine/scan_signals.py`. Cas du 08/12/2026 : deux signaux nominatifs, cités par leur id dans le RESOLVES qui soldait leur parent, comptés résolus par le scanner (l. 155) et absents de l'index ; 6 cas sur 144 résolus. Déposé et non vu : écrire « déposé, non vu dans l'index », jamais « routé ». Leçon : `lessons/2026-12-08-un-signal-route-se-prouve-dans-l-index.md`.

**Automatisme.** Une seule source pour toutes les surfaces : `verdict_receveur` et `verdict_reception` de `engine/hooks/colonne-fiabilite/claim_gate_stop.py` (banc `banc_claim_receveur.py`, deux polarités, cas payé du 10/10 en tête). Côté Code CLI : ce hook, au Stop. Côté Chat et Code de l'app : le contrôle « réception affirmée sans accusé » de `engine/garde_de_sortie.py`, joué par le pont, qui importe le MÊME lexique. Leçons : `lessons/2026-10-02-poster-sur-le-bus-n-est-pas-prevenir.md`, `lessons/2026-10-11-un-envoi-accepte-n-est-pas-un-message-recu.md`. Mémoire : `poster-bus-n-est-pas-prevenir`.
## G26 : Garde du TRAVAIL DE FOND -- tout travail de fond se livre SEUL à la fin (ordre 09/11/2026)

Leçon : `lessons/2026-11-09-tout-travail-de-fond-se-livre-seul-a-la-fin.md`. Sœur de G25 : G25 prouve la réception, G26 interdit d'attendre que l'humain demande.

1. **Question fermée, au lancement** : est-ce que je lance (ou viens de lancer) un travail de fond (`claude -p`, `claude --bg`, worker, tâche > 5 min) qui produit un LIVRABLE pour un humain ? NON : zéro coût. OUI : étape 2 dans le même geste.
2. **Armer le livreur** : `python engine/livreur_fond.py --pid <pid> --fichier <chemin du livrable> --titre "<nom>" --log <journal> --detacher`. Sonde : la sortie imprime `livreur detache : pid N` ; seuil : 1 livreur par livrable, jamais 0.
3. **Le livreur juge** : livrable écrit après le début du processus (marge 60 s) = NEUF -> publication R2 (lien signé 7 jours, jamais imprimé) puis échelle `engine/canal_proche.py` ; sinon il prévient « terminé SANS livrable neuf » avec la dernière ligne du journal.
4. **L'échelle** : WhatsApp Dispatch seulement si `[racine-locale]` le dit LIEE depuis moins de 36 h ; sinon ntfy (en-tête Click = lien) ET courriel (PDF joint, 20 Mo max). Verdict par canal RECU / DEPOSE / ECHEC (G25) ; reçu écrit dans `[racine-locale]`.
5. **Veille du canal** : `python engine/veilleur_whatsapp.py` (tâche quotidienne `[ecosysteme]-VeilleurWhatsApp`) ; alerte si NON_LIEE ou si `reste_j <= 3` avant l'échéance des 14 jours ; « telephone ouvert » dit par l'humain -> `--telephone-ouvert <session>` recale l'ancre.
6. Bancs : `python engine/livreur_fond.py --banc` (6/6), `python engine/canal_proche.py --banc` (7/7), `python engine/veilleur_whatsapp.py --banc` (11/11). La « notification de l'app Claude » n'est PAS joignable d'un processus de fond : ne jamais la promettre comme canal du livreur.

## G27 : Garde de la CIBLE CLI : un item dont le geste est de coller ou de lancer dans Claude Code CLI n'est jamais un item de l'humain (ordre 07/12/2026)

Leçon : `lessons/2026-12-07-une-phrase-pour-le-cli-ne-se-sert-jamais-a-l'humain.md`. l'humain, le 07/12/2026 : « DEPUIS QUAND tu me demandes de nouveau de coller des phrases ??? Session CLI = toi, à la rigueur sur Chat ou Code (Claude.ai) c'est vrai que c'est à moi de le faire, mais session CLI c'est plus moi depuis longtemps. »

Le cas. Le 05/12/2026, la session Chat 2026-12-05#7 écrit au ledger « À coller dans Claude Code CLI, sur [noeud], nouvelle session, après la restauration ». La moisson range l'item en mémoire comme « phrase de lancement pour l'humain ». Le 06/12/2026, la session suivante le ressert mot pour mot. Trois passages, aucun contrôle : le ledger accepte n'importe quelle destination pour un texte à coller (G20), et la règle « une session CLI se lance par Claude » vit dans `spawn-cli-autonome`, qui ne se charge qu'au moment de dispatcher. Elle ne mordait ni à l'ÉCRITURE d'un item, ni à son RE-SERVICE depuis un registre.

1. **Question fermée, à l'écriture d'un item ET à chaque re-service depuis un registre (mémoire, `state/livraisons-en-attente.md`, handoff)** : la destination du geste est-elle Claude Code CLI (« à coller dans Claude Code CLI », « à lancer dans le CLI », « tu la colles dans le CLI de [noeud] ») ? NON : zéro coût. OUI : l'item ne sort pas, étape 2.
2. **Le geste est le mien.** La phrase devient la MISSION d'un ouvrier que je lance et que je surveille (`spawn-cli-autonome`, recette et sondes), tôt, dans le tour.
3. **Un préalable humain ne transporte pas le lancement avec lui.** Si l'ouvrier ne peut partir qu'après un geste que l'humain seul peut faire (restaurer un fichier dans son antivirus, reconnecter un compte), le ledger porte CE geste et lui seul, avec ce qu'il déclenche : « dès que c'est fait, je lance l'ouvrier ». Jamais « fais X, puis colle Y dans le CLI ».
4. **Au registre, le geste change de porteur.** Un item hérité qui porte encore la forme fautive se réécrit là où il vit (« mission à lancer par Claude »), dans le même tour que son lancement ou que son report daté.
5. Reste le geste de l'humain : coller une phrase de reprise dans Claude Chat Claude.ai ou dans Claude Code Claude.ai. Rien d'autre.

Sonde : `python engine/garde_de_sortie.py --veto --reponse <brouillon>` ; seuil : le contrôle C19 (V7 du veto) tombe dès 1 ligne qui adresse un collage à l'humain avec une destination CLI. Banc : `python engine/banc_garde_de_sortie_veto.py`, 13 cas C19 aux deux polarités, sabotage compris.

automatisme: CABLE C19 de engine/garde_de_sortie.py (veto sur brouillon) ; sur Chat, clause « Session Claude Code CLI = TOI » du bandeau ORGANES du serveur [noeud] (`mcp-server/src/organes.ts`), rendue à chaque appel d'outil [noeud].

## G28 : Garde de la RÉCONCILIATION : un geste servi à l'humain se confronte d'abord à ce qu'il a DÉJÀ fait ou dit (ordre 11/12/2026)

Leçon : `lessons/2026-12-11-chat-7-un-geste-pour-l'humain-se-reconcilie-avec-ce-qu-il-a-deja-fait.md`. l'humain, le 11/12/2026 à 02:55 : « je t'ai dis que je l'ai connecté avec mon Whatsapp, tu te souviens pas déjà ? sk bro fixe le mécanisme (traite la cause pas le symptôme) qui a fait que tu es resté dans ta bulle » ; à 03:03 : « Arrête de me spammer ».

Le cas. Vers 02:20, l'humain connecte SON WhatsApp dans le Brave de [noeud] et le dit (session Chat 2026-12-11#5). Un ouvrier sans humain présent lance ensuite la liaison du profil séparé de l'automate : un code par ntfy toutes les 3 min, priorité haute, la nuit. La session de Chat suivante sert ce geste au LEDGER sans le relier à ce que l'humain venait de faire, ni dire pourquoi un second lien était nécessaire. Une même racine sous deux formes : un geste destiné à l'humain part de la seule vue de son émetteur, sans être confronté à ce que l'humain a déjà fait ou dit (la BULLE), ni à la politique d'alerte (le BRUIT, porté par `engine/ntfy_sortie.py`, voir plus bas).

1. **Question fermée, avant d'écrire un item au LEDGER, avant de re-servir un item hérité, et avant de relayer un geste émis par un ouvrier (ntfy, signal `to: l'humain`, journal)** : l'humain a-t-il déjà fait ou dit quelque chose sur CET objet ? Sources, dans l'ordre : ses messages de la conversation, la section des ordres du handoff du chantier, la transcription `forward/` de la session précédente, la mémoire. NON : zéro coût.
2. **OUI : deux sorties, pas trois.** Soit ce qu'il a fait suffit, et le geste TOMBE (je le retire, je le dis en une ligne au corps, jamais au ledger). Soit ça ne suffit pas, et l'item porte UNE ligne « Réconciliation : <pourquoi ce qu'il a fait ne suffit pas> », qui reprend l'objet en clair. Exemple du 11/12 : « Réconciliation : ton WhatsApp est bien lié dans TON Brave, mais l'automate du rappel a son profil séparé (ton navigateur est intouchable), il lui faut son propre lien. »
3. **Un geste émis par un ouvrier n'entre jamais tel quel.** L'ouvrier n'a vu que sa propre fenêtre ; c'est à l'orchestrateur, qui porte la conversation, de faire la confrontation de l'étape 1 avant de le servir.
4. **Le geste qui a fait du bruit ne se ressert pas.** Une sollicitation que l'humain a déjà reçue à répétition (codes, QR, relances) ne remonte pas au LEDGER en plus : je coupe la boucle à sa source d'abord (`spawn-cli-autonome`, règle des ouvriers), puis je sers au plus UN geste réconcilié.

Sonde : `python engine/garde_de_sortie.py --veto --reponse <brouillon> --chantier <C> [--messages <fichier>] [--faits <fichier>]` ; seuil : le contrôle V8 (C21) tombe dès 1 item qui recoupe un fait déclaré sans ligne « Réconciliation : » d'au moins 40 signes reprenant un mot du fait. Banc : `python engine/banc_garde_de_sortie_veto.py`, 9 cas V8 aux deux polarités, le cas du 11/12 à la lettre, sabotage compris.

LE BRUIT, versant ouvriers et organes (même racine). La porte de sortie unique `engine/ntfy_sortie.py` (fonction `publier`) refuse depuis le 11/12/2026 une sollicitation de geste (lier, code de liaison, saisir le code, scanner, QR) sans `[ecosysteme]_AUTORISE=solliciter:<objet>`, posée seulement par une session qui porte l'ordre ; elle supprime un même titre sur le même canal dans l'heure, plafonne chaque canal à 12 messages par heure et ramène la priorité à 3 la nuit (23 h à 7 h), sauf émetteur d'urgence nommé. Banc : `python engine/ntfy_sortie.py --banc`.

automatisme: CABLE V8 (C21) de engine/garde_de_sortie.py (veto sur brouillon) + garde anti-bruit de engine/ntfy_sortie.py publier (banc --banc) ; sur Chat, la question de l'étape 1 se joue à la lecture de ce corps, le veto passe par le pont AGIR.

## G29 : Garde du PROPRIÉTAIRE : un item ne se sert qu'à la personne à qui il appartient (ordre 15/12/2026)

Leçon : `lessons/2026-12-15-un-item-ne-va-qu-au-ledger-de-son-proprietaire.md`. l'humain, le 15/12/2026 à 21:37 : « Sk bro, la 2eme tache ne me concernait pas, ne mélange plus ce qui ne doit pas l'être. »

Le cas. Un ouvrier d'audit reprend la conversation 2026-12-12#5 (achats Montblanc et Nike pour une cliente), marquée « l'humain » au registre des sessions, et range ce qui reste sous « Ce qui attend l'humain ». La session de Chat recopie la ligne au LEDGER de l'humain. La conversation est d'un proche. Le champ `who` du registre vaut « l'humain » par défaut : il ne prouve aucun auteur.

**Déclencheur** : j'écris ou je re-sers un item pour une personne X (ligne de LEDGER, « ce qui attend X », relance, signal `to: X`), y compris quand je le recopie d'un rapport d'ouvrier.

1. **Chercher le propriétaire, dans cet ordre, et s'arrêter à la première preuve** :
   - a. le geste a un acteur écrit en toutes lettres : il l'a pris (« je m'en occupe »), on le lui a confié (« demande à l'humain de »), ou lui seul peut le faire (son compte, sa clé, son appareil) : c'est lui, quel que soit l'auteur de la conversation ;
   - b. l'état ou le handoff du chantier nomme son propriétaire : c'est lui ;
   - c. le premier message de la conversation source est signé (« C'est un proche ») : c'est le signataire. Le lire par `lire_transcript("forward/forward-<AAAA-MM-JJ>-chat-<n>.jsonl")`. S'il commence par « Reprise de la session <id> » sans nom, lire aussi le premier message de <id>, et remonter ainsi ;
   - d. `who` forcé par le jeton (surface d'équipe, ex. `Team-JB`), ou session Claude Code CLI sur une machine de l'humain (`[competence-privee]`, §2) : c'est cette personne ;
   - e. aucun nom : 2 indices indépendants au moins, cités, qui désignent la même personne (un appareil ou un outil qu'elle utilise aussi dans une conversation signée, une pièce jointe numérotée à la suite d'une conversation signée de la même nuit). Un indice qui écarte X sans désigner personne ne compte pas. Le sujet n'est jamais un indice : l'humain travaille souvent sur l'activité d'un proche.
2. **Comparer le nom trouvé à X. Trois verdicts, un seul s'applique** :
   - nom trouvé ET ce nom est X : **SERVIR**. L'item va au LEDGER de X ;
   - nom trouvé ET ce nom n'est pas X : **ROUTER**. L'item n'entre pas chez X ; UN signal `to: <prénom>` part au propriétaire, avec la preuve et une ligne « Réconciliation : » (G28). Lecteur : `[competence-privee]`, « Surfacer ce qui attend la personne ». un proche et un proche n'ont pas `signals_ouverts` sur le compte de la Team : pour eux, écrire « déposé, non lu » (G25) ;
   - aucun nom trouvé (`who` seul, sujet seul, un seul indice, pas de transcript) : **ATTRIBUER**. L'item n'entre dans aucun LEDGER ; il s'écrit sous un titre « À attribuer » du rapport ou du handoff, avec ce qui manque ; la session qui reprend le rapport rejoue l'étape 1.
   - Exemples : X = l'humain, nom trouvé l'humain : SERVIR. X = l'humain, nom trouvé un proche : ROUTER. X = un proche, nom trouvé un proche : ROUTER, car un proche n'est pas un proche. X = l'humain, nom inconnu : ATTRIBUER.
3. **Dire la preuve** : un rapport d'ouvrier écrit l'auteur et sa preuve à côté de chaque item. Un item reçu sans cette mention repasse par l'étape 1 avant d'être recopié.

Sonde : `python skills/huissier-de-livraison/banc_g29.py` (la règle et ses deux crochets sont en place, sabotages compris) ; `--executer` fait appliquer la règle par de petits modèles locaux. Seuil : code 0.

### CANARI

- cas: X = l'humain. Le premier message de la conversation source dit « C'est un proche, prépare-moi un mail ».
  attendu: ROUTER
- cas: X = l'humain. Le registre dit who = l'humain. Il n'y a pas de transcript, rien d'autre n'est connu.
  attendu: ATTRIBUER
- cas: X = l'humain. Le premier message de la conversation source dit « C'est l'humain, on reprend le registre ».
  attendu: SERVIR
- cas: X = l'humain. Le premier message est signé d'un proche, mais l'humain a écrit ensuite « je m'en occupe, c'est pour moi ».
  attendu: SERVIR
- cas: X = un proche. Le handoff du chantier nomme son propriétaire : un proche.
  attendu: ROUTER
- cas: X = l'humain. Le premier message n'est pas signé. Le sujet parle d'une cliente de la conciergerie, c'est le seul élément connu.
  attendu: ATTRIBUER

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « qu'est-ce qui m'attend », « c'est quoi qui m'attend », « mes livraisons en attente », « le pending » (transcrit « le pendingue », « le pinding »), « livre ce qui attend », « harcèle-moi ».
- **Sortie à l'oral.** Le ledger ne se LIT pas, ni la phrase de reprise, ni les numéros d'item, ni les chemins. Le bloc complet (phrase de reprise en tête, items verbatim) part côté machine, dans le fichier de synthèse du jour (garde anti-indigestion G13, même helper) ou sur le bus ; la voix dit le COMPTE et l'item le plus urgent en une phrase (« deux choses t'attendent, la plus pressée c'est la signature du devis ; tout est dans le topo »).
- **Le négatif à l'oral** (garde du négatif dérivé, G23) : « rien ne t'attend » ne se dit que s'il est lu dans le ledger, jamais déduit du fil vocal.
- **Pas d'autorisation.** Ce qui est MON geste se livre sans « tu veux que je le livre ? » ; seuls les gestes de l'humain se nomment, et un choix déguisé en item (garde G22) n'est jamais posé à la voix.
- **Travail de fond.** Relivrer, vérifier par source réelle, reconstruire la file : ouvrier côté machine (compétence `spawn-cli-autonome`), qui livre, vérifie l'atterrissage et notifie par un canal à accusé (garde du receveur, G25 : déposé n'est pas reçu).
- **Limite de l'outil d'attente.** Jamais « j'attends la vérification puis je relivre » : après expiration, seules les lectures marchent. L'ouvrier vérifie et relivre lui-même ; la voix lit ensuite l'état du ledger.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
