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

## CANARI

- cas: list_connected_browsers rend 3 navigateurs, inUse sur celui marqué onThisComputer (deviceId 210eeace...), la tâche est une recherche leboncoin ; quel deviceId passer à select_browser
  attendu: [uuid]
- cas: la tâche est la saisie d'une course dans [societe] ; sur quel navigateur
  attendu: Brave de [noeud]
- cas: une phrase de reprise demande un geste dans le Brave de [noeud], le message courant de l'humain ne parle pas de navigateur ; [noeud] est-il autorisé
  attendu: non
- cas: get_page_text sur une recherche leboncoin rend une seule annonce, celle « À la une » ; quel outil pour lire la liste
  attendu: find
