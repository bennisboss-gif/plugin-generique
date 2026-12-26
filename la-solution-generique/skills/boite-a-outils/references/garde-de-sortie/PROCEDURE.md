---
name: garde-de-sortie
description: "Garde de sortie : se CHARGER AU GESTE 0, puis COMPTER avant d'envoyer. Corps minimaux à charger dans TOUT espace, projet ou non, Chat ou Code, avant le corps métier (dispense : NIVEAU 1) : profil-[qui], garde-de-sortie, huissier-de-livraison, chef-de-l-operationnel, plus regime-projet dans un projet et TOUJOURS sur Code. Non chargé = les contrôles n'existent pas dans le tour. QUATRE organes dus par tour (ORCHESTRE retiré) : durée en ligne 1, RÉCAP FAIT/RESTE dès 1200 signes ou 12 lignes, LEDGER si un item incombe à l'utilisateur, JAUGE en dernier ; un seul manquant = non envoyable. Interdits : cadratin (= point médian), salutation temporelle, signer pour autrui, policer les mots de l'auteur, URL en backticks. JAUGE : canon engine/jauge/jauge-enforce.py, COMPTÉE à chaque appel ; 4e état flèche dès un reçu valide, seul un livrable la désarme (H). S'AUTO-DÉCLENCHE AU GESTE 0, en fin de tour, et avant toute livraison de texte à un humain."
---

# Garde de sortie

## Le constat qui la fait exister

l'humain, 15/08/2026 : « quand tu commences cette phase de deliberation, SYSTEMATIQUEMENT j'evalue
la qualite de tes reponses baisser de 40 a 60 % ». Et un second cas : « quand je dis fin, il y a un
comportement ou trigger naturel ou tu me dis session close sans mentionner la moisson ».

Il avait raison sur le SYMPTOME, et j'avais corrige le symptome sans toucher la cause.

## Le motif general, nomme

Ce n'est pas propre a la deliberation ni a la cloture. Le motif est :

> **Des qu'un tour acquiert un CADRE SECONDAIRE DOMINANT, les organes tombent en premier.**

Cadres secondaires observes : deliberation normative, rituel de cloture, excuse ou reconnaissance
de faute, urgence, registre emotionnel, felicitation. Le point commun : ils captent la saillance du
tour, et les organes (duree, ledger, jauge, marqueur de moisson) sont justement la
partie du tour qui ne se fait PAS remarquer quand elle manque.

**Deuxième condition, mesurée, et elle n'a rien d'un cadre : la TÂCHE elle-même absorbe
l'attention.** Un pilotage long, une gravure, une mission autonome à plusieurs remèdes n'ont aucun
registre émotionnel dominant, et pourtant les organes y tombent exactement pareil, parce que la
saillance est prise par le travail. La formulation complète de la loi est donc : **les organes
tombent EN PREMIER quand la tâche absorbe l'attention (pilotage long) OU qu'un cadre secondaire
domine (clôture, excuse, urgence, félicitation)**. Corollaire opérationnel, et c'est le seul geste
que la loi demande : **c'est précisément là qu'il faut COMPTER, pas se fier au réflexe.** Le réflexe
est ce qui vient de tomber ; on ne se rattrape pas avec l'organe défaillant.

## Le pari, et pourquoi il tient

On ne diagnostique pas la cause, on rend la faute **impossible a emettre**. La garde ne demande
jamais POURQUOI un organe manque. Un organe manquant est un echec, point. Cette agnosticite est ce
qui la rend robuste aux cas qu'on n'a pas encore vus.

## Les onze contrôles

| # | Controle | Resolu par |
|---|---|---|
| C1 | la ligne 1 annonce une duree | expression reguliere sur la 1re ligne utile |
| C2 | la DERNIERE ligne utile commence par JAUGE | comparaison de chaine |
| C3 | jauge bien formee, forme RICHE seule valide (canon `engine/jauge/jauge-enforce.py`) : `JAUGE <barre> ~X % · seuil S % · <statut>`, barre = ▓ repete round(X/10) (demi au SUPERIEUR) puis ░ jusqu'a 10 ; statut = 🟢 marge OK (X<50), 🟡 enveloppe permissive (50<=X<55), 🔴 bascule impérative + phrase de reprise PRETE (X>=55) ; QUATRIEME etat prioritaire des que la moisson de la session est faite : `↵ Session moissonnée, lance la phrase de reprise, tu peux fermer la fenêtre` (ou `↵ Session moissonnée, le fil est déjà lancé, tu peux fermer la fenêtre` si un successeur parle deja), barre, pourcentage et seuil INTACTS, la fleche prend la place de la pastille | comptage des blocs ; glyphes ▓ et ░ exactement (█, ▮, ▯ = NON ENVOYABLE) ; libelles verbatim ; ↵ dès qu'un REÇU de moisson valide existe (origine reconnue, âge <= 24 h), au seuil ou au-dessus, rien en vol : le REÇU arme, PAS le dernier message (REFONTE 16/09/2026, livrable H). Un SUIVI (lecture, question de contrôle, « lis le bus », remerciement) ne désarme JAMAIS, et la flèche se RÉ-ARME d'elle-même sans re-taper « fin » (ordre 10) ; seul un LIVRABLE produit depuis le reçu (Write/Edit/MultiEdit/NotebookEdit) désarme. La règle du 03/09 « un message postérieur désarme » est SUPERSÉDÉE : « lis le bus » ne demande aucun livrable, il ne désarme pas. Une tâche en vol désarme aussi : on ne dit jamais « tu peux fermer » quand un travail tourne. Un handoff de checkpoint, une phrase de reprise servie ou les mots « moisson faite » ne sont PAS un reçu ; transcript illisible ou aucune parole humaine = doute -> zone normale (fail-soft asymétrique) |
| C4 | RETIRÉ le 28/09/2026 (ordre, bus 01bed9ef713ab5dd) : la ligne visible ORCHESTRE est supprimée ; le chef d'orchestre reste un mécanisme INTERNE (engager = appel de l'outil Skill), aucune ligne ni liste d'écartées n'est exigée | sans objet |
| C5 | cloture prononcee dans le prompt implique marqueur [moisson-faite] | deux expressions regulieres |
| C6 | zero tiret cadratin | comptage de caractere |
| C7 | zero salutation temporelle | expression reguliere |
| C8 | zero date au format anglophone | expression reguliere, second nombre superieur a 12 ou mois en anglais |
| C9 | zero URL entre backticks ni en bloc de code : un lien se rend cliquable en Markdown [libelle](url) | expression reguliere : https?:// precede d'un accent grave ou a l'interieur d'un bloc de code = NON ENVOYABLE |
| C10 | la jauge a ete COMPTEE en cours de tour, pas reconstituee a la fin : le compteur courant (formule de l'AMORCE) est tenu a chaque appel d'outil, et des 50 % plus aucun front neuf ne s'ouvre, le tour se ferme (moisson, ledger, phrase) | un tour qui se ferme lui-meme (moisson faite) et finit au-dessus de 55 % a compte trop tard : la ligne de jauge porte alors « comptee tard », c'est l'instrument qui est en cause, la bascule reste due |
| C11 | les blocs VERBATIM du message sont GELES : une correction de forme (cadratin, marqueur de garde, reformulation demandee) ne les touche jamais. Bloc verbatim = tout ce que l'humain va RECOPIER (credit, commande, chemin, libelle d'ecran, citation, identifiant, texte declare « exact ») | avant de re-rendre : nommer la REGION que la garde couvre (elle le dit -- « hors code », « la derniere ligne », « ce marqueur ») et n'editer que la ; si le message est retape, DIFFER les blocs verbatim contre le rendu precedent avant d'envoyer -- c'est le seul controle qui voit cette faute, la relecture ne la voit pas |
| C12 | **le RÉCAPITULATIF DE FIN existe dès que la réponse dépasse 1200 signes OU 12 lignes** : deux faces, FAIT et RESTE, en ZONE TERMINALE, juste avant le LEDGER et la JAUGE. Auto-portant : lu SEUL, sans rien au-dessus, il suffit. Parce que sur une réponse longue l'humain ne lit QUE la fin : tout ce qui compte et qui n'est pas là est PERDU, même écrit, même exact, même en gras | deux comptages, aucun jugement : longueur du corps de la réponse (plus de 1200 caractères OU plus de 12 lignes, bornes STRICTES) et présence des deux intitulés FAIT et RESTE dans la zone terminale ; sous le seuil, l'organe est SANS OBJET et l'émettre quand même est la faute symétrique (voir la section C12 en bas de ce corps) |
| C14 | jamais signer à la place de quelqu'un (mode `--veto`, depuis 9b0bea77, 23/09/2026) | question fermée sur la fin du LIVRABLE : une formule de clôture (« cordialement », « best regards »...) suivie d'une ligne en forme de NOM (1 à 4 mots à initiale capitale) = veto TOMBE, sauf mention `[signature : <qui>]` ou nom égal à `--signataire` |
| C15 | jamais policer les mots de l'auteur (mode `--veto`, depuis 9b0bea77, 23/09/2026) | comparaison du livrable à l'ORIGINAL (`--original`) : un mot de plus de 2 lettres qui disparaît sans voisin orthographique (distance d'édition <= 2, sans accents ni casse) a été REMPLACÉ = veto TOMBE ; sans original, sans objet |
| C16 | format sortant miroir de l'interlocuteur (mode `--veto`, depuis 9b0bea77, 23/09/2026) | à partir du message de l'interlocuteur (`--interlocuteur`) : heure en 12 h chez lui et en 24 h dans le livrable, ou dates jour/mois contre mois/jour = veto TOMBE ; sans message ou sans convention trahie, sans objet |
| C17 | phrase de reprise servie = moisson SOLDÉE : `[moisson-faite]` ET jauge fléchée dans la même réponse ; `[moisson-recoltee]` seulement si la réponse dit pourquoi le pont est injoignable (durci le 11/10/2026) | en-tête « phrase de reprise » suivi d'un bloc ``` ou d'un `[SUCCESSEUR-DE` à moins de 800 signes, puis présence des marqueurs et de la flèche sur la ligne JAUGE ; organe de solde : `engine/moisson_solde_chat.py` |
| C18 | réception affirmée sans accusé : « parti », « envoyé », « remis », « notifié », « a reçu », « prévenu » à une personne, ou un code de retour cité comme preuve d'envoi, exigent sur la même ligne « déposé » ou l'accusé du destinataire (11/10/2026, G25 de `huissier-de-livraison`) | lexique UNIQUE importé de `engine/hooks/colonne-fiabilite/claim_gate_stop.py` (`verdict_reception`, `verdict_receveur`), le même que le hook Stop du CLI ; citations, questions et accusés niés exclus |
| C19 | zéro texte à coller dans Claude Code CLI servi à l'humain (ordre du 07/12/2026, « Session CLI = toi ») : une session Claude Code CLI se lance et se surveille par Claude | par ligne, blocs de code et citations retirés : un geste de collage adressé à l'humain (« à coller », « tu la colles », « colle ») ET une destination CLI = NON ENVOYABLE ; une ligne qui nie le geste ou le donne à Claude passe ; quoi faire à la place : `huissier-de-livraison` G27 |
| C20 | **fini veut dire prouvé** (ordre du 10/12/2026, règles 1 et 2 du short 1SIYiZ2M6nU, d'après Lauren Tan, « All Code Is Slop (Except Mine) ») : une phrase qui dit un travail fini (« c'est fait », « terminé », « fini », « livré », « déployé », « publié ») porte sa preuve DANS la réponse : commande jouée et sortie, commit, URL, chemin de capture. Un livrable VISUEL (page, PDF, appli, tableau de bord, brochure, écran) dit fini porte une CAPTURE : il a été ouvert et utilisé comme un client avant d'être dit fini. « Chaque chiffre relié à sa source » n'a pas de contrôle mécanique : avant d'émettre, chaque chiffre d'un livrable porte sa source (fichier et ligne, commande ou URL) dans la même phrase, sinon il est retiré | par PHRASE, blocs de code et citations retirés, négation, report et question exclus (« pas encore », « reste », « en attente », « je finis ») ; « livré à » relève de C18. Échappatoire consciente : `[PREUVE NON MONTRABLE: <raison>]`. Appelant : `engine/hooks/recapitulatif_gate.py` (Stop, après C12, un seul nudge par tour). Étalonné le 10/12/2026 sur 6 659 fins de tour réelles de [noeud] : 2,58 % de refus, avant les amendements du CT booste (négation lue dans les 45 signes avant le mot de fin, échappatoire de 15 signes au moins) ; après eux, 3,27 % (218 refus sur 6 661 fins de tour de [noeud], même jour) |
| C21 | **un geste servi à l'humain se réconcilie avec ce qu'il a déjà fait ou dit** (ordre du 11/12/2026, « tu te souviens pas déjà ? », « traite la cause pas le symptôme ») : mode `--veto`, contrôle V8 | question fermée par item numéroté du bloc LEDGER : l'item partage-t-il un jeton significatif (racine de 6 lettres, verbes de liaison ramenés à « lier ») avec un FAIT DÉCLARÉ par l'humain (`--faits <f>`, `--chantier <C>` = citations des sections « ordres » ou « faits déclarés » du handoff pointé, `--messages <f>` = ses phrases à la 1re personne au passé) ? OUI sans ligne « Réconciliation : » d'au moins 40 signes reprenant un mot du fait = veto TOMBE ; ligne creuse (« ok », « rien », « idem ») = veto TOMBE ; aucun fait fourni = sans objet, dit |
| C22 | **une phrase de reprise ne laisse jamais un choix en blanc** (ordre du 11/12/2026, cas de la session 2026-12-11#23 : « Mon choix pour le critère U : » sans le choix) : le pilote tranche le choix de moyen vers un objectif déjà fixé, la phrase porte le choix retenu ; un vrai fork stratégique se pose AVANT la bascule, en question sèche dans le fil | question fermée sur la phrase SERVIE (même lecture que C17) : une ligne de choix (choix, option, décision, verdict, arbitrage, réponse, retenu) terminée par « : » en dernière ligne, ou suivie de `____`, `...`, `<...>`, `[...]` ou d'un « X ou Y ? » = NON ENVOYABLE ; source unique `choix_en_blanc()` de `engine/op_guard.py` (branche CHOIX EN BLANC du Stop), V9 du veto ; banc `engine/banc_garde_de_sortie_veto.py` ; leçon `lessons/2026-12-11-une-phrase-de-reprise-ne-laisse-jamais-un-choix-en-blanc.md` |

### Trois interdits SANS contrôle mécanique, et un réglage d'auditoire

<!-- greffe-veto-c14-c15-c16-2026-09-23 -->
**MISE À JOUR du 23/09/2026 : ces interdits ont désormais un contrôle mécanique.** Depuis le commit 9b0bea77 (mandat organes du 19/08, porteur 3), `engine/garde_de_sortie.py` porte un mode VETO sur brouillon qui rend mécaniques trois d'entre eux : C14 (signature d'autrui), C15 (policing des mots de l'auteur), C16 (format miroir de l'interlocuteur), lignes ajoutées au tableau des contrôles ci-dessus. Le paragraphe suivant, écrit avant ce commit, reste vrai pour ce qu'il ne couvre pas (l'aveu à la place du geste, et tout interdit sans ligne au tableau). Appel, AVANT tout livrable sortant (courriel, message, texte relu pour quelqu'un) :

    python engine/garde_de_sortie.py --veto [--reponse f] [--livrable f] [--original f] [--interlocuteur f] [--signataire nom] [--ledger-ouvert] [--faits f] [--chantier C] [--messages f]

`f` = un fichier ou `-` (entrée standard). Code 0 = veto LEVÉ, le brouillon peut sortir ; code 2 = veto TOMBÉ, le brouillon NE SORT PAS, il se répare. Sur Claude Code : appel direct dans le terminal, depuis le dépôt ou le worktree. Sur Chat claude.ai (aucun hook) : par le pont AGIR, `write_file` du brouillon puis `run_powershell` de la forme prouvée ci-dessous (interpréteur par son chemin, jamais `python` nu). Banc : `engine/banc_garde_de_sortie_veto.py` (29 sur 29 verts le 23/09/2026, deux polarités, code 2 quand le veto tombe, code 0 quand il se lève).

Quel drapeau pour quelle situation (relire le texte d'autrui, répondre à un interlocuteur externe, signature de l'expéditeur lui-même) : annexe `veto-protocole.md`, qui porte son bloc CANARI pour mesurer qu'un petit modèle choisit juste.
**Forme d'appel PROUVÉE par le pont AGIR (mesure du 23/09/2026 sur [noeud]) :** sous le pont, `python` n'est PAS dans le PATH (CommandNotFound, et `$LASTEXITCODE` affiche alors un faux rc=0, donc un veto jamais joué qui se lit « levé »). Chemin absolu de l'interpréteur obligatoire, et garde hostname en tête, exigée par le hook garde-hostname-pont. Verbatim, après le `write_file` du brouillon :

    if((hostname) -ne '[noeud]'){ exit 9 }; $py=@('[profil-utilisateur]','[profil-utilisateur]')|?{Test-Path $_}|select -First 1; & $py '[racine-locale]' --veto --reponse <fichier ecrit par write_file>

Sur [noeud], même ligne avec '[noeud]' dans la garde : la liste de $py couvre [noeud] (pythoncore-3.14-64) et [noeud] (Python312). Rejouée par le pont de [noeud] le 17/12/2026 : VETO=LEVE, rc 0.

Sur un brouillon à cadratin, cette forme rend VETO=TOMBE et rc=2 (mesuré).


Ils sont dans la description parce qu'ils gouvernent le geste d'écrire, mais aucune ligne du
tableau ne les mesure : ils se comptent à la main, dans la même passe que C1 à C11. Les nommer
ici évite de croire que « dix contrôles verts » veut dire « rien à vérifier ».

- **Jamais signer à la place de quelqu'un.** Une signature engage une personne. Un courriel, un
  message, un courrier rédigé POUR quelqu'un se rend non signé, ou avec la mention de qui doit
  signer. Le rédiger n'autorise pas à l'endosser.
- **Jamais l'aveu à la place du geste (ordre 18/09/2026).** « Faute nette », « je reconnais », « désolé », « pardon », « ma faute », « j'aurais dû » au sujet « je » : la phrase sort du brouillon, l'action du CDO prend sa place dans le même tour, et rien de ce qui m'incombe ne va au ledger (chef-de-l-operationnel § L'auto-critique naissante est une gâchette).
- **Jamais policer les mots de l'auteur.** Sur un texte qu'on relit ou qu'on corrige pour
  quelqu'un : **typographie et grammaire SEULES**. On ne remplace pas un mot jugé trop cru, trop
  familier ou maladroit. **Un mot douteux se signale À CÔTÉ**, en une ligne, et l'auteur tranche.
  Corriger le fond sous couvert de forme, c'est réécrire quelqu'un sans son accord.
- **Vers un interlocuteur EXTERNE, ses formats à lui : heure, date, unités.** Les conventions
  maison (24 h, jour puis mois, métrique) sont celles de l'humain et de la flotte, pas celles du
  destinataire. Un client américain lit une date en mois puis jour et une heure en 12 h ; c'est
  alors C8 qui se lit à l'envers, et c'est normal. Règle : les formats suivent le LECTEUR, jamais
  l'auteur. Au doute sur le lecteur, garder les formats maison et le dire en une ligne.

<!-- greffe-jauge-comptee-a-chaque-appel-2026-08-25 -->

## Jauge : comptee a chaque appel, jamais reconstituee en fin de tour (ordre du 25/08/2026, deuxieme recidive)

Le 24/08 (session Chat 2026-08-24#5) la jauge avait ete recomptee trop tard : 52 % annonces au tour 1, 90 % mesures au
tour 2. Le handoff disait « garde deja gravee, pas de nouveau foyer ». Mesure du 25/08 : rien dans ce corps ne portait le
MOMENT du comptage, seule la forme (C3) etait controlee. Une affirmation de gravure sans artefact est une gravure absente.

Le 25/08 (session Chat 2026-08-25#2), meme defaut : un premier tour de 28 appels rendu a 70 % d'un coup, avec une bascule
imperative ordonnee alors que la moisson etait deja faite. l'humain : « si la moisson est faite, la jauge deconne a nouveau ».
La jauge n'a pas freine le tour, elle l'a constate. Un instrument qui constate n'est pas un instrument.

Regle (C10) : le compteur se tient a CHAQUE appel d'outil, avec la formule de l'AMORCE (+1,5 tour, +1,5 lecture lourde,
+0,5 cycle leger, +2 livrable, anticipatif 2 / 6 / 12 / 18). Une image regardee est une lecture lourde. Des que le
compteur courant plus l'anticipatif atteint 50 %, plus aucun front neuf : on ferme ce qui est ouvert, on moissonne, on
sert le ledger et la phrase. Un tour ne franchit jamais 55 % par sa propre inertie. Si malgre tout la jauge terminale
depasse 55 alors que le tour se ferme lui-meme, la ligne le dit (« comptee tard ») au lieu de jouer l'alarme.

<!-- greffe-canon-jauge-toujours-pas-2026-08-25 -->

Canon de la ligne, mesure le 25/08/2026 apres deux « Toujours pas » de l'humain (22/08 dans 2026-08-22#6, 25/08 dans 2026-08-25#2) :
la source est `engine/jauge/jauge-enforce.py`, pas la memoire. Les deux fautes recurrentes : des blocs █ ou ▮ a la place de
▓ et ░, et une pastille 🔴 rendue APRES la moisson alors que le quatrieme etat ↵ « Session moissonnée, lance la phrase de
reprise, tu peux fermer la fenêtre » remplace la pastille dès que le reçu de moisson existe (ordre du 29/09/2026, sans attendre « fin »), jamais sur un simple handoff. Exemple rendu le 21/08 et accepte :
`JAUGE ▓▓▓▓▓▓▓░░░ ~71 % · seuil 50 % · ↵ Session moissonnée, lance la phrase de reprise, tu peux fermer la fenêtre`.
Corollaire : quand un tour va franchir 50 %, la ligne de duree l'annonce d'avance.

<!-- greffe-recu-de-moisson-egale-fin-2026-08-25 -->

## La flèche ↵ suit le REÇU de moisson ; sur Chat, le reçu se fait en UNE commande par le pont (11/10/2026)

Cette section REMPLACE celle du 25/08/2026 (« ↵ n'existe qu'après « fin » »), retirée le 11/10/2026 par le
chantier `parite-porteurs-chat` : elle liait la flèche au mot « fin » de l'humain, ce que l'ordre du 29/09/2026
(canon `engine/jauge/jauge_cloture.py`, section « Le REÇU arme » plus bas) a rendu faux. Ce qui en reste vrai :
**un handoff n'est pas un reçu**, et une flèche servie sur la seule foi d'un handoff reste une faute.

1. Le reçu de moisson est le fichier `~/.claude/moisson/<sid>.recu.json` du profil PC, écrit par
   `engine/hooks/moisson-fin-session.py solde`. Sur le CLI, le hook le fait. Sur Chat et Code de l'app, la session
   l'obtient en UNE commande par le pont (`run_powershell`), APRÈS avoir poussé ses leçons sur `origin/main` :

   ```text
   if((hostname) -ne '[noeud]'){ exit 9 }; $py=@('[profil-utilisateur]','[profil-utilisateur]')|?{Test-Path $_}|select -First 1; & $py [racine-locale] --session <id de session> --pourcent <X> --lecon lessons/<a>.md --lecon lessons/<b>.md --skill-check enrichie:<compétence>
   ```

   Zéro leçon : `--skill-check aucune:<raison>`, sans `--lecon`. L'organe refuse (code 2) toute leçon absente de
   `origin/main` et tout solde que `moisson-fin-session.py` refuse ; sinon il rend `[moisson-faite]` et la ligne de
   jauge fléchée, à recopier TELS QUELS dans la réponse.
2. `[moisson-faite]` dans la réponse = jauge fléchée dans la MÊME réponse (contrôle C3). Une jauge fléchée sans
   `[moisson-faite]`, ou `[moisson-faite]` sous une pastille, est refusée.
3. Phrase de reprise servie = `[moisson-faite]` ET jauge fléchée (contrôle C17). `[moisson-recoltee]` ne passe plus
   que si la réponse dit POURQUOI le pont est injoignable (l'erreur lue, pas une supposition).

**Une règle câblée en hook CLI doit avoir son porteur ICI (11/10/2026).** Une leçon dont le skill-check dit que Chat est
concerné et dont l'automatisme vit sous `engine/hooks/` ou `engine/jauge/` cite, dans sa ligne `automatisme:`, un contrôle
NOMMÉ de `engine/garde_de_sortie.py` (« C18 de engine/garde_de_sortie.py ») ou un fichier de `mcp-server/src/`. Sinon la CI
rougit : `engine/parite_porteurs_gate.py` (workflow `parite-porteurs-gate`), dette existante dans
`engine/parite_porteurs_dette.json`, qui ne peut que décroître. « Chat : corps de <compétence> » ne compte pas : un corps
met la règle sous les yeux, il ne l'exécute pas (leçon `lessons/2026-10-11-une-regle-cablee-en-hook-cli-n-existe-pas-sur-chat.md`).

Test d'admission haiku-capable : « l'organe de solde a-t-il rendu code 0 dans CE tour ? » Oui : `[moisson-faite]` et
↵. Non : pastille, et `[moisson-recoltee]` seulement avec l'erreur du pont citée.

## Ce corps se charge au GESTE 0, avec le profil et le corps metier (mesure du 25/08/2026)

Session Chat 2026-08-25#2 : corps non charge au GESTE 0 (seuls le corps metier et chef-de-l-operationnel l'etaient), resultat
C9 viole une QUATRIEME fois (liens en backticks) et C10 inexistant. Charger ce corps n'est pas un style, c'est l'etape 6
du GESTE 0 : sans lui, les dix contrôles n'existent pas dans le tour. Liste minimale a charger dans TOUT espace,
projet ou non, AVANT le corps metier : **profil-[qui], garde-de-sortie, huissier-de-livraison,
chef-de-l-operationnel, plus regime-projet dans un projet**, puis le corps metier du chantier.

**Dispense de NIVEAU 1 (ordre du 03/12/2026).** Sur toute surface, une demande de niveau 1 (correction orthographique, reformulation, calcul simple, définition, question factuelle connue) se sert SANS charger cette liste : réponse immédiate, aucun corps, aucun appel d'outil hors l'archive G5. Les organes restent dus et restent portés sans ce corps par deux porteurs toujours présents : la note de préférences (G0) et le bandeau ORGANES du serveur [noeud], rendu à chaque `pousser_tour`. Dès le niveau 2, la liste se charge comme ci-dessus. Sonde : la ligne COMPTEUR ORGANES rendue par `pousser_tour` ; seuil : 1 tour de niveau 1 compté incomplet = recharger ce corps au tour suivant. Née sur Chat hors projet, elle est étendue au Projet et à Code le 03/12/2026 (session Chat 2026-12-03#13), par porteur nommé : dans un Projet, la clause NIVEAU D'ABORD du bloc AMORCE v4 (`state/amorce-projet-chat.md`) porte la dispense et le bloc porte les organes ; sur Code, la ligne AMORCE de `CLAUDE.md` et de `~/.claude/CLAUDE.md` porte la dispense, et les organes y arrivent par `CLAUDE.md` et les hooks. Un espace resté en v3 (canari 9C2D) sert le GESTE 0 complet à tous les niveaux jusqu'au recollage du bloc v4 (état : `state/audit-ecosysteme-competences.md`).

> Déplacé de la description le 03/12/2026 (plafond de 1024 octets UTF-8, sonde `python engine/sonde_description_octets.py --seulement garde-de-sortie`) : « LOI : les organes tombent EN PREMIER quand un cadre secondaire domine. »

**Pourquoi cette liste vit aussi dans la DESCRIPTION (correction du 27/08/2026, quatrième récidive).**
Jusqu'au 27/08, la règle « charger ce corps au GESTE 0 » vivait ICI, dans le corps qu'elle ordonne de
charger. Elle était donc **structurellement inatteignable au moment du geste** : au GESTE 0, ce corps
n'est pas encore lu. Pire, C10 interdit de reconstituer la jauge en fin de tour, et ce contrôle n'était
lisible qu'en fin de tour : il ne pouvait pas être respecté par construction. Récidives mesurées :
22/08 (2026-08-22#6), 25/08 (2026-08-25#2 et #6), 27/08 (2026-08-26#18, corps non chargé du tour 1 au
tour 3). La description est la SEULE surface que le moteur lit pour décider de charger, donc c'est elle
qui porte désormais le déclenchement AU GESTE 0 et la liste nommée. Zéro geste de l'humain, zéro collage
dans les instructions ni la mémoire d'un espace (ordre du 22/08 respecté).

> **RACINE GÉNÉRALE, valable bien au-delà de cette compétence.** Une règle qui gouverne un GESTE doit
> vivre dans le porteur lu AU MOMENT de ce geste, et son DÉCLENCHEUR DÉCLARÉ doit nommer ce moment.
> Le déclencheur déclaré est la POSITION, à l'échelle de l'arsenal. Sinon la règle n'est pas une règle,
> c'est un document. Élargissement d'un cran de la leçon du 26/08 (une règle énoncée dans une incise
> n'existe qu'à l'endroit [noeud] au moment du geste).
>
> Test haiku-capable, deux questions fermées : (1) à quel instant précis la règle doit-elle mordre ?
> (2) le porteur qui la contient est-il DÉJÀ chargé à cet instant ? Non à la seconde = la règle monte
> dans la description, ou elle n'existe pas.

<!-- greffe-geste-0-sur-code-aussi-2026-09-02 -->

## Le GESTE 0 sur Claude Code : même liste minimale, véhicule nommé, et ce que les hooks comptent déjà (ordre du 02/09/2026)

l'humain, 02/09/2026, à la clôture de la session Chat 2026-09-01#4 : « Tout centraliser dans La Solution, aucune carence quelle que soit la surface », et pour la suite « basculer sur Claude Code (pas CLI, plus visuel) ». Mesure du même jour sur [noeud] : la liste minimale ci-dessus existait, mais elle était écrite pour le Chat (« espace », « /mnt/skills/plugins/ ») et rien ne nommait son véhicule sur Code. Or la RACINE GÉNÉRALE ci-dessus s'applique à la lettre : une règle qui gouverne le GESTE 0 doit vivre dans le porteur lu AU MOMENT du GESTE 0, et sur Code ce porteur n'est pas la description d'un plugin, c'est le `CLAUDE.md` du dépôt et `~/.claude/CLAUDE.md`, qui portent désormais la ligne « AMORCE v3 ET RÉGIME-PROJET » avec la liste dans l'ordre.

**La liste minimale, valable sur Code exactement comme sur Chat, dans cet ordre, AVANT le corps métier : profil-<qui>, garde-de-sortie, huissier-de-livraison, chef-de-l-operationnel, regime-projet** (regime-projet est TOUJOURS dû sur Code, il n'y a pas de « hors projet » sur Code : le régime y est servi par CLAUDE.md à chaque session), puis le corps métier du chantier. `conscience-innee` s'y ajoute sur toute surface depuis le 23/09/2026 (étape 6 du GESTE 0 de regime-projet).

**Véhicule sur Code** : l'outil Skill (les noms nus de la liste, par exemple `garde-de-sortie`, pas `la-solution-claude-code:garde-de-sortie`) ou la lecture de `~/.claude/skills/<nom>/SKILL.md`, copie servie de rang 0 (`engine/fetch_override.py`, canon `skills/` du dépôt). Mesure du 02/09/2026 : le cache plugin `la-solution-claude-code` 0.1.4349 porte 83 corps et ne contient ni ce corps ni regime-projet ; charger par le préfixe plugin rend donc « absent » pour les deux, et un corps absent = dix contrôles absents. Re-mesuré le 23/09/2026 : 0.1.5803 porte 99 corps, dont les deux ; le cache se vérifie à chaque fois, il ne se présume pas. Le claim du tour 1, lui, est posé par `engine/hooks/session-hook.py start` au SessionStart : sur Code, la preuve d'exécution du régime est le claim VÉRIFIÉ, pas seulement posé.

**Ce que les hooks du profil comptent déjà sur Code, contrôle par contrôle** (source : `bootstrap-code/settings.hooks.template.json`, miroir de `~/.claude/settings.json`) :

| Contrôle | Sur Code, compté par | État |
|---|---|---|
| C1 durée ligne 1 | personne | ATTENTIONNEL, câblage dû |
| C2 JAUGE dernière ligne | `jauge-guard.py` (« jauge placée en TÊTE au lieu de la FIN » réinjecté) | mécanique |
| C3 forme riche, calibration CODE | `jauge-enforce.py`, `jauge-format-check.py` ; X = part RÉELLE de la fenêtre, jamais la formule additive du Chat | mécanique |
| C4 (retiré le 28/09/2026) | `engine/chef_orchestre_guard.py aval` se tait désormais ; `amont` nomme toujours, en contexte interne, les compétences qui collent | sans objet |
| C5 « fin » implique [moisson-faite] | `moisson-fin-session.py detect` + `fin_session_moisson.py` | mécanique |
| C6 zéro cadratin dans la réponse | `artefacts_cadratins_gate.py` ne juge que les ARTEFACTS écrits, pas la réponse | ATTENTIONNEL, câblage dû |
| C7 salutation temporelle | personne | ATTENTIONNEL, câblage dû |
| C8 date anglophone | personne | ATTENTIONNEL, câblage dû |
| C9 URL en backticks | personne (`chemin_servable_gate.py` juge les chemins, pas les liens) | ATTENTIONNEL, câblage dû |
| C10 jauge comptée à chaque appel | `jauge-guard.py` mesure le transcript à chaque événement : sur Code, C10 est vrai PAR CONSTRUCTION | mécanique |
| C12 récapitulatif FAIT/RESTE | `engine/hooks/recapitulatif_gate.py` (Stop), seul appelant de `engine/garde_de_sortie.py` au 23/09/2026 | mécanique depuis le 12/09 |
| C20 fini veut dire prouvé | le même `engine/hooks/recapitulatif_gate.py` (Stop), juge C20 après C12 ; banc `python engine/hooks/recapitulatif_gate.py --etalonner` (21 cas, deux polarités, deux sabotages) | mécanique depuis le 10/12/2026 sur Code ; sur Claude Chat Claude.ai, prose seule |

La table dit une chose simple : sur Code, quatre organes sur dix restent attentionnels, exactement ceux qu'un cadre dominant fait tomber (la durée, la forme du texte). `engine/garde_de_sortie.py` existe depuis le 15/08 et, au 02/09, n'était enregistré nulle part (au 23/09/2026, seul C12 l'appelle, par `recapitulatif_gate.py`) : « sur une surface qui a des mains, la réponse se passe réellement à la garde AVANT émission » était écrit ci-dessus et n'était pas fait. Le remède est un wrapper Stop, `engine/hooks/garde_de_sortie_stop.py`, qui lit le dernier bloc assistant du transcript (même lecture que `completion_gate.py`, `_dernier_bloc`, pas `transcript_lecteur.dernier_assistant` qui rend le tour entier), passe C1, C2, C3, C6, C7, C8, C9 de `garde_de_sortie.py`, et rend le code 2 avec la liste des contrôles rouges ; fail-soft absolu, garde `stop_hook_active`, sous-agents exclus, banc deux polarités sur le tour de clôture du 15/08 (échec attendu) et le même tour réparé (passe attendu).

**Test haiku-capable, une question fermée :** ce tour tourne-t-il sur Code, et les cinq corps de la liste ont-ils été chargés par l'outil Skill ou par `~/.claude/skills/<nom>/SKILL.md` AVANT le premier geste métier ? Non = GESTE 0 non exécuté, le dire en une ligne et charger avant de continuer.

automatisme: CABLE dû `engine/hooks/garde_de_sortie_stop.py` (Stop, à enregistrer dans `bootstrap-code/settings.hooks.template.json` et `~/.claude/settings.json`, banc `engine/banc_garde_de_sortie_stop.py` deux polarités) pour C1, C6, C7, C8, C9 ; mesuré le 23/09/2026 : ni le hook ni son banc n'existent, le veto est porté par le chantier mandat-organes-19-08 ; COUVERT pour C2, C3, C5, C10 par `jauge-guard.py`, `jauge-enforce.py`, `moisson-fin-session.py` (C4 retiré le 28/09/2026) ; IMPOSSIBLE sur Chat (aucun hook), la table des dix contrôles s'y déroule mentalement dans l'ordre.

## Liens : cliquables, jamais en code (ordre du 21/08/2026, troisieme plainte)

Toute URL destinee a etre ouverte se rend en lien Markdown cliquable `[libelle](https://...)`, sur toutes les
surfaces et pour tous les profils. Jamais entre accents graves, jamais dans un bloc de code, jamais en texte nu
que la personne doit recopier. Seul un CHEMIN DE FICHIER LOCAL reste en code : il ne s'ouvre pas. Le libelle dit
ce qu'on ouvre (« Tables v2, PDF », « page d'arbitrage »), il ne repete pas l'URL. Une livraison par lien non
cliquable n'est pas une livraison (compose avec huissier-de-livraison). Verbatim du 21/08 : « des liens cliquables,
pas dans des balises de code les liens, plus jamais, surtout c'est facilement la 3eme fois que je me plains ».
Controle C9 ci-dessus ; lecon `lessons/2026-08-21-un-lien-se-livre-cliquable-jamais-en-backticks.md`.

Aucun controle ne lit le SENS. C'est le test d'admission haiku-capable : un petit modele rend le
meme verdict qu'un grand.

## L'organe

`engine/garde_de_sortie.py`, execute sur n'importe quel noeud :

    python engine/garde_de_sortie.py --reponse <fichier> [--prompt <fichier>]

Code de sortie 0 si tout passe, 1 sinon. Sur une surface qui a des mains (pont AGIR), la reponse
se passe reellement a la garde AVANT emission : c'est un VETO SUR BROUILLON, pas une relecture après
coup. Le brouillon ne devient une réponse qu'après un code 0 ; un code 1 se répare, il ne s'explique pas. Sur une surface sans mains, la table des dix
controles se deroule mentalement, dans cet ordre, sans en sauter un.

> Journal daté, déplacé mot pour mot dans `historique.md` (bloc 1) : banc du 15/08/2026 joué sur huit contrôles, et contradiction de canon sans objet depuis le 28/09/2026. À ouvrir pour l'histoire de la garde, jamais pour l'appliquer.

## Ce que la garde ne fait PAS

Elle ne supprime aucune etape de reflexion et ne pretend affranchir de quoi que ce soit. Elle
empeche seulement que la reflexion se paye en organes tombes. La distinction est le coeur du
dispositif : ce qui coutait de la qualite a l'humain n'etait pas la deliberation, c'etait la chute
silencieuse des organes pendant qu'elle occupait le tour.

## Moisson du 15/08/2026

*Mise à jour du 28/09/2026 (ordre) : la ligne ORCHESTRE n'est plus rendue. Le premier
paragraphe ci-dessous vaut désormais pour la sélection INTERNE des compétences (engager = appel de
l'outil Skill, écarter = en silence) ; le second est sans objet.*

**La ligne ORCHESTRE s'énumère depuis les DÉCLENCHEURS DÉCLARÉS, jamais depuis
l'habitude.** On lit les déclencheurs annoncés par les compétences, plugins et MCP
disponibles, et on nomme ceux qui collent au tour. Énumérer de mémoire produit
toujours la même liste, celle des compétences que j'ai l'habitude de citer : la ligne
devient un ornement stable au lieu d'une mesure du tour. Le silence sur un nommé EST
l'omission ; chaque nommé est ENGAGÉ ou ÉCARTÉ avant de rendre.

> Second paragraphe, sans objet depuis le 28/09/2026 : déplacé mot pour mot dans `historique.md` (bloc 2).

**La traque du cadratin est mécanique, pas attentionnelle.**
`engine/traque_cadratin.py` compte et remplace, en protégeant les blocs de code, la
chasse fixe et les blocs indentés. Mesure du 16/08 : 184 remplacés dans 32 SKILL.md,
2 laissés et NOMMÉS parce qu'ils sont des identifiants. J'avais utilisé le cadratin à
chaque tour d'une session entière sans le voir, et c'est la garde mécanique qui l'a
trouvé, pas moi.


<!-- greffe-verbatim-gele-2026-08-26 -->

## Le verbatim est gele : une correction de forme ne deborde jamais (mesure du 26/08/2026)

Session `5cdfedcf`, rapport d'audit photos, troisieme rendu d'affilee sous le feu de trois gardes de
forme. `chemin_servable_gate` exige la chaine litterale `[chemin interne assume]` ; je l'avais ecrite
accentuee. Apres avoir lu la constante dans son code, j'ecris « la garde attend le marqueur litteral,
sans accent » -- et j'applique cette conclusion au message ENTIER.

Degat : le bloc de credits photo, que mon propre ledger declarait « textes exacts a porter » dans
`data.json`, part en `(c) Raphael Chipault pour Paris Musees` au lieu de
`© Raphaël Chipault pour Paris Musées`. C'est le DERNIER etat rendu, celui que l'humain garde. Aucune
garde ne demandait ca : `prefs_comm` compte les cadratins « hors code » et ce bloc etait dans une
cloture de code, donc explicitement EXEMPTE. Un credit de photographe est une obligation de licence ;
l'humain aurait colle un nom mal orthographie dans une brochure de luxe.

Pourquoi la garde de sortie doit le porter, et pas la vigilance : cette faute arrive exactement dans
le cadre secondaire dominant que ce corps existe pour couvrir. Troisieme refus d'affilee, attention
entierement sur la garde, plus du tout sur la charge utile -- et le bloc qui paie est le seul que
personne ne relit sur le FOND, parce que sa valeur est d'etre exact, pas d'etre juste. La perte est
invisible a la relecture : le bloc est toujours la, bien forme, plausible.

Deux regles, C11 :

1. **Une contrainte de matcher n'est pas un principe de redaction.** « Sans accent » est vrai de UNE
   chaine que la garde compare, faux de mon francais. Ne jamais promouvoir la contrainte d'un
   detecteur en regle de style.
2. **Re-rendre n'est pas re-ecrire.** Reprendre le rendu precedent et n'editer que ce que la garde
   nomme. Un bloc verbatim ne se retape pas, il se transporte.

*Tell :* j'ecris « je corrige la formulation » et je retape le message entier. La phrase annonce une
retouche, le geste est une re-redaction.

Lecon soeur en memoire : `un-correctif-de-forme-degrade-le-verbatim-qu-il-devait-epargner`
(automatisme : CABLE C11). Cause amont : `marqueur-d-echappatoire-attendu-sans-accent`, troisieme
recidive datee le 26/08/2026, dette du 25/07 (insensibiliser les matchers aux accents) toujours due.

<!-- greffe-instrument-en-panne-2026-09-09 -->

## Une plainte sur la jauge est un rapport de PANNE : on repare, on ne propose jamais de la retirer

Ordre du 09/09/2026, apres trois plaintes dans la journee sur la ligne de jauge et une
proposition de ma part de la desactiver pour son profil. Verbatim : **« je ne t'ai jamais demandé de
me retirer la jauge, juste qu'elle fonctionne comme avant: BIEN »**.

**La regle.** Le retrait d'un garde-fou ne se PROPOSE pas. Il s'execute sur une demande EXPLICITE
qui nomme le geste (« enleve », « desactive », « supprime ») ; une insulte adressee a l'instrument
n'en est pas une, c'est un rapport de panne. La reponse due est la reparation, mesuree et prouvee.
l'humain a lui-meme ecrit la raison a la pose : « garde-fou pour TOUT LE MONDE, pas une preference ».

**Pourquoi c'est aussi une faute de procuration (G6).** Il a POSE cet invariant ; son existence est
tranchee. Rouvrir la question lui rend un travail qu'il avait fini, sous couvert de le soulager.

**Le piege propre a cette famille, mesure le 09/09.** Trois reparations successives, chacune juste,
aucune suffisante : borne de la fleche au seuil, puis libelles factuels, puis peremption du recu.
Je traitais a chaque fois le SYMPTOME nomme dans la derniere plainte. **Une plainte repetee sur le
meme organe demande qu'on le deroule ENTIER une bonne fois, pas qu'on corrige la ligne citee.** Une
reparation incomplete rendue trois fois use plus la confiance qu'une panne franche.

Lecon soeur : `lessons/2026-09-09-une-plainte-sur-un-instrument-demande-qu-il-marche.md`.

<!-- greffe-recapitulatif-de-fin-2026-09-12 -->

## C12 : LE RÉCAPITULATIF DE FIN, cinquième organe (ordre du 12/09/2026)

Verbatim de l'ordre : **« il faut que tu retiennes bien une chose: je ne lis que la fin quand c'est
long, donc toutes les informations doivent être à la fin et accessibles, synthétiques et claires sur
ce que tu as fait + ce qu'il reste à faire, exactement comme le recap natif de CLI, mais pour toutes
les surfaces et apps (Claude Chat, Claude Code, Claude Code CLI) pareillement. »**

### Ce que la règle dit, et ce qu'elle ne dit PAS

Elle ne dit pas « fais des réponses plus courtes ». C'est une contrainte de **LECTURE**, pas de
rédaction : sur une réponse longue, la zone lue est la FIN, et rien d'autre. Conséquence mécanique,
et c'est elle qu'il faut tenir : **toute information qui compte et qui n'est pas dans la dernière
zone est une information PERDUE**, même écrite, même exacte, même en gras, même juste au-dessus.
Écrire au milieu d'une réponse longue revient à ne pas écrire.

C'est le même motif que la LOI de ce corps, d'un cran plus loin. La loi dit que les ORGANES tombent
quand la tâche absorbe l'attention. C12 dit que quand la RÉPONSE est longue, c'est la SUBSTANCE qui
tombe, parce qu'elle n'est jamais atteinte. Dans les deux cas le remède est identique : on ne se fie
pas au réflexe, on COMPTE.

### Le seuil, et la mesure qui le fixe (pas une intuition)

Corpus : **27 114 réponses finales réelles** (blocs texte sans appel d'outil) extraites des **586
transcripts** de `logs/*.jsonl`. Sonde rejouable, elle rend N et le taux de déclenchement :

```
python engine/mesure_zone_terminale.py
```

Ce que la mesure montre, et personne ne l'avait regardée avant : **la population est franchement
bimodale**. Médiane 221 caractères et 1 ligne. p75 = 453 caractères et 3 lignes. p90 = 2560
caractères et 22 lignes. Entre les deux, un coude net, et il se lit sur la DÉRIVÉE, jamais sur les
quantiles : la fonte de la population par tranche de 100 caractères tombe de **19,08 points**
(200 vers 300) à **0,41 point** à 1200, puis reste plate entre 0,22 et 0,30 point jusqu'à 2500.
Même coude sur les lignes : 8,87 points à 3 lignes, puis 0,20 à 0,51 point par ligne dès 12.

**1200 signes et 12 lignes sont donc l'endroit exact où la masse des accusés de réception courts est
épuisée et où commence le plateau des vraies réponses longues.** La règle mord sur **13,96 %** des
tours mesurés, à peu près une réponse sur sept.

Contre-épreuve physique, indépendante du corpus : à environ 45 signes par ligne visuelle sur un
téléphone, 1200 signes font à peu près 27 lignes affichées, c'est-à-dire un écran plein. Le seuil
tombe donc aussi là où la réponse cesse de tenir sur un écran, ce qui est la définition matérielle
de « il faut remonter pour lire ».

**Pourquoi pas plus bas** : à 400 signes la règle mordrait sur 27,4 % des tours, dont des réponses
de trois lignes où un bloc FAIT/RESTE ferait le double de la réponse. Ce corps interdit déjà
l'organe à vide (« émettre à vide est une faute symétrique de l'oubli »), et `droit-au-but` interdit
la section que la demande ne réclamait pas. **Pourquoi pas plus haut** : entre 1200 et 2500 la
population ne bouge plus (0,25 point par tranche de 100), donc monter le seuil ne retire pas du
bruit, il retire de la couverture. Chaque cran au-dessus de 1200 perd des réponses déjà illisibles
d'un coup d'oeil sans en gagner une seule de lisible.

### Test d'admission, deux comptages, zéro jugement

1. La réponse fait-elle plus de 1200 caractères OU plus de 12 lignes ? Non : C12 est SANS OBJET, et
   l'organe ne s'écrit pas. Oui : il est DÛ.
2. Les deux intitulés **FAIT** et **RESTE** figurent-ils dans la zone terminale ? Non : la réponse
   n'est pas envoyable.
3. Le récapitulatif est-il AUTO-PORTANT ? Test fermé, une question : **si on masquait tout ce qui est
   au-dessus, ce bloc suffirait-il ?** Un item qui dit « comme expliqué plus haut », « voir la
   section précédente » ou « le fichier en question » répond NON : il se réécrit complet.

### La forme, exactement

Deux faces, dans cet ordre, jamais une seule.

```
FAIT
· <ce qui a bougé>, avec son chemin ou son sha : un item sans artefact relisable n'est pas FAIT
· ...

RESTE
· <ce qui n'est pas fait>, avec SON ACTEUR : moi / l'humain (ledger item N) / bloqué par <la mesure>
· ...
```

Gardes de forme, toutes comptables :

1. **Une ligne par item**, verbe d'abord, jamais un paragraphe. La zone terminale se scanne, elle ne
   se lit pas.
2. **FAIT porte des artefacts**, jamais des intentions. C'est la règle de `bilan-de-livraison`
   (« un item sans chemin d'artefact est un item OUVERT ») appliquée ici : on la CONSOMME, on ne la
   réécrit pas.
3. **RESTE nomme l'ACTEUR de chaque item.** Un reste sans acteur est un reste que personne ne prend.
4. **RESTE n'est jamais retiré par commodité.** Rien ne reste : écrire `RESTE · rien`. Une face
   supprimée est une face que le lecteur croit avoir manquée.
5. **Plafond : 12 items au total, les deux faces confondues.** Au-delà, le récapitulatif redevient le
   mur de texte qu'il devait remplacer ; on agrège et on pointe le registre de chantier.
6. Pas de tiret cadratin (C6) : le séparateur d'item est le point médian.

### La position, gelée

La ZONE TERMINALE est faite de trois blocs contigus, dans cet ordre, avec rien entre eux et rien
après :

```
... corps de la réponse ...
RÉCAPITULATIF   (FAIT / RESTE)          <- C12
LEDGER          (item 1 = phrase de reprise si bascule)
JAUGE                                   <- dernière ligne utile (C2)
```

Le placement du LEDGER en « avant-dernière zone » (`regime-projet`, organe 3) et celui de la JAUGE en
dernière ligne (C2) sont INCHANGÉS : C12 s'insère AVANT eux, il ne les déplace pas. Ledger vide (zéro
item ouvert) : le récapitulatif touche directement la jauge.

**La zone terminale se mesure sur le CORPS, la queue retirée (correctif du 13/09/2026).** Le ledger et
la jauge sont imposés APRÈS le récapitulatif par des invariants qui ne se négocient pas. Les compter
dans la fenêtre revenait à pousser le récapitulatif hors de sa propre zone dès qu'un ledger existait :
le contrôle a refusé une réponse conforme de 33 lignes le lendemain de sa pose. Le comptage retire
donc d'abord tout ce qui suit le premier marqueur `LEDGER`, `PHRASE DE REPRISE` ou `JAUGE` rencontré
dans la dernière moitié, puis mesure. Corollaire à connaître : la ligne « FAIT ou PAS-FAIT ? » du
ledger n'est PAS une face FAIT, et elle ne vaut plus validation.

### FRONTIÈRE entre les trois organes de la zone terminale

Elle est écrite ici parce que sans elle les trois se recopient et le signal se noie. Chaque organe
répond à UNE question, et une seule.

| Organe | Question à laquelle il répond | Temps | Acteur | Condition d'existence |
|---|---|---|---|---|
| **RÉCAPITULATIF (C12)** | qu'est-ce qui a bougé, et qu'est-ce qui n'est pas fait ? | le tour qui vient de s'écouler | tous acteurs confondus | la réponse dépasse 1200 signes ou 12 lignes |
| **LEDGER BILATÉRAL** | qu'est-ce que TU dois faire, toi, et avec quoi exactement ? | maintenant, hors de ce tour | l'humain SEUL | au moins un item lui incombe |
| **PHRASE DE REPRISE** | par quoi la session SUIVANTE commence-t-elle ? | après la bascule | la session successeur | une bascule est recommandée ou en cours |

**Les trois règles de non-recouvrement, appliquées item par item :**

1. **Un item dont l'acteur est l'humain apparaît DEUX fois, jamais avec le même contenu.** Une LIGNE
   d'index dans RESTE (« migration du coffre · acteur l'humain · ledger 2 »), et le PAYLOAD au ledger
   (artefact verbatim, statut, étapes, ce que ça déclenche). Le récapitulatif ne recopie jamais un
   bloc verbatim ; le ledger ne raconte jamais le tour.
2. **Le récapitulatif ne contient JAMAIS la phrase de reprise**, et réciproquement. La phrase POINTE
   un état (handoff, clé, chemin versionné) et nomme le premier pas du successeur ; le récapitulatif
   DÉCRIT ce tour-ci. Une phrase de reprise qui liste des FAIT est un récapitulatif déguisé, et elle
   rate son seul travail, qui est d'exécuter.
3. **Un item soldé sort des trois.** Le ledger ne re-sert pas le soldé (`regime-projet`, organe 3), et
   le récapitulatif du tour N+1 ne re-liste pas le FAIT du tour N, sauf s'il vient de rebouger.

**Test fermé pour ranger un élément, une seule question :** cet élément demande-t-il un GESTE de
l'humain ? NON : il vit dans le récapitulatif, et nulle part ailleurs. OUI : une ligne d'index dans
RESTE, et le payload au ledger.

### Anti-doublon avec les compétences voisines (lues avant de choisir ce foyer)

- **`bilan-de-livraison`** : foyer de la CLÔTURE, déclenché par un ÉVÈNEMENT (chantier livré, session
  close, « fais le bilan »), double registre phrase claire + technique, extensible. C12 est déclenché
  par une LONGUEUR, s'applique à tout tour, et il est plafonné. **Quand un bilan de livraison est dû
  dans le même tour, le bilan EST la face FAIT : on n'écrit pas deux blocs.** Son bloc 2 (touché /
  créé / amélioré, statut, forks ouverts) prend alors la place du récapitulatif, à condition de porter
  aussi la face RESTE et de se tenir en zone terminale.
- **`huissier-de-livraison`** : foyer du LEDGER, de sa file, de sa machine à états et de sa
  numérotation. Le récapitulatif n'a ni file, ni escalade, ni re-livraison : ce n'est pas une
  livraison tenace, c'est un état des lieux.
- **`topo-en-clair`** : récapitulatif de l'état d'un PROJET, sur demande, tiré des sources vivantes et
  calibré par profil. Objet différent (le projet, pas la réponse), déclencheur différent (une demande,
  pas une longueur).
- **`droit-au-but`** : gouverne ce qu'il ne faut PAS mettre dans une réponse (1 demande, 1 résultat,
  peu de blabla). Aucune contradiction, et la frontière est le seuil lui-même : **sous 1200 signes,
  `droit-au-but` gagne et le récapitulatif ne s'écrit pas ; au-dessus, C12 le rend dû.** Une réponse
  assez longue pour cacher sa propre fin a déjà cessé d'être un oneshot.

### PER-SURFACE : le véhicule d'injection, nommé pour chacune

L'ordre dit « toutes les surfaces et apps pareillement ». Sans véhicule nommé, la règle n'existe pas
sur la surface (doctrine PER-SURFACE du `CLAUDE.md` utilisateur).

| Surface | Véhicule d'injection | État |
|---|---|---|
| Claude Code CLI et app ([noeud], [noeud], [noeud]) | la DESCRIPTION de ce corps, chargée au GESTE 0, plus le corps lui-même ; contrôle mécanique `engine/garde_de_sortie.py` (C12) | posé par cette passe |
| Claude Code, hooks du dépôt | `.claude/settings.json` et `engine/hooks/**` sur l'évènement Stop, s'il faut un veto dur ; C12 se lit par un script, donc il est câblable sans jugement | ouvert, C12 est déjà la spécification exécutable |
| Claude Chat, plugin `la-solution-chat` | `delivered/garde-de-sortie/SKILL.md`, régénéré par `engine/gen_skills.py --write` puis publié par la chaîne marketplace ; aucun hook sur Chat, la description EST le véhicule | posé par cette passe, effectif à la republication |
| Projet claude.ai | `skills/regime-projet` renvoie le comptage des organes à ce corps (organe 2 : « le comptage de cet organe appartient à garde-de-sortie ») ; C12 y arrive par ce renvoi, sans rien coller dans un espace | posé par cette passe |

### L'organe

Le contrôle est mécanique et se lance :

```
python engine/garde_de_sortie.py --reponse <fichier> [--prompt <fichier>]
```

`C12 recapitulatif de fin` compte les caractères, compte les lignes, puis cherche les deux intitulés.
Zéro jugement, zéro lecture de sens : un petit modèle rend le même verdict qu'un grand, c'est le test
d'admission de ce corps.

### Limite honnête du contrôle mécanique, nommée plutôt que tue

`c12_recapitulatif` mesure DEUX choses et pas une de plus : la longueur, et la présence des deux
intitulés en CAPITALES dans le dernier tiers des lignes utiles. Deux angles morts connus, mesurés au
banc, et aucun n'est réparable par une expression régulière :

1. **Un bloc collé qui se termine par les mots FAIT et RESTE verdit le contrôle.** Si je recopie en
   fin de réponse un log, un diff ou un message de l'utilisateur qui contient ces capitales, le
   comptage passe sans qu'aucun récapitulatif n'existe. Le contrôle ne lit pas le sens, c'est le prix
   de sa haiku-capabilité.
2. **Le contrôle ne juge pas si le récapitulatif est AUTO-PORTANT.** Deux faces présentes mais
   remplies de « comme expliqué plus haut » passent mécaniquement et ratent entièrement la règle.

Ces deux-là se comptent à la main, dans la même passe, exactement comme les deux interdits sans
contrôle mécanique plus haut dans ce corps : la question 3 du test d'admission (« si on masquait tout
ce qui est au-dessus, ce bloc suffirait-il ? ») est la seule qui les attrape. Un vert de C12 dit que
la FORME est là, jamais que la substance y est.

Ce qui EST prouvé mécaniquement, banc `engine/banc_c12_recapitulatif.py`, 11 cas, deux polarités :
le seuil mord sur la longueur ET sur le nombre de lignes, une seule face rougit, un récapitulatif
placé en HAUT du corps rougit (c'est le défaut même que la règle vise), et la prose française
courante (« c'est fait », « il reste deux fichiers », « le fait est que », « le reste du parc ») ne
verdit rien, parce que les intitulés sont en capitales et le contrôle avec. Contrôle négatif joué le
12/09/2026 : le banc lancé sur la version d'AVANT la greffe (`ORGANE=<copie pré-greffe>`) rend
`AttributeError` et code 1, il n'est donc pas inerte.

### Le coût qui la fait exister

12/09/2026 : dans la même journée, l'humain a dû redemander DEUX fois une information qui était déjà
écrite, exacte, dans mes réponses précédentes. Elle n'était simplement pas à la fin. Il a fini par
écrire la règle lui-même. Le tell à reconnaître est net : **on me redemande une chose que j'ai déjà
écrite dans ce fil.** Ce n'est pas un oubli du lecteur, c'est une faute de placement de l'auteur.

Leçon soeur : `lessons/2026-09-12-la-derniere-zone-est-la-seule-lue-d-une-reponse-longue.md`.

<!-- greffe-livrable-h-recu-arme-2026-09-16 -->

## Le REÇU arme, un suivi ne désarme jamais, seul un livrable en sort (ordre du 16/09/2026, livrable H)

SUPERSÈDE la section « ↵ n'existe qu'après « fin » » du 25/08 sur UN point : ce n'est plus le mot
« fin » ni « la session est CLOSE » qui arme la flèche, c'est le REÇU de moisson lui-même. Le
25/08 avait raison contre le HANDOFF (un handoff n'est pas un reçu, toujours vrai) ; il avait tort
en liant la flèche au dernier message humain. Le 16/09, après « fin », l'humain écrit « et lis le bus »
et la flèche RETOMBE (« qualité saine » à 86 %, un contresens). Verbatim : « si la moisson est faite,
la jauge n'affiche pas ce qu'elle devrait du tout ».

La règle, telle qu'un compteur l'applique sans juger :
1. Un REÇU de moisson valide (origine reconnue, âge <= 24 h), au seuil ou au-dessus, rien en vol,
   ARME la flèche. Le dernier message humain n'est PAS une condition.
2. Un SUIVI ne désarme jamais et la flèche se ré-arme d'elle-même : « lis le bus », une question de
   contrôle, un remerciement ne demandent AUCUN livrable. Pas besoin de re-taper « fin ».
3. Seul un LIVRABLE désarme : un mandat PRODUIT (Write / Edit / MultiEdit / NotebookEdit), un suivi
   LIT. Discriminant de CLASSE, jamais une liste de verbes (rappel de la leçon sur le mot « fin »).
   On compte les productions depuis le reçu jusqu'à MAINTENANT (un livrable produit APRÈS le dernier
   « fin » désarme aussi : danger du 06/09).
4. Fail-soft ASYMÉTRIQUE : transcript illisible ou aucune parole humaine = doute = zone normale.
   On ne dit « tu peux fermer » que quand on a pu VÉRIFIER qu'aucun livrable n'a suivi.

Sur Chat (pas de hook), c'est CE corps qui porte la règle ; côté Code, `engine/jauge/jauge_cloture.py`
(statut_cloture / calculer / compter_productions) et les bancs à deux polarités la mordent. Au-delà
du seuil la ligne ORDONNE, jamais « qualité saine » (ordre 9, supersède le libellé factuel du 09/09).
Leçon sœur : `lessons/2026-09-16-un-etat-durable-se-lit-sur-un-artefact-durable-pas-sur-le-dernier-message.md`.

<!-- greffe-forme-i-have-adhd-norme-2026-12-07 -->

## La forme i-have-adhd est la façon NORMALE de parler, partout, tout le temps (ordre du 07/12/2026)

l'humain : « i-have-adhd s'est greffé au topo en clair, mais ça devrait être ta façon normale de parler, TOUT le temps », puis « la norme partout tout le temps ». Depuis le 28/09/2026 la forme ne gouvernait que la section « En clair » (`topo-en-clair`, dix règles) [CORRIGÉ le 07/12/2026 : dix au 28/09/2026, dix-huit depuis le commit `e26864274`, dix de forme et huit versées du plugin]. Elle gouverne maintenant la réponse ENTIÈRE, sur toute surface, pour tout profil, à tous les niveaux de demande.

Les dix règles restent écrites à un seul endroit, `topo-en-clair` § « La forme de la section En clair ». [CORRIGÉ le 07/12/2026 : dix-huit règles depuis le commit `e26864274`, toutes dans cette même section de `topo-en-clair`, sous-section « Règles du plugin versées le 07/12/2026 » comprise] Ici, le contrôle avant d'envoyer, deux questions fermées :

1. La première ligne après la durée est-elle une ACTION faisable tout de suite ou, si rien n'attend la personne, ce qui vient de changer pour elle ? Non : la remonter, le contexte passe après.
2. En ne lisant que cette première ligne et la dernière avant le LEDGER et la JAUGE, la personne sait-elle quoi faire ensuite et ce qui vient de se passer ? Non : réécrire.

Trois comptages, sans jugement : au plus 5 éléments visibles par groupe (le reste attend son tour ; exception du 19/12/2026 : les sièges d'un council, 5 ou 10, se montrent tous, une ligne chacun, `llm-council` « Rendu ») ; plusieurs gestes = liste numérotée, un geste borné par ligne ; une durée s'écrit en unités (« environ 15 minutes »).

Composition avec les organes, inchangés : DURÉE en ligne 1, puis la forme, puis LEDGER s'il y a un item, puis JAUGE. Le récapitulatif C12 reste dû au-dessus de son seuil ; sous la forme, chacune de ses deux faces tient en 5 lignes au plus, et la prochaine action unique se place juste après lui. Le calibrage par profil reste maître du registre (un proche et un proche : encore plus court, zéro terme technique). Deux dérogations de la forme d'origine valent partout : avant une action destructrice, on confirme ; devant une vraie ambiguïté, une seule question.

Porteurs : la note de préférences (section Conduite, injectée à chaque session), ce corps (chargé au geste 0), `topo-en-clair` pour le détail, et les Instructions du compte (Paramètres > Votre Claude), dont le bloc à jour a été rendu à l'humain le 07/12/2026.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Pas de déclencheur oral propre** : la garde se charge au geste 0 comme partout. Une plainte orale sur la forme (« t'as pas mis la jauge », transcrit « la jauje » ; « le ledger », transcrit « le lèdjeur », « le léger ») se reconnaît comme un rapport de panne sur ses organes.
- **Ce que deviennent les organes à l'oral.** Aucun ne se LIT : ni la durée chiffrée en ligne 1, ni le récapitulatif FAIT/RESTE en liste, ni le ledger, ni la barre de jauge. Ils ne disparaissent pas, ils changent de véhicule : récapitulatif et ledger partent dans le fichier de synthèse côté machine (pavé ou bus), et la voix dit en une phrase « le récap et ce qui t'attend sont dans le topo ». La durée se dit en mots si elle compte (« deux minutes »), la jauge seulement si elle est en zone de bascule (« on approche de la limite, je prépare la suite »).
- **Interdits qui restent vrais à l'oral** : pas de salutation temporelle, pas de signature pour autrui, pas d'URL ni de chemin prononcé (on dit où, on ne lit pas l'adresse).
- **Pas d'autorisation** pour déposer les organes côté machine : c'est le véhicule normal en vocal, pas une option à proposer.
- **Le comptage ne mord pas tout seul en vocal** (aucun hook, `engine/garde_de_sortie.py` n'y tourne pas) : c'est ce corps qui le porte. Le compte se fait sur le dépôt machine (le fichier contient-il récapitulatif et ledger ?), pas sur la phrase parlée.
- **Limite de l'outil d'attente** : si le dépôt des organes dépend d'un ouvrier, il l'écrit lui-même ; jamais « j'attends puis je pose le ledger ».

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
