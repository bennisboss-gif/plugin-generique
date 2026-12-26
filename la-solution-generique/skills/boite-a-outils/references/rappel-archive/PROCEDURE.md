---
name: rappel-archive
portee: ouverte
description: >-
  Rappel dans l'archive conversationnelle (R2, tout chat+code) ET dans les TRANSCRIPTS de sessions
  locaux (~/.claude/projects, horizon LIVE), a REBOURS des timestamps, en 3 passes : recence ->
  mots-cles idf -> filet plein-texte. CRITERE = RECENCE ("la derniere version") :
  boucler jusqu'a ZERO nouveau resultat. Trier par RECENCE, JAMAIS par volume.
  S'AUTO-DECLENCHE AVANT TOUT PLAN des que la demande designe un existant ("comme la dernière
  fois", "on reprend", "la passe précédente"), quand rappeler un echange passe servirait (sujet déjà
  vu, "on en a déjà parlé", reprise, erreur déjà vue) ET sur toute question d'ETAT COURANT (qui
  porte quel chantier, qui travaille sur quoi). DECLENCHEURS EXPLICITES : "rappel", "cherche dans
  l'archive", "quand a-t-on parle de", "qu'est-ce que j'ai dit sur X", "la derniere version de X",
  "quelle session porte X". Jamais noye dans un copier-coller. Garde dure : pur LIRE.
---

# Rappel archive

> Déplacé de la description le 16/12/2026 (plafond de 1024 octets UTF-8, sonde `python engine/sonde_description_octets.py --seulement rappel-archive`) : « exhaustif SEULEMENT si la passe 3 conclut : lire p3_exhaustif ; un timeout n'est pas un résultat » ; « chaque corpus a son horizon, clore sur un hash » ; « lire le CONTEXTE d'une mention ».

Compétence-réflexe de RAPPEL sur la mémoire persistante parfaite. Jumelle-lectrice de **journal-de-bord** (qui CAPTURE chaque tour) : l'une écrit la mémoire, celle-ci la RETROUVE. La vérité cherchée vit dans l'**archive R2** (bucket `[bucket]`, préfixe `archive/`, index `archive/_INDEX.json`), pas dans l'outil de recherche de session.

## Lire avant de bâtir : la note n'est pas le passé (16/12/2026)

Ordre du 16/12/2026, 02:39 : « au lieu de me demander, aller chercher dans les conversations était évident normalement, donc rend générale la règle [...] corrige la cause de ce dysfonctionnement ». <!-- accents-ok : verbatim de l'humain -->

**La cause.** Une note mémoire dit OÙ regarder ; elle ne contient pas ce qui a été fait, trouvé, livré et jugé. La prendre pour le passé fait bâtir un plan sur un résumé, et lancer la lecture du passé en même temps que la construction revient au même : le plan est déjà écrit quand la lecture arrive. La lecture est donc un préalable BLOQUANT, jamais une étape parmi d'autres.

**Deux questions fermées, au premier tour et à chaque nouvelle demande, avant tout plan :**

- **Q1. La demande désigne-t-elle un existant ?** Un de ces signes suffit : « on reprend », « comme la dernière fois », « la passe précédente », un chantier, un livrable, un échange passé, une méthode ou un résultat cité sans être redit. NON : cette section ne s'applique pas.
- **Q2. Mes sources déjà lues disent-elles les QUATRE : ce qui a été FAIT, TROUVÉ, LIVRÉ, et JUGÉ par la personne ?** Comptent : la note, le handoff à jour du chantier, une phrase de reprise complète. Une case est remplie par un fait précis (une date commune à la note suffit) ; « aucun avis exprimé », lu dans une conversation, remplit JUGÉ. 4 sur 4 : avancer sans rien relire. 3 ou moins : lire d'abord, gestes ci-dessous.

**Q1 oui et Q2 non : ces gestes, EN SÉQUENCE.** Tant que le geste 4 n'est pas fait : aucun plan, aucune forme de livrable, aucune recherche externe, aucun ouvrier lancé, aucune question à la personne, et aucun de ces gestes lancé en parallèle de la lecture.

1. **Trouver les ids des conversations du sujet.** Id déjà connu : geste 2. Sinon `[noeud]:dernier_handoff("<slug>")`, puis selon l'âge :
   - moins de 10 jours : `[noeud]:sessions_view(all=true)`, filtré sur `chantier` et `focus` ;
   - tout âge, et toujours depuis Claude Code : `grep -n -B5 -A2 "Chantier(s) :.*\b<slug>\b" state/traces-sessions/<AAAA>/<AAAA-MM>.md` ; depuis Claude Chat Claude.ai, la même recherche par `LIVE_AGIR:run_powershell` (`Select-String -Context 5,2`) sur `[racine-locale]`.
   Le titre d'une trace porte la date et le rang : `PC-Chat__11-12-2026-09h13__#28` donne l'id `2026-12-11#28`. « TRACE NON EXPLOITABLE » dit que la session n'a laissé aucun fichier au dépôt, jamais que la conversation est vide ou perdue.
2. **Lire le verbatim, UNE conversation à la fois**, de la plus récente à la plus ancienne : `[noeud]:lire_transcript("forward/forward-<AAAA-MM-JJ>-chat-<n>.jsonl")` ; session Claude Code : la clé `[cle-archive]` rendue par `chercher_archive`. `truncated: true` : rappeler avec l'`offset` indiqué. Clé introuvable : noter l'id et son focus, passer à la précédente (le journal du drain, Passe 0, étape 4, dit si elle est perdue). **Arrêt : les quatre cases sont remplies**, ou cinq conversations lues sans rien de neuf.
3. **Ouvrir le livrable que ces conversations citent** (sur Claude Chat Claude.ai, `list_artifacts` avec le nom du chantier le rend aussi).
4. **Remplir les quatre cases**, une ligne chacune avec l'id de sa conversation. La case JUGÉ cite les mots de la personne. Puis seulement, le plan : il reprend ce qui a été jugé bon, laisse ce qui a été rejeté, et la demande du jour l'emporte sur l'ancienne partout où elle la contredit.

**Recherche expirée, vide, ou trace maigre : changer d'angle, jamais conclure.** Les angles, dans l'ordre : le handoff et les ids (geste 1), `chercher_archive` sans `deep` avec deux à quatre mots distinctifs (marque, ville, montant, nom propre), `list_artifacts` du chantier, les clés `forward/` du jour. Tous joués et une case encore vide dont le plan dépend : marqueur `[ARCHIVE-FIRST: ...]` avec les angles joués, et UNE question sur cette seule case ; en session sans humain, un signal au lieu de la question, et le reste avance.

**Hors de cette section** : une demande de niveau 1 (`regime-projet`) et un sujet neuf.

> **Cas d'école : [noeud], 16/12/2026.** l'humain, 02:34 : reprendre les recherches pour le futur nœud [noeud], budget 8 000 €, comme la dernière fois, « sauf si ce n'était pas du tout concluant ». La session lit la seule note `/areas/lm.md`, forme son plan, et lance `chercher_archive` en parallèle de gestes de construction. La note portait les anciens paliers et ne disait pas si la dernière fois avait conclu : Q2 valait non. l'humain arrête à 02:36 : « tu as lu les conversations correspondantes ? ». <!-- accents-ok : verbatim de l'humain -->
> La recherche profonde avait expiré à 230 s (dit par la session de Chat). Mesuré ensuite depuis Claude Code par l'ouvrier qui a écrit cette section : `chercher_archive` sans `deep` sur « SUPRIM Douai leboncoin RTX 5090 [noeud] » n'a rendu aucune conversation du 11/12 (cinq motifs non couverts), alors que la session de Chat dit y avoir retrouvé le passé ; les six conversations du 11/12 (`#8`, `#13`, `#20`, `#24`, `#28`, `#30`) étaient toutes nommées par `state/traces-sessions/2026/2026-12.md`, sous des traces « NON EXPLOITABLE », cinq se lisent en un appel par leur clé `forward/`, la dernière, `#30`, est introuvable. La `#28` porte le jugement qui manquait, au moins en partie : « fait beaucoup plus court et compact », « l'ordinateur que tu m'as montré sur leboncoin est parfait mais publié il y a 19 jours [...] trouve moi d'autres pépites comme ça ». <!-- accents-ok : verbatim de l'humain -->

Leçon : `lessons/2026-12-16-lire-avant-de-batir-la-note-n-est-pas-le-passe.md`. Sœurs : PORTE ZÉRO (`chef-de-l-operationnel`) garde ce qu'on écrit POUR un humain ; « Ce qui existe déjà » (`spawn-cli-autonome`) garde la mission d'un ouvrier ; ici, on garde mon propre premier plan.

## Passe 0 : retrouver une conversation Chat passée (gravure du 13/12/2026)

Avant toute passe de `chercher_archive`, dès qu'on cherche un échange Chat passé (« je retrouve pas la conversation », « on en avait parlé », une reprise sans id). Leçon `lessons/2026-12-12-une-conversation-chat-se-retrouve-par-son-id-pas-par-chercher-archive.md` ; promotion décidée le 27/08/2026, livrée le 13/12/2026.

1. `[noeud]:sessions_view(all=true)` : filtrer `focus` et `chantier` par un mot du sujet, trier par `last_seen` décroissant. C'est le à-rebours du Chat, sur 10 jours au plus, quel que soit `hours` (`JOURS_MAX` de `mcp-server/src/sessions.ts`, mesuré le 16/12/2026) ; au-delà, `state/traces-sessions/` (section « Lire avant de bâtir », geste 1).
2. `LIVE_AGIR:resoudre_conversation("<id>" ou "#N")` : rend titre, heure de Paris, label et clé `chat-conv/<id>.json`. Un `#N` nu peut viser deux jours : l'outil rend les deux candidats, retaper l'id exact.
3. Le verbatim se lit par `[noeud]:lire_transcript("forward/forward-<AAAA-MM-JJ>-chat-<n>.jsonl")`, clé déduite de l'id `<AAAA-MM-JJ>#<n>`. `lire_transcript` refuse les clés `chat-conv/` (préfixes bornés à `archive/`, `forward/`, `backfill/`).
4. Clé absente : le journal `[racine-locale]` sur [noeud] dit si la session a jamais poussé. Absente du journal = contenu perdu, et c'est une réponse.
5. Seulement ensuite `chercher_archive`, pour le Code et pour le Chat déjà ingéré sous `[cle-archive]`.
6. Retrouvée n'est pas attribuée : `who` du registre et « interlocuteur » des traces valent « l'humain » par défaut. Avant de servir à quelqu'un ce qui reste de la conversation, prouver son auteur : garde du PROPRIÉTAIRE, G29 de `huissier-de-livraison`.

Borne mesurée le 13/12/2026 : `chercher_archive`, scope `all`, 12 713 documents, n'a rendu aucune session Chat de décembre sur un sujet dont deux sessions Chat parlent mot pour mot. Sa récence ne rend que du Claude Code, ses touches Chat datent de juin et juillet 2026. Une absence là ne prouve rien sur l'existence d'une conversation Chat.

## Centre de gravité : le RÉFLEXE (pas le script)

Le script est le 20 % facile. Le piège mortel (vécu avec journal-de-bord : bâti, tourné 2 fois, abandonné faute de déclencheur) = un outil parfait jamais invoqué. La valeur est dans le DÉCLENCHEMENT au bon moment.

**S'AUTO-DÉCLENCHE (sans qu'on le demande) quand un rappel servirait :**
- un sujet revient et "on en a déjà parlé" (avant de re-raisonner à neuf),
- une REPRISE où le fil passé éclaire la suite (complète M1, ne le double pas),
- une ERREUR ou un blocage : "a-t-on déjà rencontré ça ?" (appelle l'auto-incident porté par `registre-de-chantier`, section « Template d'incident + auto-incident »),
- une décision où une délibération/gravure passée existe peut-être (appelle `moisson-de-council`, council),
- une affirmation sur le passé à corroborer (M2 : source vivante > mémoire).
- **une QUESTION sur un FAIT DE NOTRE HISTOIRE** (leçon 2026-07-10, trigger trop étroit rejoué) : « qu'a-t-on fait/décidé/utilisé », « quel CANAL/outil », « quand », **« qu'est-ce qui a CHANGÉ »**, FOUILLER l'archive MOI-MÊME (search.py, marche depuis le cloud) AVANT de théoriser ou de demander à l'humain. Jamais spéculer sur un fait écrit quelque part. (Le raté : « qu'est-ce qui a changé dans mon accès » n'a PAS déclenché la fouille → ce trigger le corrige.)
- **ARCHIVE-FIRST, les DEUX facettes (renforce G5 ; gate `archive_first_gate.py` ; ordre 24/07)** : la fouille à rebours protège contre DEUX fautes récurrentes. **(L1 ASK)** avant de DEMANDER à l'humain de me RE-fournir un fait/artefact de notre histoire, je le CHERCHE moi-même (ce skill) ; ne jamais lui faire refaire un travail que je peux faire seul. **(L2 REBUILD)** un artefact réputé exister dans le passé (installeur, étalon, GUI, asset, logo, SDI, doc de référence) se RETROUVE à rebours jusqu'à confiance HAUTE avant de le rebâtir OU de le redemander ; un pointeur « tête de lignée / pérennisé » est un indice DATÉ qui rate les évolutions postérieures, JAMAIS la vérité courante (ratage SDI-VLC ×3). **PROTOCOLE** : rayon croissant (96 h puis élargi) ; confiance HAUTE (dernière version datée corroborée) vs BASSE (introuvable/ambigu). **FALLBACK gradué si BASSE** : ne PAS re-générer depuis un pointeur périmé, ne PAS demander à froid ; nommer le meilleur candidat DATÉ, puis demander à l'humain le point PRÉCIS manquant EN DERNIER recours, PORTANT les reçus de fouille. Exception honnête : ce qui n'existe vraiment nulle part (tail d'un message tronqué à la saisie) se DIT, jamais s'invente. **MARQUEUR partagé skill↔gate** : `[ARCHIVE-FIRST: cherché <sources> à rebours <rayon>, confiance <HAUTE|BASSE>, donc <je livre X | je remonte à l'humain le point précis Y>]`. Le gate (Code) est l'organe d'enforcement ; ce skill porte le réflexe sur TOUTES surfaces (Chat inclus, où le hook n'atteint pas). Mémoire sœur : `remonter-a-rebours-avant-de-rebatir-du-passe`.

**DÉCLENCHEURS EXPLICITES** (phrase courte et dédiée, jamais noyés dans un copier-coller) :
`rappel` · `cherche dans l'archive` · `retrouve la conv` · `qu'est-ce que j'ai dit sur X` · `quand a-t-on parlé de` · `fouille mes conversations` · `qu'est-ce qui a changé` · `qu'a-t-on utilisé` · `quel canal/outil` · `la dernière version de X` · `quelle session porte X` · `comme la dernière fois` · `on reprend` · `la passe précédente`

**Garde anti-faux-positif** : si ces termes apparaissent au milieu d'un bloc collé (doc, code, message transféré), rester inerte. En cas de doute réel, une question d'une ligne.

**Garde PASSÉ vs FUTUR (collision schedule, trouvée au banc)** : "rappel" / "rappelle-moi" ne déclenche ICI que sur du PASSÉ à retrouver ("rappelle-moi ce qu'on a dit / quand on a parlé de..."). "Rappelle-moi DE FAIRE X à telle heure / demain" = une planification (compétence `schedule`), pas un rappel d'archive. Aiguiller sur le temps de l'objet : passé révolu → archive ; action future → schedule.

## Architecture VERROUILLÉE (l'humain, 2026-06-27, CRV + council passés : ne pas re-litiger)

- **Critère n°1 = à REBOURS des timestamps, TOUTES sources confondues** (claude-chat / claude-code / claude-design). Zéro cloisonnement par source : on balaie l'axe du temps, le plus récent d'abord.
- **3 passes** (les passes optimisent les TOKENS, la correction est garantie par la passe 3) :
  1. **RÉCENCE** : les 5 dernières du scope = point de DÉPART **optionnel**, jamais une autorité de classement. **Récence ≠ autorité** (gravé 2026-06-27) : court-circuitable (`--no-recency` / `recherche(no_recency=True)`) ; le classement vrai vient des passes 2 (idf) + 3 (plein-texte), indépendantes du rang temporel. Ne jamais traiter "le plus récent" comme faisant foi.
  2. **MOTS-CLÉS + LEXIQUE** : tokens de la requête élargis par le **lexique écosystème** (alias : essaim↔swarm↔byok, lignée↔patchnote, profils↔initiales...), scorés par **idf** (les termes ubiquitaires comme "claude"/"l'humain" s'auto-dévaluent, les termes rares discriminants s'auto-survalorisent). Élargir puis élaguer.
  3. **FILET PLEIN-TEXTE EXHAUSTIF** : fetch PARESSEUX des corps R2 (la source du plein texte, pas une copie pré-indexée), grep des termes. Terminaison par FINITUDE (corpus borné). Tombe automatiquement quand un mot discriminant tapé reste non couvert par la passe 2, ou sur `--deep`.
     **CORRECTION D'UNE SUR-PROMESSE (mesuré le 24/07, ne pas restaurer)** : ce filet a longtemps été décrit comme garantissant « toujours trouver ». C'est FAUX en pratique, et le moteur le dit lui-même : il rend `p3_exhaustif: false` avec la liste `p3_motifs_non_couverts` quand il n'a PAS couvert tous les termes discriminants, et l'appel `--deep` peut EXPIRER avant de conclure (120 s via MCP, abandon à 300 s d'inactivité, vécu deux fois). La garantie réelle est : « exhaustif **si** la passe 3 va au bout ». Toujours LIRE `p3_exhaustif` et `p3_motifs_non_couverts` avant de conclure quoi que ce soit ; un timeout se relance par le script direct en tâche de fond, il ne se convertit JAMAIS en « rien trouvé ».
     **Par surface (07/12/2026).** Sur Claude Code, la fouille profonde passe par le script local, sortie vers un fichier relu dans le même tour : `cd work/archive-conversationnelle && python search.py "<requête>" --deep --json > <fichier>`, puis LIRE ce fichier ; une session `claude -p` tue tout arrière-plan à la sortie du tour, donc jamais « je relirai plus tard ». `chercher_archive` avec `deep=true` (MCP) reste la voie de Claude Chat Claude.ai, avec le risque connu d'expiration à 300 s. Sources : `lessons/2026-07-24-recence-exige-une-recherche-epuisee.md`, point 3 ; `lessons/2026-09-23-un-reste-de-focus-se-verifie-contre-la-suite-avant-d-ouvrir-un-chantier.md`, l. 28 ; `skills/parallelisation-write-scope/SKILL.md`, clause [AVANT-PLAN].
- **Scope IDENTITÉ** : défaut = la personne courante (ses convs + celles à attribution incertaine, règle "incertain → plus permissif" car ça pourrait être elle) ; on inclut une autre personne si le rapport au besoin l'exige (`--scope <INIT>` ou `--scope all`).
- **Coût tokens NON négocié** : on ne plafonne jamais l'exhaustivité quand elle est demandée.

## Axe VOCABULAIRE : un terme que l'humain vient de dire est une ADRESSE du canon (gravure 2026-08-03)

Moitié compétence de la gravure `un-terme-que-l'humain-vient-de-dire-est-une-adresse-du-canon` ; leçon
jumelle `lessons/2026-08-03-une-question-a-l'humain-est-un-livrable.md`. Organe d'enforcement = branche
**L4, classe VOCABULAIRE**, de `archive_first_gate.py` (regex `L4_VOCABULAIRE` + `L4_ALT_VOCAB`,
acquittement `_codes_canoniques`).

**Le trou que ça bouche, et il était de CHAÎNAGE INTERNE, pas de doctrine.** Cette compétence portait
déjà la réponse dans son propre corps (le registre des surfaces, section « Convention v3 » ci-dessous),
pendant que son paragraphe lexique (passe 2) ne savait qu'**ÉLARGIR** une requête par synonymes et
jamais **RÉSOUDRE** un pointeur canonique. Deux organes voisins dans le même fichier, jamais reliés.

**[noeud] RÈGLE.** Certains mots ne sont pas des mots : ce sont des **pointeurs vers un registre FINI**.
`surface`, `Claude Code`, `nœud`, `l'étalon`, `le canon`, `la référence`, `v4`, `le gabarit`, un sigle,
une nomenclature. Devant l'un d'eux, dans cet ordre :

1. **RÉSOUDRE avant de décider.** Ouvrir le registre et lire l'entrée. Pour les surfaces :
   `doctrine/carte-machines-surfaces.md` §2, jamais une copie locale, **y compris pas celle de ce
   fichier** (elle a été périmée 22 jours, voir l'encadré de réparation).
2. **NOMMER le chemin résolu dans la réponse.** Sortie obligatoire, pas une politesse : c'est le seul
   reçu vérifiable. Une résolution qu'on ne cite pas est indiscernable d'une devinette.
3. **Si l'ambiguïté persiste, demander reste LÉGITIME**, mais la question porte alors les **libellés
   canoniques** du registre (`CCh`, `[noeud]`, `CC-web`…), jamais une paraphrase et jamais un
   « tu veux dire quoi ? » nu. Le détail de cette forme vit dans `droit-au-but`.

**LE TELL, contrôlable sur la SORTIE seule.** Une question rendue à l'humain qui énumère ses options en
**prose paraphrasée** alors qu'un registre fini existe. Si je décris les options au lieu de les
**nommer**, c'est que je ne les ai pas lues. Cas fondateur du 03/08 : « quelles applications ont le
droit de porter un fil, entre Claude Code CLI sur [noeud], Claude Code CLI sur [noeud], le Chat claude.ai depuis
ton téléphone, et Claude Code cloud-web ». Cette question **portait** ses options, et c'est ce qui rend
le cas instructif : le défaut n'était pas d'avoir demandé, c'était d'avoir paraphrasé
`[noeud] / [noeud] / CCh / CC-web` sans jamais ouvrir le registre qui les nomme.

**Pourquoi ça vaut au-delà des surfaces.** Même mécanisme que le ratage du 02/08 où « l'étalon v4 »
désignait deux artefacts différents : le piège n'est pas l'ambiguïté, c'est **le candidat trouvé trop
vite**, parce qu'une correspondance par nom ARRÊTE la recherche. C'est ARCHIVE-FIRST appliqué au
VOCABULAIRE.

**PER-SURFACE.** Côté Code/CLI le véhicule est le gate (branche L4 classe VOCABULAIRE) plus ce corps.
Côté Chat il n'y a ni hook ni gate : le véhicule est **ce même corps, servi par le plugin
`la-solution-chat`**, régénéré depuis `delivered/` par `engine/gen_skills.py` [CORRIGÉ le 07/12/2026 : le canon est `skills/`, `delivered/` en est le miroir que `engine/gen_skills.py` régénère depuis `skills/`, source unique ; en-tête de `engine/gen_skills.py`, l. 4]. Sans la régénération, la
moitié Chat de cette gravure n'existe pas.

## Axe SITUATION : deux tells qui ne regardent PAS le sujet (gravure 2026-08-03)

Les déclencheurs des sections précédentes jugent **ce dont on parle**. Ces deux-ci jugent **d'où vient
ce qu'on lit**, et c'est justement pourquoi ils attrapent des cas que le sujet ne signale jamais : un
brief peut porter une affirmation périmée sur n'importe quel thème.

**TELL 1 - le diagnostic vient d'un TIERS.** Dès qu'un constat m'arrive rédigé par quelqu'un d'autre
(brief de lancement, ordre relayé, rapport d'une autre session, ticket, message de bus), il a été
établi à une DATE, et l'écart entre cette date et ma lecture est du temps pendant lequel le canon a
pu bouger. **Geste prescrit, avant la première ligne du correctif** : `git fetch origin`, puis
`git log origin/main -- <le fichier concerné>`. Le piège n'est pas qu'un tiers se trompe - il a
généralement raison au moment où il écrit. Le piège est que son constat garde l'apparence du présent.

> **Mesure fondatrice (03/08).** Le brief du fil `arsenal-competences` affirmait, sonde à l'appui, que
> `C:\LiteLLM` n'existait pas et donc « ni le runner, ni les transcripts ». Exact le 26/07. Mais les
> deux artefacts avaient été archivés au dépôt entre-temps (`archives/pj/2026-06-25-essaim_run_v4.py`).
> Ce qui manquait n'était pas l'artefact, c'était son hébergement - et le brief, lui, disait « perdu ».

**TELL 2 - un FUTUR À [noeud] PREMIÈRE PERSONNE dans un document.** « Action : archiver X », « à
réconcilier », « je poserai », « reste à faire », « tant que non fait ». Ce n'est pas une description
d'état : c'est une **promesse datée**, écrite par quelqu'un qui ne savait pas quand elle serait lue.
Entre son écriture et ma lecture, elle a pu être tenue - et **rien ne revient corriger la phrase quand
elle l'est**, parce que celui qui fait le travail n'est presque jamais celui qui avait écrit la
promesse. Un document dit donc « pas fait » indéfiniment après que ce soit fait. Même geste prescrit :
l'historique du fichier concerné, pas la phrase qui le décrit.

> **Mesure fondatrice (03/08).** `essaim-multi-modeles` portait « Action : archiver le transcript au
> repo (archives/pj/) + R2, pointer ici. **Tant que non fait**, le résumé est un INDEX d'un intégral
> hors-repo ». Le transcript était archivé à cet emplacement exact. La dette était soldée, le texte
> l'annonçait encore ouverte, et personne ne pouvait le savoir en lisant le document.

**LE CAS DU CORRECTIF (greffe du 12/12/2026, signal SIG-2026-08-01T002500Z-rappel-archive-declencheur-correctif).** Un correctif ne sent ni le « fait de notre histoire » ni l'« artefact réputé déjà exister » : il a l'air de travail neuf, et c'est là que les deux tells servent le plus. Ils valent donc aussi quand le diagnostic d'un tiers (pair, nœud, collègue, autre session) me pousse à réparer : celui qui diagnostique répare souvent déjà. Et le futur à la première personne prend ici la forme « je durcis », « je pousse », « dans la foulée », « je livre ça après » : une promesse datée, peut-être tenue avant que je la lise. **Geste, avant la première ligne du correctif** : `git fetch`, puis `git log origin/main -- <fichier>`, puis chercher un banc au nom du symptôme (`git grep -l <symptôme> -- engine/ '*banc*'`). Un appel d'outil contre une passe entière de réécriture.

> **Mesure fondatrice (31/07-01/08/2026, pont AGIR de [noeud]).** Le message de diagnostic d'une autre session sur le bus disait « Je durcis `server.py` au dépôt dans la foulée ». Je l'ai lu, puis j'ai conçu, écrit, validé et déployé mon propre correctif ; le leur était sur `origin/main` depuis environ trois heures (commit `5898ad85`), avec un banc à cinq polarités qui testait l'ORDRE des gestes, mieux mesuré que le mien. Coût : un cycle complet de patch, pont à terre.

**CE QUE CES DEUX TELLS ONT EN COMMUN, et pourquoi ils vont ensemble.** Dans les deux cas, le
document est **cohérent, sincère et faux** - il n'y a aucune contradiction interne à repérer, aucune
formulation suspecte, rien qui accroche l'œil. La seule chose qui trahit, c'est la **distance
temporelle entre l'écriture et la lecture**, et elle n'est jamais visible dans le texte. D'où la
règle : ce n'est pas le contenu qui déclenche la fouille, c'est la PROVENANCE et le TEMPS DU VERBE.

**NE PAS SURCORRIGER.** Le geste prescrit est une lecture d'historique, il coûte quelques secondes ;
il ne s'agit pas de re-sonder l'univers avant chaque phrase. On le déclenche sur le fichier ou
l'artefact NOMMÉ par le constat, pas sur le dépôt entier.

## Critère = RÉCENCE : la règle d'ARRÊT (gravure 2026-07-24, ordre)

Moitié compétence de la paire G7 SCEAU ; leçon jumelle `lessons/2026-07-24-recence-exige-une-recherche-epuisee.md`, mémoire `exhauster-la-recherche-avant-de-conclure-le-plus-recent`. Organe d'enforcement = branche **L3** de `archive_first_gate.py`.

**Ne pas confondre avec « récence ≠ autorité » (passe 1 ci-dessus).** Cette règle-là interdit de laisser le rang temporel faire le CLASSEMENT. Ici c'est le cas inverse : la récence **EST la question posée** (« la dernière version », « le plus récent », « la tête de lignée »). Et alors l'élément cherché est, par construction, **celui qu'une recherche qui s'arrête tôt a le plus de chances de rater**, dernier arrivé, donc le moins indexé, le moins cité, le moins lié.

**Condition d'arrêt : ZÉRO NOUVEAU RÉSULTAT, jamais premier-hit.** Un résultat récent ne prouve pas qu'il n'y a rien après lui.

1. **Cadrer les corpus et leurs HORIZONS avant de chercher.** Disque (mtime desc), archive R2, worktrees, Bureau, sessions vives. Chaque corpus a sa propre date de fraîcheur maximale : l'archive R2 est reconstruite à 04h30, donc elle ne sait RIEN des heures qui suivent. Un corpus dont l'horizon est antérieur au fait cherché est structurellement incapable de répondre : l'écarter, ne pas le creuser (24/07 : archive arrêtée à 01h44 pour un fait de 17h-20h).
2. **Boucler par corpus, mots-clés ÉLARGIS** (synonymes, angles, lexique écosystème), à rebours des timestamps, jusqu'à ce qu'un tour de plus ne rende aucun résultat nouveau.
3. **Lire le drapeau de couverture, pas seulement les touches** : `p3_exhaustif` / `p3_motifs_non_couverts`. Des résultats rendus avec des motifs non couverts = recherche INACHEVÉE. Depuis le 25/07 ces deux champs sont imprimés **aussi par le rendu humain** de `search.py`, dans les mêmes termes que le rendu `--json` : changer de mode de sortie ne fait plus disparaître l'aveu.
4. **Un timeout n'est pas un résultat** : relancer `python search.py "<requête>" --deep` depuis `work/archive-conversationnelle/`, sortie vers un fichier (`> <fichier>`) puis LIRE ce fichier dans le même tour ; en tâche de fond seulement hors session `claude -p`, qui tue tout arrière-plan à la sortie du tour (passe 3 ci-dessus, « Par surface ») ; jamais convertir l'expiration en « rien trouvé ».
5. **Clore sur une preuve d'IDENTITÉ, pas sur un mtime ni sur l'œil** : hash de contenu (sha256) entre le candidat retenu et ce qui est réellement embarqué/livré. Deux fichiers de dates différentes peuvent porter le même contenu, et deux fichiers de même nom des contenus différents.
6. **Énoncer ce qui a été cherché ET ce qui reste non couvert.** Confiance basse malgré tout : marqueur `[ARCHIVE-FIRST: ...]` avec les reçus, meilleur candidat DATÉ nommé, et rien re-généré sur un pointeur périmé.

**Garde héritée du gate** : la clé d'échappement mécanique d'`archive_first_gate.py` prouve qu'une fouille a EU LIEU, pas qu'elle a CONCLU. Sur un verdict de récence, un appel d'outil ne vaut pas acquittement.

**Le tour de CONFIRMATION compte comme le tour de la fouille (25/07).** L'aveu d'inachevement tombe souvent au tour N (« la passe n'a pas tout couvert ») et le verdict sort au tour N+1 (« oui, c'est bien la plus récente »), croire que le tour suivant repart d'une page blanche est exactement le trou par lequel le ratage passe. Côté Code, le gate remonte désormais 2 tours révolus pour la PREUVE (et purge un aveu qu'une passe épuisée plus récente a soldé). **Côté Chat, où aucun gate ne se charge, c'est cette règle qui mord : tant que je n'ai pas rejoué une fouille QUI CONCLUT, un « oui, confirmé » ne vaut pas plus que le « je ne sais pas encore » du tour d'avant.** Un verdict ne se confirme pas par répétition.

## Le CORPUS LOCAL des transcripts de sessions (greffé 2026-07-25, council + skill-check)

Branche de la racine « cadrer les corpus et leurs HORIZONS » ci-dessus : voici le **deuxième corpus**, longtemps impensé. Moitié-compétence de la paire G7 dont la moitié-leçon est `trier-par-volume-fait-passer-le-perime-pour-le-courant` (mémoire) et `lessons/2026-07-25-corpus-transcripts-tri-par-recence.md`.

**Ce qu'il est.** `~/.claude/projects/<projet>/<session-uuid>.jsonl`, un fichier par session, le verbatim brut de chaque tour. Mesuré le 25/07/2026 : **2 529 fichiers, 972,8 Mo**. Il n'est PAS l'archive R2 et ne s'y substitue pas.

**Les deux corpus répondent à DEUX QUESTIONS DIFFÉRENTES** (c'est le cœur, pas un détail d'implémentation) :
- **archive R2** → l'**HISTOIRE** : « qu'a-t-on dit / décidé / utilisé », un fait révolu, indexé, scopé par identité. Horizon = la dernière ré-ingestion (reconstruction quotidienne 04h30) : elle ne sait **rien** des heures qui suivent.
- **transcripts locaux** → l'**ÉTAT COURANT** : « qui porte quel chantier », « quelle session travaille sur X », « est-ce que quelqu'un a déjà pris ce sujet ». Horizon = **LIVE, à la seconde** ; un fichier écrit il y a 2 minutes prouve une session vivante. C'est le seul corpus capable de répondre à une question de MAINTENANT.

Poser une question d'état courant à l'archive R2 est structurellement voué à l'échec, et inversement. Choisir le corpus par la QUESTION, jamais par habitude.

**LE PIÈGE, mesuré, qui a produit une fausse affirmation le 25/07 : TRIER PAR VOLUME.**
Le réflexe « le plus gros fichier est le plus représentatif » est faux et il est *activement trompeur*. Mesure du 25/07 sur le corpus réel : **recouvrement 0/5 entre le top-5 par volume et le top-5 par récence** ; le plus gros fichier datait de 4 jours quand 4 sessions écrivaient dans la minute. Raison mécanique : **une session qui REPREND un contexte en hérite, donc elle en parle peu**, elle est légère *parce qu'*elle est à jour. Le volume mesure l'ancienneté du bavardage, jamais l'actualité.
- **Tri PRESCRIT** : `mtime` décroissant. Jamais `-S`, jamais « le plus gros », jamais « le plus fourni ».
- Le fait fautif produit ce jour-là : « aucune session ne prend ce sujet », alors que 4 y avaient touché le jour même, dont une 25 minutes plus tôt.

**Lire le CONTEXTE d'une mention, jamais le seul hit.** Une session peut **citer** un sujet sans le **porter** (elle le mentionne en passant, l'écarte, ou cite le catalogue de skills injecté en boilerplate). Un `grep` qui compte les occurrences fabrique un classement faux. Ouvrir la mention, lire autour, et distinguer *porte* / *cite* / *boilerplate*.

**CROISER registre et transcripts, jamais l'un seul** (garde issue du 10ᵉ homme). Le registre de sessions dit l'**intention déclarée** ; les transcripts disent l'**acte**. Un registre déclaratif ne prouve pas l'absence d'activité (mémoire sœur `registre-declaratif-ne-prouve-pas-l-absence-d-activite`) et un transcript seul ne dit pas ce que la session *croit* faire. Les deux, systématiquement.

**GARDE G10, dure, ce corpus est une surface à SECRETS.** Les transcripts portent des sorties d'outil *tainted*, des tails de log et des valeurs qui ont transité. Chercher dedans ne relève JAMAIS une valeur de secret : on rend le **fait** (« la session #22 a touché au coffre »), jamais la ligne brute. Ne jamais recopier un extrait de transcript sans l'avoir lu pour ce risque, un secret réémis entre au transcript courant pour toujours.

**Horodatage : le `mtime` local est fiable, celui d'un AUTRE nœud ne l'est pas.** Un transcript rapatrié d'un autre nœud vaut ce que vaut la pendule de ce nœud (mémoire `horodatage-d-un-autre-noeud-vaut-ce-que-vaut-sa-pendule` : +9 h d'écart mesuré). Sonder la pendule avant de faire parler un nœud distant, et tamponner à la COLLECTE.

## Comment l'exécuter (le moteur)

Script = `work/archive-conversationnelle/search.py` (stdlib pur, lit R2 en SigV4, SSL non-vérifié cause Avast). À lancer depuis son dossier.

```
python search.py "ma requête"                 # 3 passes, scope soi (BB par défaut), passe 3 auto si besoin
python search.py "ma requête" --deep          # force le filet plein-texte exhaustif
python search.py "ma requête" --scope all     # toutes identités
python search.py "ma requête" --scope AaB     # une personne précise (initiales table-identite-equipe)
python search.py "ma requête" --json          # sortie machine (pour consommation par une autre compétence)
python search.py --recent 5                   # passe 1 seule
python search.py --build-lexicon              # régénère lexique.json (seed curé + termes corpus)
python search.py --self-test                  # batterie de fumée
python search.py "ma requête" --no-recency    # court-circuite P1-récence (récence ≠ autorité)
```

**Pour le corpus LOCAL des transcripts** (section dédiée ci-dessus), le moteur est le tri par `mtime`, pas `search.py`. Le geste minimal, à recopier tel quel plutôt qu'à réinventer :

```bash
# les N sessions RÉELLEMENT actives (jamais un tri par taille)
python -c "import os,glob,time; fs=glob.glob(os.path.expanduser('~/.claude/projects')+'/**/*.jsonl',recursive=True); [print(time.strftime('%d/%m %H:%M',time.localtime(os.path.getmtime(f))), os.path.basename(f)) for f in sorted(fs,key=lambda f:-os.path.getmtime(f))[:15]]"
```

Puis, sur un sujet donné : `grep -l` pour localiser, **et ouvrir chaque hit** pour trancher *porte* / *cite* / *boilerplate*, le compte d'occurrences seul ment.

**Appelable par d'autres compétences** (la primitive a des dents au-delà de l'invocation humaine) :
```python
from search import recherche
res = recherche("essaim president", me="BB", scope="soi", deep=False)   # -> dict {p1_recence, p2_motscles, p3_pleintexte, ...}
```
- `capteur-de-contexte` : sur un sujet neuf, "a-t-on déjà ce contexte ?" avant de re-collecter.
- l'auto-incident (porté par `registre-de-chantier`, section « Template d'incident + auto-incident ») : sur une erreur, "déjà rencontrée ?".
- `moisson-de-council` : retrouver une délibération/gravure antérieure.

## Garde dure (architecture 2 serveurs MCP)

La recherche est du **PUR LIRE**. Elle vit côté LECTURE (script local aujourd'hui, Worker MCP de lecture demain). **Ne JAMAIS fusionner** le plan de LECTURE (archive publique) avec le serveur d'ACTION local. Deux portes du même plan LIRE n'est pas une fusion ; mélanger LIRE et AGIR en est une, interdite.

## Honnêteté (garde CRV héritée)

- La passe 2 sur les `keywords` de l'index porte du bruit résiduel (top-fréquence) ; l'idf le neutralise en grande partie, et la passe 3 (plein-texte) rattrape la recall. Ne pas conclure "rien trouvé" sur la seule passe 2 : relancer `--deep`.
- Le corps des sessions code contient le catalogue de skills injecté (boilerplate) : un terme peut matcher là sans être une vraie DISCUSSION. Lire le contexte du snippet.
- 47 entrées sans date ISO (méta + sous-agents) coulent en bas du tri à rebours, par construction.
- **Fraîcheur de l'index (garde dure)** : la passe 1 donne les 5 dernières **INDEXÉES**, pas vécues. L'index `archive/_INDEX.json` est un cache rafraîchi à la ré-ingestion ; les conversations des dernières heures (captées par le hook forward) n'y sont pas tant que l'index n'est pas régénéré. Pour un rappel récent critique, rafraîchir l'index d'abord (ré-ingestion / refresh) ou le dire. Compose avec fraicheur-multi-source.

## Je réponds au PASSÉ, qui est UNE source sur TROIS (28/07/26, ordre)

l'humain place la vérité « à 98 % dans le passé, ou les données présentes disponibles sur toute
l'architecture ». Cette compétence tient le premier terme ; elle doit NOMMER les deux autres,
sinon une question factuelle qu'aucune fouille ne peut trancher finit chez l'humain par défaut.

| source | la question qu'elle répond | l'organe |
|---|---|---|
| le **PASSÉ** | « en a-t-on déjà parlé, qu'a-t-on décidé ? » | **ici** (`chercher_archive`, `lire_transcript`, `search.py`) |
| l'**ARCHITECTURE** | « le code qui tourne a-t-il déjà tranché ? » | lire le code servi, `le-code-qui-tourne-a-deja-tranche-le-fork` |
| le **PRÉSENT** | « puis-je le MESURER maintenant ? » | la sonde live, `vigie` (portée réelle = toute la flotte par le pont) |

Deux conséquences opératoires, dans les deux sens :

- **Ne pas fouiller ce qui se mesure.** Un fait de l'état COURANT (matériel d'un nœud, service
  vivant ou mort, version installée, joignabilité) se sonde en secondes ; le chercher dans
  l'archive rend au mieux un indice DATÉ, et un indice daté rate toutes les évolutions
  postérieures. La fouille répond à « qu'a-t-on dit », jamais à « qu'est-ce qui EST ».
- **Ne pas mesurer ce qui a déjà été appris.** Symétrique : le 28/07, l'archive portait déjà
  `LlamaCpp[noeud] MANUAL` et « 30B OOM en GPU sous affichage actif », donc le GPU en question avait
  déjà été instruit, monté en Vulkan, et avait déjà débordé. Une sonde neuve aurait redécouvert
  la moitié de ce que trois passes d'archive donnaient gratuitement.

Le défaut à tuer n'est ni l'une ni l'autre : c'est d'inscrire la question au ledger sans avoir
épuisé les trois. Cf. `droit-au-but` G5-bis et
`lessons/2026-07-28-un-fork-de-fait-n-appartient-a-personne.md`.

## Composition (ne pas doubler)

- **journal-de-bord** = capture (écrit l'archive). Ici = lecture (la rappelle). Jumelles.
- **bascule-reprise** = restaure un PORTEUR connu (action de restauration d'un artefact identifié). Ici = DÉCOUVERTE de où/quand un sujet a été abordé. Verbes distincts.
- **coffre-a-pieces** = résout l'ADRESSE d'une pièce jointe binaire (nom/contenu → entrée d'index → octets). Ici = DÉCOUVRE la mention (« le fichier dont je te parlais ») ; le coffre RÉSOUT l'adresse et `bascule-reprise` restaure. Chaîne à trois maillons, zéro doublon.
- **memoire-gouvernance** = gère les notes mémoire slim. Ici = l'archive verbatim exhaustive.
- **M1 "Retrouver le fil" natif** = DÉPRÉCIÉ par doctrine : chercher dans l'archive R2, pas l'outil MCP de session.
- **Deux "LATEST" distincts** (gravé 2026-06-27, ne pas confondre) : le pointeur `handoffs/<C>/_LATEST.json` = CONTRAT de reprise par chantier, on le GARDE ; la primauté-récence dans la recherche = DÉPRÉCIÉE (P1 court-circuitable via `--no-recency`, récence ≠ autorité). Origine : chantier memoire-omnisciente (B6).
- **fraicheur-multi-source** : un résultat d'archive est un instantané daté ; si l'info a pu changer depuis, re-vérifier le vivant.

## Convention v3 : surface d'app dans les noms + l'index (2026-07-11, CRV CT boosté wf_653e7efc)

Ordre 11/07 (« préfixe d'app, omniscience mobile »). Les objets `archive/` suivent désormais :
`archive/<source>/<SURFACE>__<INIT>__<DD-MM-YYYY-HHh-MMm-SSs>__<slug>__<id8>.<ext>`.

- **SURFACE** = code compact du lieu d'exécution. **Le registre canonique est `doctrine/carte-machines-surfaces.md` §2 « Codes compacts de surface », et lui seul fait autorité**. Ce qui suit est un rappel de commodité, à re-lire à la source avant toute décision (la ligne ci-dessous a porté une nomenclature périmée du 12/07 au 03/08 : voir l'encadré). CCh = Chat claude.ai · **`CC-<nœud>` = Claude Code DESKTOP** sur [noeud]/[noeud]/[noeud]/[noeud] · **`CCLI-<nœud>` = Claude Code CLI** sur [noeud]/[noeud]/[noeud]/[noeud]/[noeud] · CC-web = cloud-web · CC-ci = CI GitHub Actions · CDX = CODEX · CC-x = lieu inconnu (`CC` nu est INTERDIT : préfixe lexical ambigu de tous les `CC-*`). `_INDEX.json` embarque la légende (`surfaces`) : la RESTITUTION affiche titre en clair + code (TITRE AVANT SIGLE), jamais le code nu, search.py le fait déjà (légende en tête + `[code·init]` par ligne).
  > **RÉPARATION DU 03/08, et pourquoi elle compte.** Cette ligne disait `CC-[noeud]/[noeud]/[noeud]/[noeud] = Claude Code sur le nœud` et ne portait **aucun `CCLI-*`** : c'était un instantané d'**avant** l'ordre du 12/07, qui « ROUVRE et REMPLACE la décision *pas de code CC-cli* » et pose que depuis cette date `CC-*` = desktop et `CCLI-*` = CLI. Elle a donc survécu 22 jours à sa propre péremption. Se brancher dessus en l'état aurait installé comme autorité de résolution du vocabulaire une copie à qui manquait **précisément** la distinction CLI vs desktop dont l'absence a causé la faute qu'on grave ici. **Une copie locale d'un registre est un indice daté, jamais la vérité courante**, d'où le renvoi au chemin canonique en tête de puce. Borne d'époque conservée : un objet `CC-[noeud]` antérieur au 12/07 était de facto une session CLI, il n'a **pas** été retagué.
- **Champs d'index nouveaux** : `surface`, `surface_prov`, `init_prov` (pin-env | derived-cwd-v1 | retro-bulk-2026-07-11 | attribution | default) = distinguer le SU du DEVINÉ. Une étiquette `retro-bulk-*` est une dérivation de masse datée, pas un fait vérifié.
- **Filtrer par surface** : les entrées portent `surface` → tout consommateur peut trier/filtrer (option CLI dédiée = suivi).
- **LIMITE connue (gravée, pas un oubli)** : les SOUS-AGENTS des sessions cloud-web/CI ne sont PAS promus en `archive/` (leur verbatim exhaustif vit sous `forward/sub/` seulement). Les sous-agents des nœuds à disque ([noeud]…) sont archivés par l'ingest local. Fermer ce trou = suivi du chantier archive-conversationnelle.
- Anciens noms (Gen A `<init>__…`, Gen B `<date>__…`) : renommés v3 le 11/07 (carte de renommage `archive/_retrofit-v3-map.json`, anciennes clés en grâce jusqu'à la purge différée). L'index ne référence QUE les clés v3.

<!-- greffe-moisson-client-2026-08-08 -->

## Le PÉRIMÈTRE de la sonde fabrique l'absence

_Greffe du 08/08/2026, leçon « le périmètre de la sonde fabrique l'absence » (moisson client ; fichier `lessons/2026-08-08-le-perimetre-de-la-sonde-fabrique-l-absence.md`, commit `ef4afb073`, sur la branche `origin/chantier/moisson-2026-08-08-client`, jamais fusionnée dans main ; cas voisin : `lessons/2026-08-07-sonde-en-profil-system-fabrique-une-fausse-absence.md`)._
_Élargit du CORPUS au PÉRIMÈTRE la garde qui portait déjà « p3_exhaustif false n'est pas une absence »._

Une absence n'est établie que si le **périmètre** de la sonde est prouvé. Le nommer AVANT
de conclure, et se méfier **en priorité des filtres que j'ai écrits moi-même**.

Trois fausses absences dans une seule session, même classe : sonde lancée sous le compte
machine qui ne voit pas le profil utilisateur ; recherche dans un dossier de travail au lieu
du dépôt canonique ; filtre exigeant un mot dans le TITRE alors que la ressource existait.

Corollaire pour une recherche de LIVRABLE : le périmètre inclut les **dossiers de travail non
versionnés**, pas seulement le dépôt et le stockage objet. Un fichier qui ne vit ni dans l'un
ni dans l'autre n'est pas perdu, il est ailleurs.

## Garde inter-espaces (ordre 08/08/2026)

Quand la surface est un PROJET claude.ai, `conversation_search` et `recent_chats` sont
SILENCIEUSEMENT bornés au projet courant. Ils rendent vide, jamais « hors périmètre ». Une absence
rendue par ces deux outils dans un projet n'est donc PAS une preuve d'absence : c'est un angle mort.

GESTE 1 - suis-je dans un projet ? OUI → les outils plateforme sont déclassés au rang d'indice.
GESTE 2 - le corpus qui fait autorité est l'archive : `chercher_archive` scope='all' (couvre
  `[cle-archive]` hors projet, `[cle-archive]` tous projets,
  `[cle-archive]`), plus `dernier_forward` surface='chat' pour le vivant non encore assemblé.
GESTE 3 - lire `p3_exhaustif`. Si `false`, ou si `p3_motifs_non_couverts` contient un motif de ma
  requête : le filet n'a PAS couvert le terme. Relancer la passe profonde : sur Claude Chat Claude.ai, `deep=true` (risque d'expiration à 300 s) ; sur Claude Code, `python work/archive-conversationnelle/search.py "<requête>" --deep` vers un fichier relu dans le tour (passe 3, « Par surface »). Un timeout ou une erreur d'outil
  n'est pas un résultat : réessayer, puis se rabattre sur le grep du repo et des transcripts locaux.
GESTE 4 - si l'archive ne rend rien et que la donnée existe dans le monde (SIRET, statut d'entreprise,
  version d'un produit) : chercher SUR LE WEB avant de la déclarer manquante.
GESTE 5 - ne jamais écrire « je n'ai pas X », « envoie-moi X », « il me manque X » sans rendre le compte
  des sondes passées. Test binaire : la réponse contient une de ces formules ? Alors les gestes 2 à 4
  ont-ils tourné dans ce tour ? Non → ne pas répondre, sonder.

Même borne côté mémoire : chaque projet a son espace mémoire séparé. Ce qui a été gravé dans un projet
n'est visible ni depuis un autre projet, ni depuis un chat hors projet. Seule l'archive traverse.

**Hiérarchie, clause générale (toute surface, projet claude.ai ou non ; ordre du 10/08/2026).** Archives La Solution d'abord, TOUJOURS (`chercher_archive`, `lire_transcript`, ce corps, `search.py`) ; `conversation_search` et `recent_chats` de claude.ai en tout dernier recours, et alors croiser le listing par date et la recherche par sujet. Sources : `CLAUDE.md` du dépôt, section « Organes 10/08/2026 », ORDRE DE CONSULTATION ; `skills/fraicheur-multi-source/SKILL.md`, GARDE ANTI-RÉCURSION de la clause « carte avant le terrain ».

## Moisson du 15/08/2026

**La preuve la plus proche est dans MA PROPRE TRACE.** Avant d'ouvrir l'archive ou de
sonder le monde, relire ce que cette session a déjà produit : la sortie d'un outil, un
diff, un compte déjà rendu, un message déjà reçu. C'est la source la moins chère, la
plus fraîche, et la seule dont je sais exactement comment elle a été obtenue. Aller
chercher ailleurs une mesure que je détiens déjà est un coût pur, et cela introduit
une seconde autorité sur un fait qui n'en avait qu'une.

Cette règle ne remplace pas le rappel dans l'archive : elle en fixe l'ORDRE. Trace
courante d'abord, archive ensuite, monde en dernier.

## Trou d'archive : résoudre, à défaut signaler, jamais taire (gravure de conduite, ordre du 26/09/2026)

Cinquième signalement de l'humain : l'archive Chat était figée depuis le 11/08 et rien ne l'a dit pendant six
semaines. Ordre : « le moindre trou, la moindre anomalie, tu fais tout pour la résoudre, à défaut tu me le
signales », sur son compte comme sur celui de [societe].

**Sur toute surface (Chat compris, où il n'y a ni hook ni tâche) :** dès que je constate, même en passant, qu'une
conversation, une session, un compte ou une période manque à l'archive (recherche qui ne trouve rien de récent,
index plus vieux que quelques jours, export à moitié descendu, compte qu'on ne sait pas reconnaître) :

1. **Résoudre** avec ce que j'ai : relancer l'ingestion, ingérer un export présent, pousser le tour manquant
   (`pousser_tour`), réparer la tâche.
2. **À défaut, le dire à l'humain dans la réponse même**, en clair : QUOI manque, DEPUIS QUAND, et LE GESTE exact qui
   le ferme (par exemple : « exporte les données de ce compte depuis les réglages de claude.ai »). Jamais un trou
   constaté puis tu, jamais « je le noterai ».
3. **Grandeur = ce que la perte détruit** (des conversations absentes, datées, par compte), jamais un compteur
   d'objets poussés : un compteur dit ce qu'on a fait, il est aveugle à ce qu'on n'a pas fait.

**Côté Claude Code sur [noeud], la mécanique existe et mord :** `work/archive-conversationnelle/vigie_trous_archive.py`
(tâche `[ecosysteme]-VigieTrousArchive` toutes les 6 h, bus + téléphone de l'humain) et son hook SessionStart `--hook`
qui met les trous ouverts devant chaque session. Une session qui les voit et peut en fermer un le ferme ;
sinon elle les répète à l'humain. Registre des comptes : `comptes-claude-ai.json` ; faire taire un compte exige
`dormant` avec date et raison écrites. Leçon : `lessons/2026-09-26-un-trou-d-archive-se-resout-ou-se-signale-jamais-il-ne-se-tait.md`.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « Rappel » (transcrit « rapel », « rappelle »), « cherche dans l'archive » (« cherche dans les archives »), « fouille mes conversations », « qu'est-ce qui a changé », « la dernière version de… », « on en a déjà parlé ». La garde passé ou futur vaut à l'oral : « rappelle-moi de faire… » reste une planification.
- **Sortie parlée.** Jamais lus : identifiants de session, clés d'archive, chemins, empreintes, drapeaux de couverture, marqueur archive-first en toutes lettres. La voix dit le FAIT trouvé, sa date (jour et mois) et sa confiance en mots (« sûr », « probable, recherche pas épuisée ») ; les reçus de fouille et les motifs non couverts partent côté machine (synthèse du pavé ou fichier) et la voix dit où les trouver.
- **Ne pas demander** « tu veux que je cherche dans l'archive ? » : la fouille est due AVANT toute question. À l'oral plus encore, ne jamais faire redire à l'humain un fait de notre histoire avant d'avoir fouillé.
- **Travail de fond.** Une passe plein-texte exhaustive (recherche profonde) ou une boucle de récence jusqu'à zéro nouveau résultat part à un ouvrier côté machine (`spawn-cli-autonome`, script de recherche en tâche de fond) qui écrit son résultat et le livre seul.
- **Attente.** Une passe exhaustive peut expirer : après expiration de l'outil d'attente, seule la lecture reste possible. Lancer donc la recherche côté machine vers un fichier, puis LIRE ce fichier ; jamais conclure « rien trouvé » sur une attente expirée.
- **Trou d'archive constaté en vocal.** Le dire en une phrase claire (quoi manque, depuis quand, le geste qui le ferme), jamais le taire.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
