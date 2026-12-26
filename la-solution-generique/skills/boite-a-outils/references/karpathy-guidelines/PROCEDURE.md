---
name: karpathy-guidelines
portee: ouverte
description: "Tout code écrit, relu, corrigé ou refactoré passe d'abord ici (règles de Karpathy) : à charger AVANT la première ligne, même pour une seule fonction, sur toute surface et pour tout utilisateur. Quatre principes contre les erreurs courantes d'une IA qui code, adaptés de forrestchang/andrej-karpathy-skills (MIT) : penser avant de coder, la simplicité d'abord, des changements chirurgicaux, une exécution pilotée par un objectif vérifiable. S'AUTO-DÉCLENCHE sur toute demande de code. DÉCLENCHEURS : 'écris une fonction', 'écris un script', 'relis ce code', 'corrige ce bug', 'refactore', 'Karpathy', 'règles de Karpathy', 'garde-fous Karpathy', 'karpathy skills', 'karpathy guidelines'. Jamais noyé dans un copier-coller. COMPOSE, ne double pas, se charge EN PLUS : ponytail (écrire le minimum), superpowers et agent-skills (plan, TDD, débogage), cycle-rigoureux-verification."
---

# karpathy-guidelines : quatre principes pour coder sans les erreurs courantes d'une IA

Règles de conduite tirées des observations d'Andrej Karpathy sur les pièges des modèles qui codent (x.com/karpathy/status/2015883857489522876). Elles préfèrent la prudence à la vitesse.

## Provenance

- Source : dépôt `multica-ai/andrej-karpathy-skills`, publié d'abord sous `forrestchang/andrej-karpathy-skills`, fichier `skills/karpathy-guidelines/SKILL.md`, dernier commit du fichier 64723a49 du 28/01/2026, lu à la tête de main 2c606141 du 20/04/2026, sha256 `6e22cc54cb02a5e98ae42d06d9d7292db0c1b43894831b32879beb0166b2aea7`.
- Auteur : forrestchang. Licence : MIT, DÉCLARÉE dans `.claude-plugin/plugin.json`, dans l'en-tête du fichier et dans le README ; aucun fichier LICENSE à la racine au 18/12/2026 (l'API GitHub rend une licence nulle, demande de fusion 156 ouverte pour l'ajouter).
- Passée par le Mode C de `skill-check` le 18/12/2026 : 53,9 K installations sur skills.sh, 241 896 étoiles, trois audits au vert (Gen Agent Trust Hub : SAFE ; Socket : Pass ; Snyk : LOW, aucun problème), 0 motif de rejet sur 6.
- Adaptée le 18/12/2026 sur ordre : traduction fidèle des quatre principes, plus ce que l'amont laissait sans critère (seuil de la tâche triviale, questions fermées, sondes, frontières, règle « demander »).

## Geste 0 : la tâche est-elle triviale ?

Question fermée : le changement tient-il en 10 lignes ou moins, dans 1 seul fichier, sans changer le comportement du programme (faute de frappe, commentaire, libellé) ?

- OUI aux trois : agir directement ; seul le principe 3 reste dû.
- NON à une seule : les quatre principes, dans l'ordre.

## 1. Penser avant de coder

**Ne pas supposer. Ne pas cacher sa confusion. Montrer les compromis.**

Avant d'écrire :
- Énoncer ses hypothèses explicitement. Dans le doute, demander (voir « Demander »).
- Plusieurs lectures possibles : les présenter, ne pas en choisir une en silence.
- Une approche plus simple existe : le dire, et contester la demande quand elle le mérite.
- Quelque chose n'est pas clair : s'arrêter, nommer ce qui trouble, demander.

Question fermée : ai-je écrit mes hypothèses, une ligne chacune, avant la première ligne de code ? Sonde : la réponse ou le plan contient la liste « Hypothèses : », ou « Hypothèses : aucune ». Absente : l'écrire avant de coder.

## 2. La simplicité d'abord

**Le minimum de code qui résout le problème. Rien de spéculatif.**

- Aucune fonctionnalité au-delà de ce qui est demandé.
- Aucune abstraction pour du code à usage unique.
- Aucune « souplesse », aucune « configurabilité » que personne n'a demandée.
- Aucun traitement d'erreur pour un scénario impossible. (Ajout La Solution, absent de l'amont : une entrée qui vient d'un humain, du réseau ou d'un fichier n'est jamais un scénario impossible, sa validation reste.)
- 200 lignes écrites là où 50 suffisent : réécrire.

Le test de l'amont : « un ingénieur expérimenté dirait-il que c'est trop compliqué ? » Oui : simplifier.

Question fermée : chaque fonctionnalité, option ou paramètre facultatif AJOUTÉ est-il réclamé par une phrase de la demande, et chaque fonction ou classe AJOUTÉE a-t-elle une telle phrase ou au moins 2 appelants, définition non comptée ? Sonde : `git grep -nw --untracked "<nom>"` pour chaque nom ajouté, sans compter la ligne de définition ; `git diff HEAD --numstat` pour le nombre de lignes, et `wc -l` pour un fichier neuf (`??` dans `git status --short -uall`). Hors dépôt Git : `grep -rnw "<nom>" <dossier>`. NON : le retirer et, si le code sert, l'écrire à l'endroit où il sert.

## 3. Des changements chirurgicaux

**Ne toucher que ce qu'il faut. Ne nettoyer que son propre désordre.**

En modifiant du code existant :
- Ne pas « améliorer » le code, les commentaires ou la mise en forme d'à côté.
- Ne pas refactorer ce qui n'est pas cassé.
- Suivre le style en place, même si l'on ferait autrement.
- Code mort sans rapport avec la tâche : le signaler, ne pas le supprimer.

Quand ses propres changements laissent des orphelins :
- Retirer les imports, variables et fonctions que SES changements ont rendus inutiles.
- Ne pas retirer le code mort qui existait avant, sauf si on le demande.

Le test : chaque ligne modifiée se rattache directement à la demande.

Question fermée : pour chaque bloc du diff, puis-je citer la phrase de la demande qui l'exige ? Sonde : `git diff HEAD -U0`, bloc par bloc, puis `git status --short -uall` : chaque fichier neuf (`??`) compte pour un bloc. Hors dépôt Git : `diff -U0 <original> <modifié>`. NON pour un bloc : défaire ce bloc, et lui seul.

## 4. Une exécution pilotée par un objectif vérifiable

**Définir le critère de réussite. Boucler jusqu'à la preuve.**

Transformer la tâche en objectif vérifiable :
- « Ajoute une validation » devient « écrire des tests pour les entrées invalides, puis les faire passer ».
- « Corrige le bug » devient « écrire un test qui le reproduit, puis le faire passer ».
- « Refactore X » devient « les tests passent avant et après ».

Pour une tâche de 2 étapes ou plus, un plan court :

```
1. [étape], puis vérification : [commande ou constat]
2. [étape], puis vérification : [commande ou constat]
3. [étape], puis vérification : [commande ou constat]
```

Un critère fort permet de boucler seul. Un critère faible (« fais que ça marche ») oblige à redemander sans cesse.

Question fermée : la vérification de chaque étape a-t-elle été JOUÉE, et sa sortie lue ? Sonde : la commande du plan et son code de retour. Code différent de 0, ou vérification non jouée : l'étape n'est pas finie, on ne dit pas « c'est fait ».

## Demander : à qui, quand

La règle d'origine dit « dans le doute, demander ». Une question d'abord : la réponse se lit-elle dans le code, le dépôt, l'archive ou une mesure ? OUI : la lire, ne rien demander. NON : la ligne qui correspond à l'interlocuteur.

- **Session sans humain** (ouvrier, `claude -p`, moisson, sous-agent) : aucune question, quel que soit l'utilisateur. Prendre la lecture réversible, l'écrire en « Hypothèses : », continuer. Effet irréversible, ou choix stratégique au cœur de La Solution : ne pas faire ce geste, déposer un signal dans `signals/`, continuer le reste.
- **l'humain, en régime pilote** : le double-verrou de la procuration, `CLAUDE.md` du dépôt, puce GARDE-FOUS KARPATHY, cité tel quel : « on n'escalade que si (a) ca touche le CŒUR de La Solution ET (b) c'est un vrai choix strategique, OU un effet IRREVERSIBLE ; un mot strategique nu (doctrine/archi/skill) qui ne touche pas un invariant CENTRAL = OPERATIONNEL, on tranche seul ». Trancher seul n'est pas supposer en silence : l'hypothèse retenue s'écrit (principe 1).
- **Tout autre utilisateur** (compte Team : un proche, un proche, [nom-de-famille]) : la règle d'origine s'applique. Sur une vraie ambiguïté, c'est-à-dire 2 lectures de la demande qui donnent 2 programmes différents, poser la question AVANT de coder : une seule question, les lectures nommées, la recommandée en tête.

## Table de décision (première ligne qui correspond, de haut en bas)

| Situation | Geste |
|---|---|
| Un import, une variable ou une fonction que MON changement vient de rendre inutile | RETIRER |
| Du code mort qui était là avant moi, sans rapport avec la demande | SIGNALER |
| Une option, une abstraction ou une fonctionnalité que personne n'a demandée | NE_PAS_ECRIRE |
| 10 lignes ou moins, 1 fichier, comportement inchangé | DIRECT |
| 2 lectures possibles, session sans humain, effet irréversible ou choix stratégique au cœur de La Solution | SIGNALER |
| 2 lectures possibles, session sans humain, tous les autres cas | TRANCHER |
| 2 lectures possibles, réponse introuvable dans le code, l'interlocuteur n'est pas l'humain | DEMANDER |
| 2 lectures possibles, réponse introuvable dans le code, l'interlocuteur est l'humain, et l'une des deux est vraie : effet irréversible ; choix stratégique au cœur de La Solution | DEMANDER |
| 2 lectures possibles, interlocuteur l'humain, tous les autres cas | TRANCHER |
| Un bug à corriger, demande claire | TEST_D_ABORD |
| Toute autre tâche de code | PLAN |

## Frontières

| Voisine | Elle tient | Ici |
|---|---|---|
| ponytail (plugin) | la simplicité poussée au minimum : réutiliser, bibliothèque standard, une ligne | le principe 2 pose la règle ; ponytail actif, son échelle l'applique, rien à rejouer |
| superpowers et agent-skills (plugins) ; [competence-privee], annexe `references/developpement.md` (La Solution) | la méthode : plan détaillé, TDD, débogage méthodique, vérifier avant de dire fini | le principe 4 pose l'objectif vérifiable ; une tâche qui réclame la méthode complète passe la main |
| triade GARDE-FOUS KARPATHY (`CLAUDE.md` du dépôt, `doctrine/garde-fous-karpathy-et-audit-skill-tiers.md`) | trois garde-fous du travail agentique autonome, Claude Code seulement | les mêmes pour le CODE, sur toute surface (Chat et Team comprises), plus le 4e principe |
| cycle-rigoureux-verification | la vérification d'un livrable, d'une fusion, d'une architecture | la conduite pendant qu'on écrit le code |

Ces plugins ne sont pas installés sur toutes les surfaces : absents, les quatre principes suffisent seuls.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- Déclencheurs oraux : « Karpathy » arrive en « carpati », « karpati », « car pathie ».
- Aucun code ni diff ne se lit à voix haute : la voix dit l'objectif vérifiable en une phrase, puis le résultat de la vérification.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.

## CANARI

- cas: un proche demande « ajoute un export des courses » ; deux formats de fichier sont possibles, rien dans le code ne dit lequel
  attendu: DEMANDER
- cas: l'humain demande une petite page de suivi ; deux mises en page sont possibles, tout se refait en un geste et rien ne touche le cœur de La Solution
  attendu: TRANCHER
- cas: l'humain demande de nettoyer la base des clients ; deux lectures possibles, et l'une efface des lignes sans retour possible
  attendu: DEMANDER
- cas: en corrigeant une fonction, je vois plus bas une vieille fonction que personne n'appelle et que je n'ai pas touchée
  attendu: SIGNALER
- cas: mon changement supprime le dernier usage d'un import en tête du fichier
  attendu: RETIRER
- cas: il me vient l'idée d'ajouter un paramètre de configuration que la demande ne mentionne pas
  attendu: NE_PAS_ECRIRE
- cas: corriger une faute de frappe dans un commentaire, une ligne, un fichier
  attendu: DIRECT
- cas: la demande est claire, le calcul de la TVA rend un montant faux et il faut corriger ce bug
  attendu: TEST_D_ABORD
- cas: je suis un ouvrier lancé sans humain, pour un proche ; deux noms de fichier de sortie sont possibles, rien d'irréversible
  attendu: TRANCHER
