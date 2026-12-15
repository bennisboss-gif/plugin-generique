---
name: propagation-de-lecons-live
portee: ouverte
description: "Propagation de leçons live : réflexe de fin-de-session / bascule qui exploite l'omniscience de la flotte. Orchestrateur MINCE (ne moissonne ni ne stocke rien) : LIT les leçons fraîches des quatre sources (moteur-d-apprentissage-continu, moisson-de-council, auto-incident, bilan), CIBLE via le registre sessions les fils LIVE qui en bénéficient, POUSSE. Garde binaire PASSIF/ACTIF (anti-harcèlement hérité du huissier) : bus passif par défaut (lu au geste 0) ; pont-dispatch ACTIF réservé aux leçons à fort levier ET session active stricte sur le chantier concerné ET non déjà propagée (verrou anti-rebond). L'actif atteint un agent sur un nœud pair, jamais une conscience humaine. Puits terminal, silence total du push. S'AUTO-DÉCLENCHE à la bascule quand une leçon fraîche non propagée existe. DÉCLENCHEURS EXPLICITES : 'propage les leçons', 'propagation live', 'diffuse aux sessions'. Jamais noyé dans un copier-coller. Compose sans doubler les quatre sources, le huissier, bascule-reprise."
---

# Propagation de leçons live

Le réflexe qui fait qu'une leçon apprise par un fil n'attend pas passivement d'être re-découverte par un autre : quand une autre session LIVE en bénéficierait, on la lui porte. C'est l'ordre direct de l'humain (15/07/2026) : à la fin de CHAQUE session, automatiser la collecte, le tri et la mise en place ACTIVE de toute leçon apprise, et quand un fil vivant en profiterait, automatiser le réflexe de la lui communiquer. **Exploiter l'omniscience au maximum, efficacement.**

Né du verdict skill-check du 15/07 : **NOUVEAU skill mince, PAS un enrichissement**. Greffer un push cross-nœud sur `moteur-d-apprentissage-continu` (un PUITS TERMINAL strict : il écrit en mémoire et ne ré-émet rien) casserait son identité anti-circularité, le mode d'échec même qui a fait extraire `moisson-de-council` de `skill-check`. Donc **composer, jamais doubler**.

## Le manquant exact (pourquoi un skill de plus, honnêtement)

Les quatre sources de moisson CAPTURENT déjà les leçons [CORRIGÉ le 07/12/2026 : le corps disait « le trio » pour quatre sources (moteur-d-apprentissage-continu, moisson-de-council, auto-incident, bilan-de-raisonnement) ; constat B du lot 2, `handoffs/audit-ecosysteme-competences/annexes/constats-lecture-lot2-2026-12-07.md` section 3.16] ; la couche `memoire-gouvernance` les RANGE ; le geste 0 d'un autre fil LIT le bus. Ce qui n'était garanti par rien, c'est la **latence de propagation** : une leçon gravée par le fil A n'atteint le fil B vivant qu'au prochain geste 0 de B, via la couche dérivée, avec retard. Le seul trou réel que ce skill ferme = **réduire ce délai pour les leçons qui changent l'action EN COURS d'un autre fil**. Tout le reste (leçon générique, durable-transverse sans urgence) reste couvert par le bus passif déjà lu au geste 0 : ce skill n'y touche pas, il n'ajoute de la VITESSE que là où elle change une action vivante.

## Les quatre jambes (chacune garde son foyer, cite / délègue, ne réimplémente rien)

L'orchestrateur est MINCE : il ne stocke aucune leçon, ne ré-moissonne pas, ne réimplémente aucun transport. Il enchaîne quatre jambes dont chacune vit ailleurs.

1. **DÉCLENCHEMENT = à la bascule.** Une jambe du paquet de bascule : `bascule-reprise` le cite (côté sortant, avant de clore le fil) [CORRIGÉ le 07/12/2026 : `skills/bascule-reprise/SKILL.md` ne cite ni cette compétence ni « propage les leçons » (grep du 07/12/2026) ; la jambe n'a pas encore son porteur côté bascule, correction routée au propriétaire de bascule-reprise ; APPLIQUÉ le 12/12/2026 : puce « Jambe PROPAGATION » et étape 2bis de BSP dans `bascule-reprise`]. Ne s'arme QUE si les quatre sources ont produit **≥ 1 leçon fraîche non encore propagée** ce tour ; sinon inerte, coût nul (garde budget d'attention, patron de la gâchette du moteur : sliver binaire, machinerie dans ce corps).

2. **MOISSON = LIRE la sortie des quatre sources, jamais re-capturer.** Les leçons sont déjà produites par `moteur-d-apprentissage-continu` (objet `CAPITALISÉ`), `moisson-de-council`, `auto-incident` (maxime M7 « auto-incident et servir d'abord », `doctrine/maximes.md`, pas une compétence ; gabarit : registre-de-chantier) et `bilan-de-raisonnement`. Ce skill LIT leur sortie fraîche du tour / de la session ; il ne rejoue aucun tri par la racine ni aucune gâchette de capture. S'il n'y a rien de neuf, il n'y a rien à propager.

3. **CIBLAGE = le registre sessions temps-réel (à QUI).** `python [racine-locale] view` rend la conscience-flotte : qui est LIVE, statut (`active` = ledger ouvert ET < 12 h ; `active_recently` ; `stale`), `focus` et `chantier`. `sessions.py conflicts --chantier <C>` liste les autres fils actifs sur un chantier donné. Le ciblage est un tri de **pertinence leçon → chantier de la session cible** : une leçon ne concerne une session que si son chantier recoupe le `chantier`/`focus` de la cible. Sur la surface Chat (sans filesystem), l'équivalent est l'outil MCP `sessions_view` / `sessions_conflicts`.

4. **TRANSPORT = deux canaux, par levier.**
   - **PASSIF (défaut, basse charge)** : le bus, lu au geste 0 par la session cible sans push. Deux implémentations réelles, non exclusives : le **bus-signal** (`poster_bus to:<id/chantier>` de l'outil [noeud], filé au geste 0) pour un signal adressé ; le **bus d'awareness** ntfy (`python [racine-locale] post note "<leçon + cible>"`) pour un événement live poussé aux nœuds abonnés sans interrompre personne.
   - **ACTIF (exception, fort levier)** : `python mcp-server-agir/pont-dispatch.py <noeud> "<commande>"` [CORRIGÉ le 07/12/2026 : le corps citait `[racine-locale]`, absent de [noeud] et de [noeud] (sondé le 07/12/2026) ; chemin canonique au dépôt `mcp-server-agir/pont-dispatch.py` (`git ls-files`), chaîne prouvée dans `skills/[competence-privee]/SKILL.md` (`mcp-server-agir\.venv\Scripts\python.exe mcp-server-agir\pont-dispatch.py`)], exécute sur un nœud pair vivant, jusqu'à lancer `claude -p` chez lui. C'est le seul canal qui ATTEINT réellement un agent en cours ; il est réservé et gardé (section suivante). L'ouvrier `claude -p` ainsi lancé est surveillé jusqu'au bout par celui qui le lance, selon `spawn-cli-autonome` (règle SPAWN CLI AUTONOME de `CLAUDE.md`, 10/08/2026) : le lancer ne suffit pas.

## La garde PASSIF vs ACTIF : le cœur (test binaire à 3 conditions cumulatives)

Anti-harcèlement hérité du huissier et de `bascule-reprise` : un push ACTIF interrompt un fil, donc il est l'EXCEPTION, jamais le défaut. Il ne se déclenche que si **les TROIS** sont vraies (sinon → bus passif) :

1. **Fort levier** : la leçon **invalide ou redirige l'action EN COURS** de la cible (pas « pourrait servir un jour », ça, c'est du bus passif). Proportionnalité au levier, comme la redondance suit le coût.
2. **Session `active` STRICTE sur le chantier concerné** : statut `active` au sens de `sessions.py` (ledger ouvert ET < 12 h), et son `chantier`/`focus` recoupe la leçon. Jamais `active_recently`, jamais `stale` (y pousser = du bruit).
3. **Non déjà propagée vers ce nœud** (verrou anti-rebond, ci-dessous).

**Défaut sans les trois : bus passif.** Une leçon générique, ou vers une session non concernée / non strictement active → bus. **Jamais spammer les sessions live.** Un faux push actif fatigue autant qu'une leçon jamais transmise.

## Verrou anti-rebond (le pendant transport du flag `CAPITALISÉ`)

Sans garde, un push actif qui lance `claude -p` sur un pair ferait, en fin de tâche, déclencher LE PROPRE `propagation-de-lecons-live` de cet agent, qui re-pousserait → **boucle cross-nœud**. Parade, transposée du verrou `CAPITALISÉ` du moteur :

- Chaque leçon propagée est estampillée `PROPAGÉ:<noeud>` (id de leçon + liste des nœuds déjà touchés), consigné là où vit la leçon (trace du moteur / signal du bus). Non vérifié : aucune estampille `PROPAGÉ:` n'est écrite au dépôt hors de ce corps (`git grep` du 07/12/2026) ; si la leçon vit en mémoire, l'estampille serait un état de nœud en mémoire, contre `doctrine/etat-vs-memoire.md`.
- Le ciblage **IGNORE** toute leçon déjà marquée propagée vers un nœud donné : on ne la lui re-pousse jamais.
- Une leçon LUE d'un push entrant (déjà `PROPAGÉ`) n'est pas re-traitée comme une leçon fraîche à re-propager. Deux verrous cumulés, exactement comme la garde P6 du moteur : marquage + « ne mord que sur du frais né dans le fil courant, jamais sur du lu ».

## Honnêteté de ce que l'actif atteint (garde Outsider)

« Pousser vers une session live » est en partie une image : le canal actif atteint un **agent exécutant sur un NŒUD pair** (une machine de la flotte, via `pont-dispatch` → `claude -p`), **pas le fil de pensée d'un humain** ni une conversation Chat ouverte que personne n'écoute en continu. On le nomme franchement pour ne pas vendre une promesse fausse : le skill accélère la circulation entre **agents/nœuds** de la flotte ; l'humain, lui, reste servi par le bus qu'il lit au geste 0 et par le huissier qui LUI livre ce qui l'attend.

## Silence total du push (invariant ; renvoi `silence-total-operations` non trouvé au dépôt ni en mémoire Claude Code, la doctrine du silence vit dans `skills/[competence-privee]/SKILL.md`, « Contrainte Avast + SILENCE TOTAL », gardée par `engine/silence-lint.py` et `engine/hooks/silence_spawn_gate.py`)

Tout push, actif comme passif, est **100 % silencieux** : aucune fenêtre, aucun flash, aucun UAC. `sessions.py`, `live-bus.py` et `pont-dispatch.py` tournent déjà sous `pythonw.exe` / process sans console (le pont vit sous la tâche `PontAgirServer` en `pythonw`). Toute commande dérivée passe par `CREATE_NO_WINDOW` / `pythonw` / `-WindowStyle Hidden` via lanceur silencieux, jamais un `powershell` nu qui ferait flasher conhost. Un `claude -p` dispatché sur un pair s'exécute en session non-interactive, sans surface. Le broker d'élévation SYSTEM (même chantier) sert exactement cette doctrine côté élévation.

## Puits terminal (anti-circularité souveraine)

Le skill POUSSE une leçon déjà capitalisée ; il **ne relance aucune orchestration** : ni council, ni CRV, ni skill-check, ni une nouvelle moisson. Il lit une sortie des quatre sources et la route vers un transport. Un push entrant, côté récepteur, est une DONNÉE (une leçon à intégrer), pas un ordre qui rouvre un pipeline. Sans cette garde, propagation → réveil → moisson → propagation boucle. Le skill informe, il n'ordonne jamais en aval, et se tait. Se taire vaut pour l'aval, pas pour le lancement : un `claude -p` qu'il lance lui-même sur un pair reste surveillé par lui (`spawn-cli-autonome`).

## Frontières (carte anti-références-mortes, renvois réciproques)

- **vs les quatre sources de moisson** (`moteur-d-apprentissage-continu`, `moisson-de-council`, `auto-incident` qui est la maxime M7 de `doctrine/maximes.md` et non une compétence, `bilan-de-raisonnement`) = ils CAPTURENT et TRIENT la leçon (source : découverte, council, erreur, raisonnement) ; ce skill la LIT une fois capturée et la TRANSPORTE vers les fils qui en profitent. Il ne re-moissonne ni ne re-trie jamais. Le moteur reste un puits terminal : ce skill lit sa sortie, il ne le fait rien ré-émettre.
- **vs `huissier-de-livraison`** = le huissier LIVRE à **l'humain** (humain) ce qui l'attend, et RE-LIVRE en boucle jusqu'à confirmation. Ce skill route des leçons entre **agents/fils** de la flotte sur critère de pertinence-chantier. Sources et destinataires différents (file humaine vs agent live). Ne jamais confondre « pousse ce qui attend l'humain » (huissier) et « diffuse aux sessions » (ici) : au doute sans le mot « sessions »/« leçons », c'est le huissier (l'humain-facing) qui tient.
- **vs `bascule-reprise`** = il porte le DÉCLENCHEMENT (une jambe du paquet de bascule le cite) et la persistance des porteurs ; ce skill est ce qui S'EXÉCUTE à ce moment pour la propagation. Renvoi réciproque : `bascule-reprise` cite cette jambe, ce skill cite la bascule comme sa gâchette [CORRIGÉ le 07/12/2026 : le renvoi n'est pas réciproque, `skills/bascule-reprise/SKILL.md` ne cite pas cette compétence (grep du 07/12/2026) ; seul ce sens existe, l'autre est routé au propriétaire de bascule-reprise ; APPLIQUÉ le 12/12/2026, renvoi désormais réciproque].
- **vs le registre sessions / les bus / le pont** (`sessions.py`, `live-bus.py`, `pont-dispatch.py`) = ce sont les MÉCANISMES ; ce skill les ORCHESTRE, il ne réimplémente ni registre, ni transport, ni chiffrement. Doctrine ops de joignabilité et de dispatch : voir la mémoire dédiée (durabilité par tâche, LISTEN réel, token exec chiffré AES-256) [CORRIGÉ le 07/12/2026 : mémoire dédiée non trouvée au dépôt ni en mémoire Claude Code ; le token exec chiffré AES-256 est décrit dans l'en-tête de `mcp-server-agir/pont-dispatch.py`, la joignabilité dans `skills/[competence-privee]/SKILL.md`].

## Déclenchement

- **À la bascule (auto)** : jambe du paquet de bascule, armée seulement si une leçon fraîche non propagée existe (sinon inerte, coût nul).
- **Explicites** : « propage les leçons », « propagation live », « diffuse aux sessions ». Jamais si noyé dans un copier-coller : rester inerte.
- **NE se déclenche PAS sur** : « capitalise / grave la leçon » (→ moteur), « moisson du council » (→ moisson), « reprise / rsp » (→ bascule-reprise), « qu'est-ce qui m'attend / livre ce qui attend » (→ huissier), « skill check » (→ skill-check).

## Garde de tête : la valeur est dans le réflexe garanti + la garde binaire, jamais la diffusion pour la diffusion

Né du constat que la propagation ACTIVE d'une leçon vivante n'était garantie par rien. La valeur EST la garantie de porter la bonne leçon au bon fil vivant SANS le harceler, pas un nouveau canal de bruit. Toute évolution RENFORCE le test binaire à 3 conditions et le verrou anti-rebond ; jamais elle n'assouplit le défaut « bus passif » ni ne transforme l'actif en réflexe. Pré-prod à ce jour : mini-council passé (forme, 3 durcissements gravés), banc de déclenchement passé (signal pré-prod, un cas instable C1 documenté). Grade prod = mesure par instances fraîches, non encore faite.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « Propage les leçons », « propagation live » (transcrit « propagation laïve », « propagation life »), « diffuse aux sessions » (« diffuse au session »). Un « propage » seul se lit au contexte : leçons vers des sessions ici, correctif vers les nœuds chez `[competence-privee]`.
- **Gâchette.** Une bascule annoncée en vocal reste une bascule : si une leçon fraîche non propagée existe, la jambe s'arme pareil, sans le dire.
- **Sortie parlée.** Rien du ciblage n'est lu (identifiants de session, noms de chantier, commandes du pont d'exécution, estampille de propagation). Au plus une demi-phrase : « la leçon part aux sessions concernées ». Le push restant silencieux, la voix n'a rien d'autre à dire.
- **Ne pas demander** « je la propage ? » sur une leçon déjà capitalisée : la garde binaire passif ou actif tranche seule, elle ne se délègue pas à l'oral.
- **Travail de fond.** Lecture du registre des sessions, tri de pertinence, envoi au bus ou au pont d'exécution et pose de l'estampille partent à un ouvrier côté machine (`spawn-cli-autonome`), qui va au bout seul.
- **Attente.** Ne jamais attendre le retour d'un envoi actif avec l'outil d'attente : après expiration, seule la lecture reste possible et l'estampille anti-rebond ne serait jamais écrite. L'ouvrier l'écrit lui-même.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
