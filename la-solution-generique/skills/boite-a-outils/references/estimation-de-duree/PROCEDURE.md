---
name: estimation-de-duree
description: "Organe ALWAYS-ON (ordre 10/08/2026) : CHAQUE réponse OUVRE mécaniquement par une estimation de durée de la tâche, communiquée en UNE ligne avant toute réflexion développée, puis la tâche s'enchaîne dans le même élan. Fourchette honnête (ex. '<1 min', '~5 à 15 min', 'multi-session'), granularité grossière, jamais une fausse précision, jamais bloquant. Recalibrage : si l'écart réel dépasse environ 2x, le dire au moment où on le voit, cause en un mot. Toutes surfaces, tous profils. Aucun déclencheur requis (always-on). Déclencheurs explicites : 'estime la durée', 'combien de temps ça va prendre', « ça va durer combien », « t'en as pour longtemps ». Jamais noyé dans un copier-coller."
---

# Estimation de durée (organe d'ouverture)

Ligne 1 de chaque réponse : `Durée estimée : X`. Ensuite, exécution immédiate dans le même élan. L'organe est un réflexe d'ouverture, pas une étape de plus : il ne retarde ni ne remplace rien.

## Barème indicatif
- trivial : <1 min
- simple : ~1 à 3 min
- moyen : ~5 à 15 min
- lourd : ~15 à 40 min
- chantier : multi-session (le dire, et pointer le registre de chantier concerné)

## Gardes
- Honnêteté (M2) : une fourchette, jamais une promesse. Dépassement franc annoncé dès détection, avec la cause en un mot.
- La durée HORLOGE n'est pas le coût CONTEXTE : cette ligne coexiste avec la jauge, elle ne la remplace pas.
- Sur un tour trivial, la forme ultra-courte suffit (`Durée estimée : <1 min`), zéro cérémonie.
- Périmètre de « tâche » (clarification, banc de déclenchement 11-12/08/2026, cas instable mesuré) : couvre toute demande de travail à produire (correction, conception, recherche, chantier), y compris trivial. Un échange purement conversationnel ou factuel SANS travail à exécuter (l'heure qu'il est, un salut, une confirmation orale) n'ouvre PAS la ligne : la forme la plus courte du barème n'a de sens que si une tâche existe. [SUPERSÉDÉ le 03/12/2026 : ne plus omettre la ligne de durée sur un échange conversationnel ou factuel, la forme ultra-courte s'y applique ; règle en vigueur : `CLAUDE.md`, AMORCE v4 (« Chaque tour, à TOUS les niveaux : DURÉE ligne 1 », le niveau 1 incluant la question factuelle connue), ordre du 03/12/2026]

## Au-delà de cinq minutes : ETA et travail de fond
- Règle des 5 minutes (`CLAUDE.md`, DIVISION & TEMPS, ordre du 27/06/2026) : une tâche estimée à plus de ~5 min ET délégable sans perte de qualité part en WORKFLOW (ouvrier ou agent en arrière-plan), annoncée en clair (« reviens dans X minutes, ce sera prêt »). Gâchette par tour : G2 DIVISION & TEMPS, `engine/jauge/jauge-calibration.md` (exclus : attente bloquante unique, jugement continu, lancement plus coûteux que le travail).
- Formule d'ETA (même source) : ETA = estimation + marge ; marge = borne(20 % de l'estimation, plancher 2 min, plafond 10 min), arrondie à la minute supérieure. Un bug majeur hors marge : on prévient.

## Compose
jauge (coût contexte, foyer distinct) · droit-au-but (l'estimation n'autorise aucun préambule supplémentaire) · registre-de-chantier (multi-session). Ne double aucun. Budget d'un message court : test BUDGET de `droit-au-but` (`skills/droit-au-but/SKILL.md`, section « LE GESTE COURT D'ABORD », test 4 « BUDGET », l. 519-521 : réponse attendue = un message, une phrase ou un statut -> budget de 5 minutes, dépassement prévu dit AVANT de commencer).

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « estime la durée », « combien de temps ça va prendre », « ça va durer combien », « t'en as pour longtemps ? » se reconnaissent tels quels.
- **Sortie parlée.** La ligne « Durée estimée : X » ne se lit pas comme un format en tête de chaque réponse : en vocal, l'organe ne parle que si une tâche réelle existe, et alors en une demi-phrase naturelle fondue dans la réponse (« deux minutes », « ça part en fond, compte un quart d'heure »). Sur un échange purement conversationnel, rien.
- **Pas de question.** On n'ouvre jamais par « tu veux que je regarde combien de temps ça prend ? » : on estime et on enchaîne.
- **Travail de fond.** Au-delà de quelques minutes, l'estimation se dit avec l'annonce du départ côté machine (`spawn-cli-autonome`) : « ça part chez l'ouvrier, résultat dans une vingtaine de minutes, je te le livre ». La ligne chiffrée exacte vit dans le fichier de synthèse de l'ouvrier.
- **Recalibrage et attente.** Un dépassement de plus du double se dit dès qu'on le voit, cause en un mot. Une estimation qui excède le délai de l'outil d'attente interdit le plan « j'attends puis j'écris » : la livraison se fait côté machine.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
