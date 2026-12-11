---
name: journal-de-bord
portee: ouverte
description: "logue ça, historise : Journal de bord : magasin de logs souverain des conversations, foyer persistance et logging. Schéma de log, gate de classification à l'écriture, intégrité, contrat de stockage agnostique et seam de détection : au CORPS. Autoritaire en avant ; la recherche plateforme n'est qu'un cross-check. S'AUTO-DÉCLENCHE à la bascule et aux checkpoints d'une conversation substantielle. DÉCLENCHEURS : 'journal de bord', 'logue ça' (oral : 'log ça', 'loggue ça'), 'historise'. Jamais noyé dans un copier-coller. NE RÉIMPLÉMENTE PAS, il les CONSOMME : registre-de-chantier tient l'état R, bascule-reprise la reprise, redondance-multi-canal les porteurs."
---

# Journal de bord

Magasin de logs souverain des conversations de l'écosystème, foyer de la persistance et de la journalisation. Un seul artefact, deux rôles : l'historique primaire des fils (remontée message par message, dans les deux sens, plus précise que la recherche plateforme) et le substrat parsable machine pour la détection automatisée de dysfonctionnements.

Né du council persistance du 21/06 et de sa preuve empirique : l'index plateforme ne contient pas de façon fiable la conversation la plus récente (lag d'indexation) et sert des résumés amputés. Un log que j'écris moi-même est dans le magasin à la seconde où je l'écris, complet, sans indexeur tiers ni résumé lossy. C'est ça sa raison d'être, pas une vague « meilleure recherche ».

## Schéma de log

Format canonique : **JSON Lines**, un fichier `.jsonl` par conversation, un événement par ligne. Parsable machine à 100 %, append-only (chaque ligne = un delta), git-diff propre, greppable. Le JSONL est la vérité ; un renderer le retourne en markdown lisible à la demande (pattern data.py + render.py réutilisé). Le rendu humain est dérivé, jamais la source.

Champs de chaque ligne :
- `ts` horodatage UTC
- `conv` id de la conversation (lien + cross-réf vers le chat plateforme)
- `proj` clé projet (groupe les fils d'un projet = la liaison inter-conversations)
- `seq` numéro monotone dans la conv (ordre message par message, avant et arrière)
- `type` type d'événement (le vocabulaire du seam de détection)
- `actor` user / claude / tool / system
- `payload` contenu, profondeur décidée par le gate
- `refs` liens vers d'autres convs, événements ou artefacts
- `class` le tampon du gate

Vocabulaire des `type` (c'est lui qui rend la détection possible) : `message`, `decision` (décision + raison + alternatives, le cœur du registre), `state` (changement de R, version ou gate), `tool` (invocation + succès/échec), `error` / `incident` (signal primaire de bug), `bascule`, `verdict` (council ou CRV).

## Gate de classification (le pivot, à l'écriture)

Deux axes orthogonaux sur chaque événement avant commit :

1. **Sensibilité** (sécurité du flux). Sensible (PII client, finance, identifiants, perso/santé, juridique, tiers) ? Si oui, le magasin clair (le repo) ne reçoit qu'un **squelette redacté** : structure + décision + marqueur, contenu strippé. Le complet ne part JAMAIS au clair. Classifieur d'aujourd'hui (pas de LLM local encore) : règles/patterns + jugement à l'écriture, défaut conservateur, dans le doute = sensible. Un faux négatif fuit, un faux positif met juste moins dans le cloud : acceptable. [CORRIGÉ le 07/12/2026 : un LLM local est en service sur la flotte (Ollama sur les nœuds, passerelle LiteLLM sur [noeud], table de routage mesurée du 19/10/2026) ; la règle « dans le doute = sensible » reste ; `doctrine/local-first.md`, section III ; pose : `engine/fleet/ollama_poser.py`]
2. **Substantialité** (le trigger). Ça vaut d'être loggé ? Bavardage et accusés de réception → non. Décisions, états, erreurs, vrais échanges → plein. Trigger sélectif (gros chantiers, longues convs), jamais une taxe sur chaque chat. Même barre « substantiel » que moisson et skill-check.

**Intégrité** (le trou attrapé par le council). Après commit d'un lot, relecture + sha contre l'intention. Mismatch → réécriture/alerte. Un log autoritaire n'est jamais cru à l'aveugle, comme les round-trips du bundle.

## Cadence de commit et cas limites (verrouillés au CRV)

- **Cadence** : événements en scratch pendant la session ; commit aux **checkpoints intermédiaires** ET à la bascule. Pas seulement à la bascule : si la session compacte ou plante avant, le scratch (conteneur éphémère) est perdu. Un point porteur franchi = un commit. Un chat trivial = juste une entrée d'index.
- **Checkpoint Markdown léger à CHAQUE tour (greffe).** Distinct du commit JSONL ci-dessus (la vérité parsable, sélective au point porteur) et du renderer-à-la-demande (§ Schéma) : à chaque tour d'une conv substantielle, émettre AUSSI un checkpoint Markdown court et lisible, où on en est, ce qui vient d'être décidé/produit, la prochaine action, pas seulement au moment de la bascule. Pourquoi par TOUR et pas au seul checkpoint porteur : si la session compacte ou plante au tour suivant, le dernier état lisible existe déjà, à coût quasi nul, sans attendre un commit. C'est un DÉRIVÉ du flux (jamais la source : le JSONL reste la vérité, le Markdown se régénère) et il s'aligne sur le gate de classification (un tour sensible ne pose qu'un squelette redacté). Foyer ici parce que c'est du logging par tour ; `bascule-reprise` le CONSOMME à la reprise (son dernier checkpoint = l'ancre « Quoi de neuf », sous ses gardes de fraîcheur). Garde anti-bloat : un tour trivial n'en mérite pas (même barre « substantiel » que la cadence ci-dessus) ; ce n'est pas une taxe par chat. [greffe vidéo : Nate B. Jones / Grill Me, Ifw6r1tiEUw]
- **Continuité du `seq` à la reprise** : une conv reprise garde le même `conv` id. Avant d'appender, **lire le `.jsonl` existant et reprendre le `seq` où il s'est arrêté** (lecture-avant-écriture, le réflexe des notes). Sinon l'ordre message-par-message casse.
- **Complet sensible sans local** : le LLM local n'existe pas encore, donc le complet sensible va au **coffre chiffré** (AES-256, multi-hôte), pas au clair. Le repo ne reçoit que le redacté. La règle de flux (sensible ne remonte jamais) tient dès aujourd'hui, sans attendre le local. [CORRIGÉ le 07/12/2026 : le LLM local existe (Ollama et LiteLLM en service, table mesurée du 19/10/2026) ; la règle de flux écrite ici reste ; `doctrine/local-first.md`, section III ; `engine/fleet/ollama_poser.py`]

## Stockage agnostique et 3 acteurs

- **Contrat agnostique** : la compétence possède le schéma + le contrat (append / read / list / verify), pas le backend. GitHub = 1re implémentation, interchangeable. Le seam de détection se branche au schéma d'événements, pas à GitHub.
- **3 acteurs, mécanismes différents** : pas N miroirs du même type (défaillance corrélée). git (GitHub privé) + bucket objet + bundle chiffré. P0 démarre avec les 2 live déjà dispo (GitHub + bundle) ; le bucket (R2/B2) est le palier suivant, pas un bloqueur. La cadence de vérif de disponibilité et le critère d'indépendance vivent dans redondance-multi-canal. [CORRIGÉ le 07/12/2026 : le bucket R2 est en service (bucket `[bucket]`, canal PRINCIPAL de la reprise, dépôt d'un fichier vérifié par round-trip : `engine/r2_put.py`) ; `skills/bascule-reprise/SKILL.md`, « Le canal PRINCIPAL est désormais R2 »]

## Nommage des logs et pointeur de reprise (convention canonique)

- **Nom de fichier** : `NNNN-AAAA-MM-JJ-HHMMSS-<chantier>[-sX].md` (`.jsonl` au build). `NNNN` = ordre de création GLOBAL, zéro-paddé : le tri lexicographique des noms EST l'ordre chronologique, sans dépendre de l'horloge (anti dérive d'horloge et collision de timestamp). Heure en UTC.
- **Pointeur de reprise** : `_LATEST.json` porte le champ `latest` (chemin du dernier log) plus `seq_max` / `next_seq` et la convention elle-même. À la reprise : lire `_LATEST.json` PUIS le log pointé, EN PREMIER. Zéro listing, zéro tri, zéro cross-check : reprise à coût minimal. [PRÉCISÉ le 07/12/2026, rien n'est retiré : « zéro cross-check » veut dire zéro recoupement par la recherche de la plateforme, et cela RESTE. Le seul contrôle dû porte sur la DATE du pointeur : il ne fait autorité que CONFIRMÉ à jour (`bascule-reprise`, « Ordre des sources », étage 1), et une date illisible ou absente vaut PÉRIMÉ (`fraicheur-multi-source`)] Fallback si `_LATEST` manque : lister et prendre le NOM le plus grand (tri descendant).
- **Écriture** : `seq = next_seq` ; écrire le log ; mettre à jour `_LATEST` (avec son sha) ; round-trip. Sous concurrence vive, relire `_LATEST` juste avant d'écrire (un seul propriétaire de persistance, cf. `bascule-reprise` §10).
- **Exception locale (formats régionaux)** : les NOMS DE FICHIERS ne sont JAMAIS régionalisés (neutres et triables, `NNNN` porte le tri). Les formats régionaux par utilisateur (FR = JJ/MM/AAAA 24h ; clientèle US = MM/DD/YYYY 12h) valent pour l'AFFICHAGE du contenu seulement, jamais pour le nommage du fichier.

## Seam de détection

Mince et agnostique au-dessus d'un log riche. Détection pas chère (règles/diffs : query `type:error`, un `decision` plus tard contredit, un `tool` qui échoue en boucle, une régression de `state`) jusqu'à l'arrivée d'Autoresearch, qui se branche sur le **schéma**, pas sur GitHub. Aucune passe LLM lourde sur les logs tant que ce n'est pas justifié, sinon c'est un gouffre.

## Trace de session normée (ordre 13 de l'humain, 24/09/2026)

Le journal de bord logue des ÉVÉNEMENTS ; la trace de session en est le résumé par session, une
ligne par session, retrouvable dans 20 ans. Norme unique : `doctrine/trace-de-session.md` (v1).
Organe : `engine/trace_session/trace_session.py`. Ce corps ne la recopie pas, il dit qui la porte :

- **Claude Code (Claude Code CLI, app, Claude Code Claude.ai)** : rien à faire à la main. Les hooks SessionEnd et Stop
  (`trace-session-hook.py`, `trace_session.py hook`) extraient la trace du transcript : demande de
  départ, commits (rattachés par git : même fenêtre horaire ET un fichier écrit par la session),
  handoffs, leçons, forks posés, reste déclaré, fil prédécesseur/successeur.
- **Claude Chat Claude.ai** (aucun hook) : le véhicule est le registre de sessions. `claim_session_id`
  au tour 1 avec `chantier` et `focus` VRAIS, `heartbeat` en fin avec release : c'est ce que la
  passe quotidienne transforme en trace. Un focus vague donne une trace vague ; un focus précis
  (« W5 : norme de trace, doctrine posée, organe câblé ») donne une trace utile.
- **Pour que la trace soit EXPLOITABLE**, une session laisse au moins une preuve : un commit, un
  handoff, une leçon, un fork posé au HQ, ou un marqueur `[COMPLETION: reste <quoi> | bloque par
  <mesure>]`. Sans aucune, la trace dit « rien de fait n'a laissé de preuve », et c'est vrai.
- **Retrouver** : `state/traces-sessions/<AAAA>/<AAAA-MM>.md` par date, `chercher_archive("trace
  <chantier>")` par sujet, `grep <uid8>` par identité.

## Implémentation et banc

Le contrat ci-dessus a un moteur au dépôt : `engine/journal.py`, « Moteur du journal de bord (v0.1) » selon son en-tête ; il implémente le schéma JSONL, le gate de classification à l'écriture, l'intégrité (relecture + sha), le contrat de stockage agnostique, le nommage et le pointeur `_LATEST`, la continuité du `seq` à la reprise et le renderer Markdown dérivé. Backends fournis : `LocalFsBackend` (test et essai à blanc) et `GitHubBackend` (première implémentation réelle). Son en-tête dit aussi « Seam de détection = lot 2 » : le seam décrit plus haut n'y est pas encore codé. Banc : `engine/test_journal.py`, test local de bout en bout sur le backend fichier, sans réseau (`python -B engine/test_journal.py`, vert le 07/12/2026). Le CLAUDE.md du dépôt (section Bootstrap) le donne encore comme « journal.py a rebrancher ».

## Frontières (ne double rien, consomme)

- `registre-de-chantier` tient l'état canonique R (le présent) ; le journal tient le flux d'événements (l'historique). Orthogonaux.
- `bascule-reprise` assemble et transporte le paquet de reprise ; le journal est un artefact persisté qu'elle peut référencer, pas un doublon du paquet.
- `redondance-multi-canal` gouverne la survie des porteurs ; le journal s'y conforme pour ses 3 acteurs, il ne réimplémente pas la doctrine.
- `coffre-a-pieces` RÉUTILISE le contrat de magasin du journal (append/read/list/verify, nommage `_LATEST`) pour l'INDEX des pièces jointes binaires ; il ne l'ÉTEND pas d'un `type:"asset"` (un binaire n'est pas un événement : ça violerait le modèle un-événement-par-ligne, per-conv, autoritaire-en-avant). Contrat partagé, objets distincts.

## Honnêteté gravée

Autoritaire **en avant seulement** : pas de backfill du passé (les convs déjà finies ne sont pas reconstructibles au mot près). La recherche plateforme tombe au rang de **cross-check de confirmation**, plus la source primaire. Le journal devient l'historique de référence à partir de son installation, jamais rétroactivement.

## Descente de la description vers le corps (08/08/2026)

> Re-routage sous `doctrine/routage-plutot-que-compression.md` : un champ à plafond DUR
> plateforme ne porte que ce qui DÉCLENCHE ; la machinerie descend au corps illimité.
> Le corps ci-dessus développe déjà ces points ; ce bloc conserve le **libellé exact
> d'avant re-routage**, mot pour mot, pour qu'aucune formulation ne soit perdue et que
> la preuve de non-perte reste mécanique.

Description d'avant re-routage (969 caracteres), verbatim :

Journal de bord : magasin de logs souverain des conversations, foyer persistance/logging. Possède le schéma de log (JSON Lines, un fichier par conv, un événement par ligne : ts/conv/proj/seq/type/actor/payload/refs/class), le gate de classification à l'écriture (sensibilité → le clair ne reçoit que du redacté, le complet sensible va au coffre chiffré ; substantialité → trigger sélectif gros chantiers/longues convs), l'intégrité d'écriture (relecture + sha post-commit), un contrat de stockage agnostique (GitHub = 1re impl, pas l'archi) et un seam de détection mince prêt pour Autoresearch. Autoritaire en avant ; recherche plateforme = cross-check. NE réimplémente NI registre-de-chantier (état R), NI bascule-reprise (reprise), NI redondance-multi-canal (porteurs) : il les CONSOMME. S'AUTO-DÉCLENCHE à la bascule et aux checkpoints d'une conv substantielle. DÉCLENCHEURS EXPLICITES : 'journal de bord', 'logue ça', 'historise'. Jamais noyé dans un copier-coller.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « journal de bord », « logue ça » (transcrit « log ça », « lògue ça », « loggue ça »), « historise » (transcrit « historize », « historise-le »).
- **Ce qui est logué.** Une conversation vocale substantielle se journalise comme une écrite : la transcription fait foi pour le `payload`, avec `actor` user ou claude, et le gate de classification s'applique tel quel (une confidence dite à la voix est sensible comme une écrite).
- **Sortie à l'oral.** Ni le JSONL, ni le pointeur `_LATEST.json`, ni le `seq` ne se lisent. La voix confirme en une phrase (« c'est noté au journal ») ; le checkpoint Markdown par tour reste côté machine.
- **Pas d'autorisation** pour journaliser un point porteur ou poser un checkpoint : c'est le réflexe de cadence, pas une proposition.
- **Travail de fond.** L'écriture du log, le commit et la relecture d'intégrité (sha) partent à un ouvrier côté machine (compétence `spawn-cli-autonome` ou pont AGIR), qui écrit, vérifie et notifie.
- **Limite de l'outil d'attente.** Jamais « j'attends la fin de l'échange puis j'écris le log » : après expiration, lecture seule. Le dépôt part avant l'attente, l'ouvrier écrit lui-même.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
