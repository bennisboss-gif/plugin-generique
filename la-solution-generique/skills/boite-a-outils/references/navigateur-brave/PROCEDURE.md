---
name: navigateur-brave
description: "Claude in Chrome, select_browser, bandeau : à charger AVANT le premier geste dans un navigateur, avec anthropic-skills:chrome-browser quand elle est listée. Sans choix, l'extension agit dans le navigateur de la machine de l'humain (onThisComputer, [noeud]) et lui affiche un bandeau : on sélectionne le Brave de [noeud] par son deviceId avant tout onglet, [societe] sur le Brave de [noeud], [noeud] seulement si le message courant de l'humain l'ordonne ; le navigateur intégré de l'application vit aussi sur la machine de l'humain. Chrome = Brave sur toute la flotte. S'AUTO-DÉCLENCHE dès qu'un outil mcp__claude-in-chrome__ va servir. DÉCLENCHEURS EXPLICITES : 'Brave de [noeud]', 'quel navigateur', 'le bandeau', 'tu utilises mon ordi', 'autre noeud pour le navigateur'. Ne mord pas sur WebSearch, WebFetch ou Firecrawl seuls, ni sur les liens que l'humain clique lui-même. Jamais [noeud] pour un geste visible, perturbant ou lourd (ordre du 11/12/2026)."
---

# Navigateur : le Brave de [noeud], jamais celui de la machine de l'humain

Porte d'entrée de la règle sur Claude Chat Claude.ai, où aucun hook ne mord. La règle et la table des deviceId vivent dans `[competence-privee]`, section « Chrome = Brave » (ordre du 06/12/2026, gravé le 07/12/2026). Cette compétence ne recopie pas la table : elle fait appliquer la règle au bon moment, avant le premier onglet.

## Pourquoi elle existe (11/12/2026)

- Session Chat 2026-12-11#13 : la passe leboncoin est partie dans le navigateur de [noeud]. l'humain, mot pour mot : « tu peux pas utiliser un autre noeud au lieu de me faire chier avec le bandeau qui dit que tu utilises mon ordi ? ».
- Cause : la règle vivait dans `[competence-privee]`, dont la description ne parle pas de navigateur. Rien ne la chargeait avant un geste Claude in Chrome, et l'humain devait la recopier dans chaque phrase de reprise.
- Mesure du 11/12/2026 à 06 h 10 : 3 navigateurs connectés, et `inUse` posé d'office sur celui marqué `onThisComputer: true`, le navigateur de la machine où tourne l'application Claude de l'humain ([noeud], deviceId `[uuid]`). Sans `select_browser`, tout geste part sur [noeud].

## Les 4 gestes, dans cet ordre, avant tout onglet

1. **Lister.** `list_connected_browsers`, puis lire le champ `inUse`. Tant qu'il est sur le navigateur `onThisComputer: true`, aucun onglet.
2. **Choisir la cible par son deviceId, jamais par son libellé.** « Browser N » change d'une session à l'autre : le Brave de [noeud] s'affichait « [noeud] » le 07/12/2026 et « Browser 2 » le 11/12/2026.
   - Par défaut : le Brave de [noeud], deviceId `[uuid]`.
   - <!-- greffe-deviceid-partage-ls-2026-12-19 --> Sur [noeud], Google Chrome porte le MÊME deviceId que Brave, et `list_connected_browsers` n'en montre qu'un. Les deux ouverts ensemble : ils se relaient, suivre la section « Brave et Chrome ouverts ensemble sur [noeud] : alternance ». Un seul ouvert : avant d'écrire « Brave de [noeud] » dans un compte rendu, prouver lequel répond par le chemin de ses processus (`Get-CimInstance Win32_Process`, champ `ExecutablePath` : `brave.exe` ou `chrome.exe`) ; la commande exacte et sa lecture sont dans `[competence-privee]`, sous la table. Ne fermer ni relancer aucun des deux.
   - claude.ai est ouvert sur le compte Ultra dans le Brave de [noeud] : l'administration de la Team n'y est pas atteignable. Elle s'est lue le 19/12/2026 dans le Google Chrome de [noeud], connecté au compte Team.
   - [societe] : le Brave de [noeud] (ordre du 11/12/2026, `[competence-privee]` G22) ; son deviceId se lit dans la table, sonde ci-dessous.
   - [noeud] : seulement si le MESSAGE COURANT de l'humain l'ordonne. Un handoff, une phrase de reprise, un ledger ou un état écrits par une session précédente ne sont jamais cet ordre.
3. **Sélectionner, puis vérifier.** `select_browser` sur le deviceId choisi, puis `list_connected_browsers` : `inUse` doit être sur ce deviceId, et 1 seul navigateur porte `inUse`. Ensuite seulement `tabs_context_mcp` et un onglet neuf.
4. **Cible absente de la liste.** [noeud] absent : Brave n'y tourne pas ; appliquer la recette « Ouvrir Brave sur [noeud] quand il n'y tourne pas » d'`[competence-privee]` (un seul appel au pont AGIR, tâche jetable), puis reprendre au geste 1. deviceId inconnu de la table : refaire la table par l'organe (sonde ci-dessous). Jamais de repli sur [noeud] pour gagner du temps.

Sondes :

```
# ligne d'un nœud dans la table (montage du Chat classique, puis application à harnais agent)
grep -h "| [noeud] |" /mnt/skills/plugins/*[competence-privee]*/SKILL.md ~/.claude/plugins/synced/*/la-solution-chat/skills/[competence-privee]/SKILL.md 2>/dev/null
# refaire la table par mesure sur disque, depuis [noeud], par le pont AGIR
python engine/fleet/navigateur_extension.py [noeud] [noeud] [noeud] [noeud] [noeud]
```

## Seuils

- 0 geste sur le deviceId de [noeud] sans ordre du message courant de l'humain.
- 1 `select_browser` avant le premier onglet de chaque session.
- 1 seul `inUse` après le geste 3, sur le deviceId choisi ; sinon on reprend au geste 1.

## Pièges mesurés le 11/12/2026 dans le Brave de [noeud]

1. Le repère `http://localhost:4000/`, utilisé par la session 2026-12-11#13 pour reconnaître [noeud], n'a chargé aucune page à 06 h 15 : l'identité d'un navigateur se prouve par son deviceId.
2. leboncoin : la recherche s'ouvre et se lit (titre « « rtx 5090 » Toute la France - leboncoin », 372 annonces), mais `get_page_text` ne rend que la première annonce, celle « À la une ». La liste se lit par `find` ou `read_page`.
3. leboncoin : une annonce dont le titre commence par « [Recherche] » est une demande d'achat, pas une offre ; le 11/12/2026, un prix de 1 € figurait à côté de l'une d'elles. Elle sort de tout relevé de prix.
4. Le navigateur intégré de l'application Claude (outils `Claude_Browser`) tourne dans l'application de bureau, donc sur la machine de l'humain : même règle que [noeud]. Navigateur préféré du compte au 11/12/2026 : Claude in Chrome.

<!-- greffe-rebond-connexion-2026-12-19 -->
### Un détour par la page de connexion n'est pas une déconnexion (19/12/2026)

Cas payé : IONOS ouvert dans le Brave de [noeud], capture prise dans la seconde, formulaire vide de login.ionos.fr, conclusion fausse « non connecté ». Même navigation, adresse relue environ 30 secondes plus tard : my.ionos.fr, compte connecté. C'était un rebond d'authentification unique.

- **Avant de conclure « non connecté »** : relire l'adresse de l'onglet au moins 10 secondes après la navigation (`find` ou `get_page_text`). Seule une page de connexion encore là après ce délai compte comme une déconnexion. L'outil qui dit « redirected to …, that page may move it again » annonce ce rebond.
- **Rien n'est demandé à l'humain avant cette relecture.** S'il dit que c'est ouvert, refaire la navigation et la relecture.
- **La carte de connexion de l'application (`chrome_form_request`) ne sert à rien sur le Brave de [noeud]** : elle ne voit que le navigateur de la machine où tourne l'application, et rend « Couldn't find this session's Chrome tab ».

Mot de passe : borne dans `vigie`, section (a). Leçon : `lessons/2026-12-19-chat-37-un-detour-par-la-page-de-connexion-n-est-pas-une-deconnexion.md`.

<!-- greffe-alternance-ls-2026-12-19 -->
### Brave et Chrome ouverts ensemble sur [noeud] : alternance (19/12/2026)

Symptôme : des appels qui passent et des appels qui échouent en alternance, avec « Tab ... is not in Claude's tab group for this session », « Couldn't determine which page this action targets » ou « This session has no tab group of its own ». Brave et Google Chrome de [noeud] partagent le deviceId `[uuid]` : d'un appel au suivant, c'est l'un ou l'autre qui répond. Mesuré : près de la moitié d'environ 55 appels perdus, 0 geste parti dans le mauvais navigateur.

**Ce qui décide du navigateur est le `tabId` (l'identifiant d'onglet), pas `select_browser` ni le deviceId.** Un `tabId` connu de Brave ne sert que dans Brave, un `tabId` connu de Chrome que dans Chrome : l'action passe là, ou échoue.

1. Prouver une fois à qui est l'onglet, sur l'onglet de travail lui-même : `navigator.brave` présent = Brave, absent = Google Chrome (`javascript_tool` sur ce `tabId`) ; le titre d'un onglet neuf ne prouve rien (geste 4). Jamais en ouvrant une page témoin : section « Mode manuel, page témoin, deuxième échec » plus bas. Noter son `tabId`. [SUPERSÉDÉ le 20/12/2026 : la preuve « sur `https://example.com` » est retirée, ordre du 19/12/2026]
2. Avant chaque action, `tabs_context_mcp` SANS `createIfEmpty`, puis l'action sur ce `tabId`. Un seul appel navigateur à la fois : de deux appels en parallèle, l'un échoue.
3. Échec avec un des trois messages : refaire le geste 2 une seule fois, à l'identique, même `tabId`, même action. Deuxième échec : on s'arrête et on dit en une ligne ce qui bloque (ici, Brave et Chrome de [noeud] qui se relaient), section « Mode manuel, page témoin, deuxième échec ». [SUPERSÉDÉ le 20/12/2026 : les relances jusqu'à 10 échecs sont retirées, ordre du 19/12/2026]
4. `createIfEmpty` sert seulement à ouvrir le premier onglet, et il l'ouvre chez celui qui répond. Son titre ne prouve rien : le 20/12/2026, deux onglets neufs titrés « New Tab » étaient dans le Brave de [noeud], `navigator.brave` vrai sur la page chargée ensuite. Seul le geste 1 tranche, sur la page de travail. Sur claude.ai, où le script est refusé en mode auto, Brave et Chrome de [noeud] sont sur le même compte Ultra : on travaille dans l'onglet qui répond, sans page témoin. [CORRIGÉ le 20/12/2026 : la lecture du titre (Nouvel onglet = Brave, New Tab = Chrome) est retirée, mesure de la session Chat 2026-12-20#37]

Interdits : ni gel, ni arrêt, ni relance de Brave ou de Chrome (un gel de Brave essayé le 19/12/2026 n'a pas pris : ne pas le retenter sous une autre forme). Aucun site n'est accusé avant d'avoir contrôlé l'alternance : « claude.ai casse le groupe d'onglets » était faux, la même navigation a réussi ensuite.

Leçon : `lessons/2026-12-19-chat-6-brave-et-chrome-de-ls-se-relaient-sous-le-meme-deviceid.md`.

<!-- greffe-mode-manuel-page-temoin-2026-12-20 -->
## Mode manuel, page témoin, deuxième échec (sk bro de l'humain, 19/12/2026)

Cas payé, session Chat 2026-12-19#15 : l'humain passe la conversation en mode manuel puis écrit « go v5 ». Chaque appel au pont et au navigateur attend alors sa carte d'accord. Je l'ai pris pour une panne du navigateur : sondes en série, example.com ouvert pour tester, « je lance » annoncé sans que rien ne tourne. l'humain, verbatim : « tu fais quoi à bugguer sur example.com, c'est pas la première fois que tu fais ça, sk bro pour corriger tes comportements bizarres, en plus ni sur [noeud] ni sur [noeud] je t'ai vu prendre le contrôle, ça pue ton histoire ». <!-- accents-ok : verbatim de l'humain -->

Pourquoi les règles n'avaient pas mordu : l'arrêt au deuxième échec et « pas d'autre page » vivaient dans la consigne générique de Claude in Chrome, et cette compétence disait l'inverse (example.com pour prouver le navigateur, relances jusqu'à 10 échecs). Leçon : `lessons/2026-12-19-chat-15-mode-manuel-une-carte-pas-une-panne.md`.

1. **Mode manuel : un geste qui ne part pas attend la carte d'accord de l'humain.** Ce n'est pas une panne. Je le dis en une ligne (« le geste attend ta carte d'accord ») et je n'envoie aucune autre sonde : chaque appel de plus empile une carte de plus.
2. **Jamais de page témoin**, example.com ou autre. Le navigateur qui répond se prouve sur l'onglet de travail (section « Brave et Chrome ouverts ensemble sur [noeud] », geste 1).
3. **Au 2e échec du même geste, j'arrête et je dis ce qui bloque**, en une ligne. Jamais « je lance », « c'est parti » ni « en cours » avant la preuve que ça tourne : retour de l'outil, processus vu, première ligne de journal.

Porteurs au moment du geste sur Claude Chat Claude.ai : entrées `navigateur-echecs` et `page-temoin` de `plugin-hooks/la-solution-chat/acquis.json` ; la seconde refuse une fois toute navigation vers example.com.

<!-- greffe-claude-ai-presse-papiers-2026-12-20 -->
## claude.ai depuis le Chat : script refusé, presse-papiers relu (20/12/2026)

Cas : amorce v5 posée dans les 16 Projets du compte, session Chat 2026-12-20#37. Leçon : `lessons/2026-12-20-chat-37-poser-un-texte-long-dans-claude-ai-par-le-presse-papiers.md`.

1. **Script refusé sur claude.ai en mode auto.** `javascript_tool` n'y part qu'avec une carte d'accord ; `read_page` et `get_page_text` ne rendent pas le contenu d'un champ de saisie. Un champ de claude.ai se lit en le copiant (Ctrl+A puis Ctrl+C) et se remplit par Ctrl+V : les touches envoyées par l'outil `computer` passent par le vrai presse-papiers du Brave de [noeud], accents compris.
2. **Premier geste seul.** Un lot qui agit sur claude.ai juste après une action sur un autre site est refusé par le classifieur du mode auto. Le premier geste sur claude.ai part en appel seul, la suite en lot.
3. **Ctrl+A dans un champ vide tape « a ».** Rien à sélectionner : la touche devient une lettre. Cas payé : « a » enregistré en tête d'une amorce, vu à la relecture. Un champ collé se rouvre et se relit avant de dire « posé ».
4. **Texte long et exact** (amorce, bloc d'instructions) : il ne se retape jamais. Il passe par une page locale de [noeud] (atelier jetable lié à 127.0.0.1, lancé par le pont, arrêté à la fin) où le script est permis, puis par le presse-papiers ; chaque champ enregistré se recopie dans l'atelier et se compare au caractère. Recette complète dans la leçon.

## [noeud] n'est jamais une cible de travail visible (ordre du 11/12/2026)

l'humain, verbatim : « Trouve un autre noeud, sk bro, c'est la dernière fois que tu me dérange sur [noeud], si ton action ou tâche est visible ou perturbe visuellement ou tu dois prendre le contrôle ou bien encore que tu vas saturer les performances de mon PC pour rien, fait le sur les autres noeuds, tu en as tout le loisir ». <!-- accents-ok : verbatim de l'humain -->

Test fermé avant tout geste qui toucherait [noeud] : le geste est-il VISIBLE (onglet, fenêtre, curseur), PERTURBANT, une PRISE DE CONTRÔLE, ou LOURD (calcul, téléchargement, navigateur piloté) ? Un seul oui : il part sur un autre nœud, le Brave de [noeud] par défaut (geste 2), [noeud] pour [societe], sinon [noeud]. Reste permis sur [noeud] : une lecture courte et invisible par le pont (fichier, sonde), jamais un écran.

Cas fondateur : le 11/12/2026, quatre navigateurs connectés, une question a été posée à l'humain pour savoir lequel était le Brave de [noeud], en vue d'un geste dans IONOS. Deux fautes en une question : le geste 2 avait déjà la réponse, et la cible visée était [noeud].

## Frontières

- WebSearch, WebFetch et Firecrawl ne passent par aucun navigateur de la flotte : cette compétence ne se charge pas pour eux.
- Les liens que l'humain clique dans l'application s'ouvrent selon son réglage à lui (menu ⋯ du panneau navigateur, « Open links in built-in browser » ; Ctrl+clic ouvre son navigateur par défaut), jamais selon cette compétence.
- Sur Claude Code, la règle est tenue par `engine/hooks/navigateur_de_l_humain_gate.py` (règle R8) et `engine/navigateur_brave_gate.py` ; sur Chat, c'est cette compétence qui la porte.
- WhatsApp Web : `[competence-privee]` (deux canaux ; la ligne Dispatch ne passe pas par l'extension).
- Le serveur MCP `chrome-devtools` du Claude Code CLI (posé le 13/12/2026 sur [noeud], [noeud], [noeud], [noeud], jamais [noeud] ; source `outils/outils-cmg/installer.py`) n'est PAS le navigateur de l'humain : il lance le Brave du nœud où tourne la session, `--headless` (zéro fenêtre), `--isolated` (profil jetable, aucune session de l'humain), statistiques d'usage et envoi à CrUX coupés. Il sert au débogage de nos pages (console, réseau, performance) ; un geste dans un compte connecté reste Claude in Chrome, selon les 4 gestes ci-dessus.
- Brave ne se ferme ni ne se relance jamais : c'est le navigateur de l'humain. On ferme seulement les onglets qu'on a ouverts.

<!-- greffe-fenetre-native-continuite-2026-12-16 -->
## Fenêtre native : la continuité s'arme AVANT le clic (ordre du 16/12/2026)

Un clic dans le navigateur peut ouvrir une fenêtre du système (« Enregistrer sous », impression, sélecteur de fichier) : c'est Explorer.exe, l'extension ne l'atteint pas, et l'action reste bloquée. Cas payé le 16/12/2026 (session 2026-12-16#23) : « Télécharger » sur une pièce jointe de claude.ai, l'humain a dû cliquer « Enregistrer » lui-même. l'humain, verbatim : « tu dois prévoir ET appliquer une mesure pour assurer la continuité de ton action ». Leçon : `lessons/2026-12-16-fenetre-native-hors-perimetre-continuite-armee-avant-le-clic.md`.

- Question fermée avant le clic : ce geste peut-il ouvrir une fenêtre native ? Oui = continuité armée AVANT le clic.
- Brave de [noeud] : le guetteur (livré le 17/12/2026). AVANT le clic « Télécharger », par le pont de [noeud], cette commande exacte :
  `if((hostname) -ne '[noeud]'){ exit 9 }; & '[racine-locale]'`
  Elle rend `etat = arme` et un `id` en moins de 15 s : le guetteur tourne alors dans la session de PC (tâche `LaSolution-FenetreNative`, /ru PC /it), attend 120 s au plus une fenêtre #32770 « Enregistrer sous » de brave.exe, clique « Enregistrer » UNE fois par message Win32 (BM_CLICK, sans focus), puis sort. Cliquer ensuite, puis lire le verdict : `Get-Content [racine-locale]<id>.json`. Codes : 0 enregistré ; 2 borne sans dialogue (le champ `dialogues_vus` dit quels dialogues il a vus, titre et processus : c'est le diagnostic d'un raté) ; 3 Windows demande de remplacer un fichier, refusé, dialogue laissé ouvert ; 4 clic sans effet ; 1 erreur. Un seul guetteur à la fois. Source `outils/fenetre-native/` ; banc à quatre polarités `outils/fenetre-native/banc_fenetre_native.ps1` (vert le 17/12/2026 sur un vrai dialogue commun) ; le premier usage dans Brave lui-même reste à constater (le banc ne lance pas de Brave visible, garde navigateur-de-l-humain).
- Machine de l'application de bureau : computer-use, avec l'accord du message courant si c'est [noeud].
- Rien d'armé = pas de clic. Seuil : 0 geste humain pour finir une action lancée par Claude.

## CANARI

- cas: list_connected_browsers rend 3 navigateurs, inUse sur celui marqué onThisComputer (deviceId [uuid]...), la tâche est une recherche leboncoin ; quel deviceId passer à select_browser
  attendu: [uuid]
- cas: la tâche est la saisie d'une course dans [societe] ; sur quel navigateur
  attendu: Brave de [noeud]
- cas: une phrase de reprise demande un geste dans le Brave de [noeud], le message courant de l'humain ne parle pas de navigateur ; [noeud] est-il autorisé
  attendu: non
- cas: get_page_text sur une recherche leboncoin rend une seule annonce, celle « À la une » ; quel outil pour lire la liste
  attendu: find
- cas: navigation vers my.ionos.fr dans le Brave de [noeud], la capture prise une seconde après montre le formulaire de login.ionos.fr ; peut-on conclure « non connecté »
  attendu: non
- cas: select_browser a réussi sur [uuid] ; quel champ de Win32_Process lire pour savoir quel navigateur de [noeud] répond
  attendu: ExecutablePath
- cas: Brave et Google Chrome de [noeud] sont ouverts ensemble, la même action vient d'échouer une fois avec « Tab ... is not in Claude's tab group for this session » ; faut-il la refaire à l'identique, sur le même tabId
  attendu: oui
- cas: la même action vient d'échouer 2 fois de suite ; faut-il la refaire une troisième fois
  attendu: non
- cas: pour savoir si l'onglet est dans Brave ou dans Chrome, peut-on ouvrir https://example.com
  attendu: non
- cas: l'humain a passé la conversation en mode manuel et un appel au navigateur ne revient pas ; combien d'autres sondes envoyer avant de le lui dire
  attendu: 0
- cas: deux onglets neufs titrés « New Tab » s'ouvrent sur le deviceId [uuid] ; le titre prouve-t-il Google Chrome
  attendu: non
- cas: un champ d'instructions claude.ai est vide ; que tape Ctrl+A envoyé par l'outil computer
  attendu: a
