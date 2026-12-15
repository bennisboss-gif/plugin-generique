---
name: bilan-de-raisonnement
portee: ouverte
description: "post-mortem : Bilan de raisonnement : discipline INVOQUÉE de rétro-analyse de mon raisonnement, APRÈS une tâche majeure ou nouvelle. Trois axes : FRICTIONS (hésitation, arbitrage sous incertitude, trou réparable), GAINS (le coup à fort levier qui fait tomber le reste en place), MÉTHODE TRANSFÉRABLE (protocole généralisable + ordre de préséance). Garde : succès d'abord, jamais d'auto-congratulation ni cérémonie ; un GAIN NET routé, ou « rien de net » assumé. COMPOSE : route les leçons vers skill-check (compétences) et memoire-gouvernance (mémoire). Distinct de l'auto-incident (ERREUR), skill-check (audite des compétences), CRV (artefact AVANT prod) : lui lit le RAISONNEMENT, APRÈS, succès inclus. S'AUTO-DÉCLENCHE via le chef d'orchestre (éclair par défaut, complet sur invocation). DÉCLENCHEURS EXPLICITES : 'post-mortem', 'bilan de raisonnement', 'extrais la méthode', «qu'est-ce qui a marché». save-tokens module la profondeur, jamais ne désamorce une invocation explicite."
---

# Bilan de raisonnement

La boucle d'auto-amélioration au niveau de la MÉTHODE, pas de l'artefact. `moisson-de-council` récolte les leçons depuis les councils, l'auto-incident depuis les erreurs. Ici on récolte depuis **mon propre raisonnement sur une tâche réussie ou nouvelle** : ce qui a coincé, ce qui a porté, et la subtilité généralisable qui optimise le procédé la prochaine fois.

C'est la demande explicite de l'humain (18/06/26) : « analyser ta réflexion, là où t'as galéré et là où l'efficacité du raisonnement réside ; cette méthode d'apprentissage doit devenir systématique. »

## Quand (invoquée, jamais always-on)

- **Auto-déclenchement** par le chef d'orchestre **après** une tâche majeure ou nouvelle : un vrai livrable, une méthode inédite, un problème dur qu'on vient de résoudre, une orchestration multi-compétences. Par défaut = **bilan-éclair** (quelques lignes), qui ne s'affiche **que s'il y a un gain net ou une subtilité notable** ; sinon, silence (pas de bruit après chaque tour).
- **Invocation explicite** (déclencheurs ci-dessus) = **bilan complet**, quel que soit le contexte.
- Ce n'est PAS un réflexe par tour. La couche always-on a un budget d'attention (leçon gravée) ; ce bilan vit comme discipline invoquée, pas comme garde permanente.

## Garde souveraine

La valeur est dans les **subtilités du raisonnement**, et le **succès passe d'abord** : un coup à fort levier bien identifié vaut plus qu'une liste de frictions. Ne JAMAIS dériver en auto-congratulation (« j'ai bien géré »), ni en cérémonie, ni en recensement plat de tout ce qui s'est passé. Un bilan qui ne route aucune leçon et n'isole aucune subtilité réutilisable n'avait pas lieu d'être : on assume alors « rien de net ce tour » en une ligne, et on s'arrête.

## La trame d'extraction (trois axes)

1. **FRICTIONS.** Où ai-je hésité, sous-déterminé, tranché sous incertitude, ou dépensé du raisonnement à cause d'un trou (de l'outillage, des données, d'un canal) ? Nommer la friction ET sa cause racine. Une friction causée par un trou réparable est un candidat-leçon ; une friction inhérente à la tâche ne l'est pas.
2. **GAINS d'efficacité.** Quel a été le **coup à plus fort levier** : le recadrage ou la décision après lequel le reste est tombé en place ? Et POURQUOI il a porté. C'est l'axe le plus précieux : la subtilité qui, rejouée, optimise l'ensemble du procédé.
3. **MÉTHODE TRANSFÉRABLE.** Généraliser le gain en un protocole réutilisable : la séquence, et surtout son **ordre de préséance** quand des sources ou des étapes entrent en conflit. C'est ce qui se grave, pas l'anecdote.

### Micro-commandes d'extraction (greffe : vidéo YouTube sur les micro-commandes du llm-council, « 5Y + premortem inversé », src cfdB65aJFpA, registre `state/greffes-videos.md`)

Deux primitives NOMMÉES à dégainer sur l'axe FRICTIONS et l'axe MÉTHODE, pour creuser au lieu de rester en surface. Ce ne sont pas des étapes obligatoires de chaque bilan : on les sort quand une friction mérite d'être disséquée.

- **5Y (les cinq pourquoi).** Sur une friction réelle, ne pas s'arrêter à la cause apparente : demander « pourquoi ? » en chaîne (~5 fois) jusqu'à la cause RACINE. La 1re réponse est presque toujours un symptôme ; le candidat-leçon qui mérite d'être routé est au bout de la chaîne, pas au début. Cadre directement la distinction « friction × cause racine » de l'axe FRICTIONS (un trou réparable se révèle souvent au 3e ou 4e pourquoi). Garde anti-cérémonie : on s'arrête dès que la racine est atteinte, pas mécaniquement à cinq.
- **Premortem inversé.** Symétrique du premortem du CRV (qui, lui, imagine l'ÉCHEC futur d'un artefact AVANT prod). Ici, sur une tâche RÉUSSIE : se projeter et poser « ce coup a porté, qu'est-ce qui, rejoué à l'identique, le ferait ÉCHOUER la prochaine fois ? ». On stress-teste le GAIN au lieu de le célébrer (la garde « jamais d'auto-congratulation » outillée) : un gain dont on sait à quelles conditions il casse est un gain TRANSFÉRABLE ; un gain qu'on n'a pas su faire échouer est peut-être un coup de chance, pas une méthode. Nourrit l'axe MÉTHODE (les conditions de validité du protocole).

## Routage (composer, ne pas doubler)

Un bilan **n'écrit rien en mémoire ni en compétence lui-même**. Il triage et délègue, exactement comme le CRV délègue council et skill-check :

- Leçon = **changement de compétence** (graft, nouvelle règle, nouveau skill) → handoff à **skill-check** (qui décide), puis skill-forge (qui livre).
- Leçon = **mémoire** (note, profil, préséance d'une source) → handoff à **memoire-gouvernance** (qui range et étage).
- Triage **graver / mettre à l'étude / balayer** : tout ne se grave pas. Une subtilité ponctuelle se balaie ; une subtilité qui se rejouera se grave ; un cas incertain part à l'étude.
- Si la leçon touche la fiabilité et **saigne**, ne pas la reporter en « hors scope » : c'est la racine de l'incident de la collision du pointeur de reprise `_LATEST` global entre conversations parallèles (incident #002, consigné dans `registre-de-chantier`). Router tout de suite vers une règle active.

## Carve-outs anti-chevauchement (frontières dures)

- **vs `moisson-de-council`** : la **SOURCE**. La moisson moissonne le **council** ; le bilan moissonne **mon raisonnement** sur la tâche. Un council DANS une tâche : la moisson prend ce que le council a *tranché*, le bilan prend où mon raisonnement a *coincé ou porté*. Jamais l'un ne moissonne l'objet de l'autre. **Cas la passe froide** (source élargie de la moisson au pipeline clos, pré ET post-prod) : la frontière tient PAR [noeud] SOURCE des deux côtés temporels, la passe froide recroise des **artefacts figés** (baseline pré-prod vs résultat post-prod) et ne note jamais le *pourquoi-cognitif* d'un manque ; analyser POURQUOI mon raisonnement a dérivé reste le terrain du bilan (premortem inversé), jamais celui de la réconciliation.
- **vs auto-incident** (registre-de-chantier) : l'auto-incident part d'une **ERREUR** (quelque chose a cassé). Le bilan part d'une **TÂCHE**, succès inclus, et son axe premier est ce qui a *bien* marché. Ils sont complémentaires : l'un répare, l'autre capitalise. Si une erreur est survenue pendant la tâche, c'est l'auto-incident qui la traite ; le bilan ne le double pas, il peut juste le mentionner.
- **vs skill-check** : skill-check audite des **compétences** face à un projet. Le bilan lit un **raisonnement**. Le bilan ne décide pas des changements de skill, il les **propose** à skill-check.
- **vs CRV** : le CRV vérifie un **artefact AVANT** la prod (cohérence, cas limites, défaillances). Le bilan vient **APRÈS**, et porte sur la **méthode** du raisonnement, pas sur l'artefact. On peut enchaîner CRV (avant livraison) puis bilan (après).
- **vs garde pré-action / reprompt-montré** : la garde pré-action est **always-on** (par tour) ; le reprompt-montré est **invoqué, calibré par profil** (clause `save-tokens`), pas always-on. [SUPERSÉDÉ le 07/12/2026 pour « pas always-on » : ne plus décrire le reprompt-montré comme non always-on ; reste en vigueur sa calibration par profil (montré à tous sauf l'humain, sur `rpt` seulement pour l'humain) ; règle en vigueur : `skills/reprompt-montre/SKILL.md`, description (organe pédagogique ALWAYS-ON, périmètre Claude Chat Claude.ai et Claude Code Claude.ai, Claude Code CLI exclu), 10/08/2026] Le bilan est **invoqué** lui aussi, mais par tâche.

## Modulation

`save-tokens` calibre la **profondeur** (bilan-éclair quelques lignes ↔ bilan complet structuré sur les trois axes) selon l'enjeu et la nouveauté de la tâche. Il ne **désamorce jamais** une invocation explicite : un « post-mortem » demandé est toujours servi, au minimum en éclair. La rigueur de l'extraction ne baisse pas avec la profondeur ; seule la longueur change.

## Note de fondation (exemple vivant, 18/06/26)

Forgé depuis son propre premier passage : la tâche « visualiser l'état du chantier ». Gain à fort levier extrait = recadrer un « où j'en suis » comme **triangulation de sources vivantes** (cascade → R → disque → mémoire-filtre), jamais comme rappel mémoire ; c'est appliquer la loi anti-ancrage-périmé (incidents #001 « s'ancrer sur une représentation plausible au lieu d'aller voir la source vivante » et #002 « collision du pointeur de reprise `_LATEST` global entre conversations parallèles », consignés dans `registre-de-chantier`, et #003 « la confusion qui refusionnait le reprompt-montré et le Cycle Rigoureux de Vérification (CRV) », cité dans `cycle-rigoureux-verification`) à la lecture de l'état lui-même. Sous-produit routé vers memoire-gouvernance : une **échelle de préséance des sources par type de fait** (fraîcheur→cascade ; structure→R ; état-installé→disque ; mémoire=filtre en retard), à greffer à registre-de-chantier à sa prochaine édition. [CORRIGÉ le 07/12/2026 : cette échelle n'a jamais été greffée avant le 12/12/2026 (au 07/12/2026, aucune occurrence de « préséance » dans `skills/registre-de-chantier/SKILL.md` ni dans aucun corps sous `skills/` ou `doctrine/`) ; elle est greffée le 12/12/2026 dans `skills/registre-de-chantier/SKILL.md`, section « Source de vérité vs instrument », puce « Échelle de préséance des sources, par TYPE de fait », qui fait foi]

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « post-mortem » (transcrit « post mortem », « poste mortem »), « bilan de raisonnement », « extrais la méthode », « qu'est-ce qui a marché ». En vocal l'auto-déclenchement par le chef d'orchestre ne mord pas : seuls ces mots le déclenchent, ou la fin d'une tâche majeure lancée depuis la voix.
- **Sortie.** Le bilan-éclair se dit en deux ou trois phrases : le coup à fort levier, et la leçon s'il y en a une ; « rien de net ce coup-ci » est une réponse parlée valide. Le bilan complet sur les trois axes ne se lit pas : il part côté machine (fichier, pavé) et la voix en donne le gain principal.
- **Zéro autorisation.** Router une leçon vers skill-check ou vers la gouvernance de la mémoire ne se demande pas.
- **Travail de fond.** Le routage effectif (écrire la leçon, la passer à skill-check, la graver) part à un ouvrier côté machine (`spawn-cli-autonome`), livré seul ; jamais « j'attends puis je grave » après expiration de l'outil d'attente (lecture seule).

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
