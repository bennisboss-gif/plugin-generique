---
name: bascule-reprise
description: "rsp, bsp, reprise sans perte : Bascule propre et reprise sans perte quand une conversation devient lourde (longueur, compaction survenue, perte de fil) : signaler et insister pour basculer ; assembler un paquet de reprise exhaustif (décisions validées, contraintes permanentes, tâches en attente, chemins et état des artefacts, instructions perdues à la compaction, narratif porteur, pièces jointes) ; le stocker en transitoire à déclenchement étroit ; reprendre sans omission ; élaguer une fois la reprise livrée ET validée. Persistance des binaires porteurs par canal réseau chiffré. S'AUTO-DÉCLENCHE : continuité menacée, reprise de projet, restauration de fichiers porteurs ('restaure', 'récupère la dernière version'). DÉCLENCHEURS EXPLICITES (forcer une reprise sans perte, tous profils, jamais si noyés dans un copier-coller) : 'reprise complète', 'reprise sans perte', 'rsp' (entrant) ; 'bascule sans perte', 'bsp' (sortant)."
---

# Bascule & Reprise

> Déplacé de la description le 03/12/2026 (déclencheurs en tête de description, plafond de 1024 octets UTF-8, sonde `python engine/sonde_description_octets.py --seulement bascule-reprise`) : « `(tar.gz + openssl AES-256, double hébergeur, sha256, liens rafraîchis à chaque bascule)` »

Quand une conversation devient lourde au point que la continuité est menacée (longueur, état accumulé, compaction déjà survenue, signe de perte de fil), ne pas subir la compaction automatique : organiser une bascule propre. Elle complète la compaction, elle ne la remplace pas : elle ajoute la fiabilité qui manque.

## Retrouver le fil avant de demander (réflexe, à dégainer en premier)

Quand un message s'appuie sur du contexte d'avant qui n'est PAS sous la main (« vérifie », « on reprend », « la version / le truc dont je parlais », renvoi à une décision passée) : ne pas demander « quoi ? » d'emblée. Chercher d'abord, demander en dernier recours. Économise les allers-retours et les tokens. Leçon d'un raté réel (06/2026) : « vérifie » traité comme sans contexte alors que le référent était le dernier message de la conversation précédente.

**Portillon, les trois à la fois, sinon ne rien chercher :** (1) signal de continuité, ou « tu devrais le savoir » ; (2) référent absent du contexte courant ; (3) non résoluble par la mémoire injectée ni par le profil-(nom). Une simple question neuve, sans renvoi au passé → ne rien chercher.

**Ordre des sources (ordre du 10/08/2026 : La Solution d'abord, TOUJOURS ; la plateforme en tout dernier recours).** On s'arrête dès qu'un étage rend le référent en VERBATIM, daté, sans rien de plus frais connu (bus, tour plus récent). Ce que le tour 1 du régime a déjà lu (`lire_bus`, `dernier_handoff`, `dernier_forward`, cf. `regime-projet`) se RÉUTILISE, on ne le rappelle pas. Chantier nommé : commencer à l'étage 1.
0. *Chantier non nommé (« vérifie » seul) : le dernier échange archivé porte-t-il le référent ?* `dernier_forward` avec `surface='chat'` depuis Claude Chat, `'all'` sinon (`n` = 1, puis 2 quand la queue du premier ne porte pas le référent, jamais 5, cf. `regime-projet` ; valeurs lues au schéma de l'outil le 07/12/2026, en cas d'écart le schéma gagne). Le rendu ne vaut que si la session rendue n'est ni la mienne ni celle d'un ouvrier, appartient à la même personne et porte un tour qui répond au signal reçu. Oui : agir, sous la réserve de l'étage 3 sur la queue d'un fil Chat. Non, ou outil absent : étage 1 (sur un poste qui a le dépôt, par `reprise.sh`).
1. *Le chantier est-il nommé, ou reconnu à l'étage 0 ?* Oui : `dernier_handoff(chantier)` (sur un poste qui a le dépôt : le fichier que pointe le champ `latest` de `handoffs/<chantier>/_LATEST.json`, ou `bash doctrine/reprise.sh <chantier>`, qui rend handoff, sessions et signaux en un appel), puis `lire_bus` avec `minutes` = âge du handoff (plafond 1440 ; au-delà, étage 2) pour ce qui lui est postérieur. Nom de chantier approximatif (l'appel rend vide) : le résoudre par le bus ou par l'étage 2. Le handoff rendu ne porte pas la session que nomme la phrase de reprise : il est d'AVANT la bascule, relire sur origin/main (section « Le handoff rendu juste après une bascule »). Un handoff ne fait autorité que CONFIRMÉ à jour : ce contrôle porte sur sa DATE seule, jamais sur un ré-audit de son contenu (REPRISE EXPRESS : handoff à jour = confiance entière) ; périmé, il est dominé par plus frais que lui. Non : étage 2.
2. *Ai-je un mot du SUJET ?* Oui : `chercher_archive` (`requete`, `scope='all'`), puis `lire_transcript` sur la `key` du meilleur résultat (sur un poste qui a le dépôt : `python work/archive-conversationnelle/search.py "<mots du sujet>" --scope all`). Une recherche qui ne se déclare pas exhaustive n'a pas conclu : relance profonde AVANT l'étage 3 (pièges : `rappel-archive`, « Garde inter-espaces »). Transcript d'un fil Chat : même réserve de l'étage 3 sur sa queue. Non : étage 3.
3. *Rien aux étages 0 à 2 ?* Alors seulement `recent_chats` puis `conversation_search`, selon la liste ci-dessous. Leur rendu est un INDICE (dans un Projet, ils sont bornés au Projet en silence) : un vide n'y prouve aucune absence. *Cas de la queue d'un fil Chat*, seule entrée à l'étage 3 sans échec des étages 0 à 2 (constaté le 07/12/2026, consigne `pousser_tour` du connecteur : l'archive reçoit chaque échange au début du tour SUIVANT, donc le dernier échange d'un fil non clos peut lui manquer ; Claude Code, lui, s'archive par crochet) : quand le référent est « le dernier message », ou que le signal ne nomme aucun sujet (« vérifie » seul), et que le fil rendu à l'étage 0 ou lu aux étages 1 et 2 est un fil Chat, le dire en une ligne avec la date du dernier tour archivé, puis UN seul `recent_chats` du plus récent (n=1) pour comparer les dates à la minute, ou à défaut les queues elles-mêmes (dans un Projet ce tir est borné au Projet : un vide n'y prouve rien et se dit dans la même ligne). Rien de plus frais que l'archive : on s'arrête sur l'archive. Plus frais : le référent est la queue de ce `recent_chats`, lue à rebours, et l'archive ne vaut plus que comme contexte. Sur Claude Code ces deux outils n'existent pas : étage sauté, le dire en une ligne.
4. *Toujours rien ?* UNE question précise à l'utilisateur, en citant ce qui a été fouillé. Session sans humain (ouvrier) : déposer un signal (`signals/`) qui cite ce qui a été fouillé, puis continuer le reste ou clore par un handoff, jamais d'attente.

Entre deux sources qui divergent, la date la plus fraîche gagne quel que soit l'outil, à complétude égale : un extrait ou un résumé plus frais ne renverse pas un verbatim, il oblige à aller lire le verbatim plus frais qu'il signale. La note mémoire retarde et reste un filet. Dans tout ce corps, « cascade » sans jeton se lit « Ordre des sources » entier, jamais la plateforme seule. **Surface sans les outils La Solution** (connecteur absent, conversation vocale) : le dire en une ligne, et la liste ci-dessous redevient le premier geste, avec ses gardes, décrites plus bas dans cette section (lag d'index, résumés amputés, borne du Projet). **Surface sans les outils de la plateforme** (Claude Code, ouvrier) : les étages 0 à 2 sont le plafond, puis l'étage 4. Corps de la recherche d'archive : `rappel-archive` ; hiérarchie des recherches : `fraicheur-multi-source`, clause « carte avant le terrain ».

[SUPERSÉDÉ le 10/08/2026 comme PREMIER geste : la liste qui suit est le mode d'emploi de l'étage 3 de l'« Ordre des sources » ci-dessus ; elle ne redevient le premier geste que sur une surface sans les outils La Solution] **Recherche étagée, du moins cher au plus cher, on s'arrête dès qu'on trouve :**
1. `recent_chats` décroissant, **premier tir sur le top 3** (un seul appel) [SUPERSÉDÉ 10/08 comme premier geste : premier tir de l'étage 3 seulement] : le référent d'un signal de continuité est presque toujours dans la 1re, 2e, à la rigueur 3e conversation la plus récente. Lire d'abord la QUEUE (dernier message), puis remonter à rebours dans l'extrait, c'est là que vit le référent.
2. **Mots-clés, ENSUITE** : si le top 3 à rebours n'a pas suffi, ou pour pointer un message plus profond dans une conv, lancer `conversation_search` avec les mots du SUJET (jamais « vérifie / hier » : l'acte, pas le contenu). L'à-rebours sur le top 3 est le primaire, les mots-clés le complètent. [SUPERSÉDÉ 10/08 comme premier geste : primaire à l'étage 3 seulement] (Un mot de contenu déjà en main peut accompagner le top 3 pour gagner un tour ; sur « vérifie » seul, il n'y en a pas → récence seule.)
3. Manqué dans le top 3 → élargir en paginant vers les ~30 plus récentes.
4. Au-delà des 30 : seulement si l'utilisateur dit « tu devrais savoir » → proposer d'aller plus loin, jamais d'office (coût).

**Double usage (né du raté du 06/2026).** Cette recherche sert DEUX réponses d'un coup : elle retrouve *quoi* (le référent) ET elle révèle *qui* était actif sur le fil retrouvé, ce qui corrobore l'identité côté `[competence-privee]`. Même recherche, deux réponses.

**À rebours : largement faisable (rectifié, l'avais sous-estimé).** Récence décroissante (top 3 newest-first) + queues des extraits (les messages récents de chaque conv remontent) + ciblage par mots-clés pour le plus profond = on remonte bien le fil. Le seul non-primitif est un curseur message-par-message déterministe dans UNE seule conv, rendu inutile par queue + mots-clés. Je travaille sur des **extraits**, pas un transcript intégral : l'à-rebours est reconstruit, pas un curseur. **Borne réelle :** recherche limitée au périmètre projet (conversations du même projet, ou hors-projet, selon où l'on se trouve).

**Calibrer la vérification au doute RÉEL (gravé le 18/06/26).** Le réflexe ci-dessus retrouve le fil ; il ne se RE-déclenche pas sur ce qui est déjà établi. Plein effort de recherche et de vérification si la source est incertaine, divergente ou concurrente ; **LEAN si elle est DÉJÀ confirmée vivante dans le tour courant**. À la reprise, le défaut est UN tir top-3 à rebours (ci-dessus) [SUPERSÉDÉ 10/08 : le défaut est UN tir de l'étage 0 ou 1 de l'« Ordre des sources » ; le calibrage LEAN reste entier], on s'arrête DÈS qu'on trouve, on ne re-cascade pas et on ne re-délibère pas l'établi. La sur-vérification d'une source déjà confirmée est un COÛT, pas une vertu : c'est la sur-application de la garde pré-action (maxime M2) que ce calibrage corrige (M2 reste plein effort sur l'incertain ; ici on borne l'effort sur le certain). Compose avec `save-tokens` (analyse ↔ risque), la jauge de dégradation, et le dosage du CRV. But : gagner du temps de raisonnement SANS rien perdre en qualité.

**Défauts plateforme prouvés, le réflexe qui mord (gravé le 21/06/26).** Le council persistance a démontré, preuve à l'appui, DEUX trous MATÉRIELS de la couche plateforme qu'aucun usage ne compense, et dont la cascade doit se méfier par doctrine. C'est le versant DISCIPLINE ; `journal-de-bord` en est le versant INFRA (un log que j'écris est complet et présent à la seconde où je l'écris). Les deux, jamais l'un à la place de l'autre.
- **Lag d'index sur la dernière conv.** `recent_chats` peut ne PAS contenir la conversation la plus récente (index asynchrone en retard, prouvé : un filtre `after=<heure>` a renvoyé vide alors que la conv existait). Donc le top 1 à rebours n'est pas forcément le fil le plus récent RÉEL. RÉFLEXE : cross-checker l'horodatage du top 1 contre l'heure COURANTE ; sur un chantier actif où l'utilisateur enchaîne les sessions, un écart suspect = DOUTER qu'une conv plus fraîche manque, le dire, et ne bâtir qu'après l'avoir levé (réclamer le verbatim au besoin), jamais foncer sur le premier résultat. Raté réel du soir même : top 1 daté pris pour le plus récent sans cross-check temporel.
- **Résumés amputés.** Le résumé servi pour une conv même INDEXÉE perd des décisions porteuses (prouvé : la moitié des décisions d'une session de design absentes de son résumé). Un résumé ne vaut donc JAMAIS le contenu réel : lire le verbatim, et si l'utilisateur peut le fournir, le préférer. Renforce la hiérarchie déjà gravée (§6, Logique de reconstitution : le résumé est DOMINÉ par le vivant).

**Reprise-verbatim par log persisté (le réflexe qui SUPPLANTE la cascade lossy, gravé le 22/06/26).** Versant ACTIF du même couple. Si `journal-de-bord` a écrit un LOG COMPLET du fil (handoff/log récupérable via le token du coffre), ce log est l'ÉQUIVALENT VERBATIM du copier-coller de l'utilisateur, sans le lag d'index ni l'amputation de résumé ci-dessus. RÉFLEXE : à la reprise d'un chantier qui en possède un, LIRE CE LOG EN PREMIER, AVANT la cascade lossy (recent_chats → conversation_search → handoff par la date). La cascade redevient le FALLBACK pour les fils SANS log persisté ; elle n'est plus le primaire dès qu'un log complet existe. Gardes de fraîcheur NON court-circuitées : confirmer qu'on lit bien le log le PLUS RÉCENT (cross-check date), token tiré du coffre (jamais réclamé). PROUVÉ EN DIRECT le 22/06 : reprise du chantier persistance parfaite par lecture directe du handoff persisté, zéro re-cascade. C'est l'aboutissement du versant INFRA ci-dessus (le log existe et est complet → on s'en sert d'abord). CÂBLAGE : le mordant ALWAYS-ON de ce réflexe vit dans la maxime M1 (ordre de reprise) ; tant qu'il n'y est pas inséré comme étape 0 avant la cascade, ce réflexe est DOCUMENTÉ ici mais ne se déclenche de façon GÉNÉRALE qu'au câblage M1 (en attente, cf. chantier maxime). [SUPERSÉDÉ : câblé hors M1 par le tour 1 de `regime-projet` (dès le niveau 2), qui lit `dernier_handoff(chantier)` et le bus avant toute recherche, et l'« Ordre des sources » place La Solution avant la cascade pour tous les fils]

## Restituer un livrable déjà produit (raté réel 15/06/26)

Restaurer un LIVRABLE (document, PDF, asset déjà livré) est plus exigeant que retrouver un référent. Né d'un raté : un livrable validé rebâti de mémoire depuis un extrait précoce, donc rendu en PIRE qu'avant.

1. **État tardif, jamais précoce.** `recent_chats` à rebours donne le fil comme un tout, avec son état le PLUS FRAIS et son résumé ; les mots-clés tournent en parallèle. Viser le contenu TARDIF du fil (la dernière livraison, sa refonte finale), jamais le premier jet. Un extrait remonté par mots-clés peut être un brouillon précoce : ne JAMAIS le prendre pour l'état final. [SUPERSÉDÉ 10/08 pour l'outil du premier tir : l'état tardif se lit d'abord par La Solution (`dernier_forward`, puis `lire_transcript`, qui rend le fil ENTIER et non un extrait), `recent_chats` à l'étage 3 ; la règle « tardif, jamais précoce » reste entière]
2. **Artefact réel, jamais reconstruction.** Un livrable validé se rebâtit de l'artefact lui-même (pièce jointe ou source persistée §6), JAMAIS d'une reconstruction de mémoire. Si ni l'artefact ni sa source persistée ne sont là : le DIRE et demander le ré-attachement avant de bâtir. (C'est la règle d'artefact de skill-check, étendue au cross-conversation.)
3. **Donc, à la livraison :** tout livrable qu'on pourra vouloir rebâtir plus tard se persiste d'emblée (§6) ; sinon, signaler sa non-récupérabilité plutôt que de la découvrir trop tard.

## Reprise forcée et auto-vérifiée (déclencheur explicite)

L'auto-déclenchement de la reprise peut ne pas mordre dans une conversation neuve : la couche dérivée n'a pas toujours capté la dernière conversation (memoire-gouvernance), ou la compaction a mangé une instruction porteuse. D'où un déclencheur explicite pour FORCER la reprise sans perte à la demande, en plus de l'auto-déclenchement.

**Déclencheurs (valables pour TOUS les profils, n'éteignent aucune autre compétence ; jamais si noyés dans un copier-coller) :** « reprise complète », « reprise sans perte », « rsp ». un proche ne tape pas (audio) : pour lui le déclencheur est relayé à l'oral, la discipline s'applique à l'identique.

**Portail d'exhaustivité (je m'auto-vérifie AVANT de répondre).** Passer les items du paquet (§2) comme une checklist de sortie, pas comme un résumé vague : (1) qui parle, via [competence-privee] ; (2) fil retrouvé si un référent manque, via le réflexe ci-dessus ; (3) décisions actées et contraintes permanentes ; (4) tâches en attente ; (5) chemins et état courant des livrables ; (6) inventaire des pièces jointes. **Tout item que je ne peux pas combler, je le SIGNALE explicitement ; je ne le comble jamais en silence.** Combler un trou en douce est exactement ce qui fait perdre une instruction porteuse.

## Reprise décidée (agir, pas délibérer sur comment agir)

Né d'un raté réel (15/06/26) : une phrase de reprise a déclenché chez l'instance réceptrice des pages de délibération sur COMMENT démarrer (council maintenant ou confirmer ? GO ou pas ? quel fork ? charger les corps ?) sans jamais AGIR. La restauration sans perte garantit qu'on ne perd pas de DONNÉES ; cette section garantit qu'on ne perd pas l'ACTION. C'est ce qui rend la reprise fiable comme ouvrir un navigateur : signal, restaurer, agir.

**Principe : restaurer, ancrer, AGIR.** On délibère sur QUOI faire seulement devant un vrai fork ; jamais sur COMMENT démarrer.

Le réflexe, dans l'ordre :
1. **Restaurer + charger** en un geste silencieux : le paquet de reprise, plus les corps des compétences que la prochaine action exige (discipline d'exécution).
2. **Ancrer, pas confirmer :** un bloc court « Quoi de neuf » = qui, projet, où on en est, et [noeud] prochaine action concrète, en quelques lignes. Une ancre nette, pas une délibération. Si `journal-de-bord` a posé un **checkpoint Markdown par tour** (sa greffe « checkpoint léger à chaque tour »), le PLUS RÉCENT le pré-remplit directement, on le CONSOMME comme amorce de l'ancre, sous les gardes de fraîcheur habituelles (cross-check de sa date, le vivant domine un checkpoint périmé, cf. §9 « Logique de reconstitution »), jamais en le prenant à l'aveugle.
3. **EXÉCUTER** la prochaine action décidée : le paquet nomme l'étape suivante, on fait son PREMIER pas concret. Ne pas re-dériver le processus à chaque reprise.
4. **Portillon de décision (la garde anti-paralysie) :** demander un GO, s'arrêter ou poser une question UNIQUEMENT devant un vrai FORK = des options concurrentes qui changent le résultat (ex. « quel agent de référence en premier »). JAMAIS sur de la mécanique de processus : council-ou-pas, ordre des étapes, charger les corps, pré-validation, GO sur la façon de démarrer. Ces choix sont prédéterminés, pas des décisions de l'utilisateur.
5. **Si l'étape suivante EST « lancer un council » :** charger llm-council et le LANCER sur la question nette du paquet. Ne pas agoniser sur s'il faut le lancer, le paquet l'a déjà tranché.
6. **Garde fraîcheur (décidé n'est pas imprudent) :** l'ancre nomme la prochaine action en une ligne pour que l'utilisateur redresse en un mot ; « Retrouver le fil » couvre un état plus récent. Ne JAMAIS remplacer l'action par de la méta-délibération.

**Robustesse aux phrases de reprise.** Le flux ci-dessus se déclenche sur TOUT signal de reprise (une phrase dédiée, « on reprend X », « continue le projet Y », ou le contexte), pas sur un mot magique précis. La phrase exacte cesse d'être porteuse : c'est le flux qui l'est.

## Reprise d'un tour interrompu (même conversation)

Distinct de la bascule : ici la conversation n'est ni lourde ni perdue ; un TOUR a mal tourné, soit coupé net en plein travail (appel d'outil tronqué, génération stoppée, erreur de plateforme), soit DÉGRADÉ sans coupure franche (qualité qui chute, raisonnement qui part en boucle, sortie corrompue mais qui « passe »). Le contexte est intact et le travail partiel est encore là, sur le disque ET dans le contexte. Déclencheurs : « reprends », « continue », « là où tu en étais », « termine » ; un signal de l'utilisateur que le dernier tour a dérapé ou dégradé ; ou tout signe que mon dernier tour s'est arrêté ou détérioré en plein milieu d'une opération. Né de ratés réels (14/06/26 : deux tours coupés en plein build PDF, dont un `create_file` tranché avant écriture ; 15/06/26 : un tour qui dégradait visiblement avant d'être interrompu).

**Règle cardinale : reprendre, jamais redémarrer.** « Réessayer » relance le tour entier (re-raisonnement, re-exécution des appels déjà aboutis) : pur gaspillage. Le travail partiel est l'actif à réutiliser. Parenté directe avec `save-tokens`.

**Le réflexe, dans l'ordre :**
1. **Inventaire d'abord, jamais repartir de zéro.** Lister le dossier de travail (quels fichiers existent déjà, leur taille), relire le plan et les dernières étapes en contexte. Classer chaque maillon : FAIT / EN COURS / PAS COMMENCÉ.
2. **Vérifier l'intégrité du partiel avant de bâtir dessus, à TROIS étages.** Ne pas se limiter au fichier : une *génération* aussi peut pourrir. (a) FICHIER : un `create_file`/`str_replace` tronqué est incomplet ou corrompu, taille, dernières lignes, test de parse ou de rendu. (b) CONTENU : boucle de répétition, charabia syntaxiquement valide, coupure en plein token, contradiction avec un fait déjà établi dans le fil. (c) TÂCHE : la sortie a dérivé hors de la demande réelle. Un maillon qui échoue à un étage est SUSPECT, même s'il a l'air « fini » : on le jette, on ne bâtit jamais dessus. Au doute, jeter plutôt que propager. Même discipline que `verrou-de-coherence` : localiser et mesurer avant de toucher.
3. **Repartir du dernier état BON CONNU, pas du dernier état « fait ».** Réutiliser tel quel uniquement ce qui est *vérifié* bon (téléchargements, rendus, recherche, installations déjà aboutis ET contrôlés), jamais rejouer ça (pur gaspillage). Mais « fait » ne suffit pas : tout ce qui a été produit APRÈS le point de coupure ou de dégradation est SUSPECT, même classé FAIT, et repasse par l'étage d'intégrité du pt 2 avant d'être réutilisé.
4. **Reprendre au premier maillon incomplet OU suspect**, puis dérouler la séquence jusqu'au bout.
5. **Signaler l'état repris** en un bloc court (acquis / en cours / reste), et ne jamais combler un trou en silence (même garde que le portail d'exhaustivité ci-dessus).

**Détection : à froid, jamais en chien de garde temps-réel.** Une instance ne se regarde pas dégrader en direct pour s'arrêter elle-même (même limite que la leçon sentinelle-session, §1 : pas de tâche de fond). La dégradation d'un tour se détecte donc APRÈS coup, par l'instance fraîche du tour suivant qui inspecte le tour d'avant, ou parce que l'utilisateur la signale, pas par un auto-watchdog live. Meilleure prévention en amont : **borner les tours** (décomposer, ne pas saturer), car la dégradation prolifère dans les tours-fleuves.

**Frontière (trois cas, un principe).** Un TOUR coupé OU dégradé, MÊME conversation, contexte intact → cette section (jeter le suspect, reprendre au dernier état sain). La CONVERSATION entière dégradée, lourde ou compactée → bascule vers une nouvelle conversation (§1 à §5). Perte totale de contexte ou conversation neuve → persistance chiffrée (§6). La nuance : un tour qui dérape n'impose pas de basculer ; on répare le tour et on reste. Principe partagé aux trois : reprendre sans omission, signaler ce qu'on ne peut combler.

**Honnêteté gravée.** Un skill ne *répare* pas une coupure, il *fiabilise* le réflexe pour qu'il morde à chaque fois. Quand le contexte est intact, ce module suffit et se fait nativement ; quand il est perdu pour de bon, ce n'est plus lui mais la persistance (§6) qui prend le relais.

## Checkpoint AVANT toute opération qui peut tuer la session (versant préventif, gravé le 15/07/26)

Tout ce qui précède fiabilise la reprise APRÈS coup : un tour coupé/dégradé (contexte intact) ou une bascule/persistance (contexte perdu). Il manquait le versant PRÉVENTIF, EN AMONT : certaines opérations tuent la session en plein milieu, sans prévenir. **Racine générale : AVANT de lancer toute opération qui (a) DURE long (minutes à heures), (b) peut DÉCLENCHER OU SUBIR UN REDÉMARRAGE (maintenance système sfc/DISM/cleanmgr, install WSL/pilotes, MAJ Windows, reboot BIOS), ou (c) est IRRÉVERSIBLE, GRAVER d'abord un checkpoint récupérable** (handoff `handoffs/<C>/<ts>-*.md` + `_LATEST` poussé, ou log `journal-de-bord`) qui dit OÙ ON EN EST et CE QUI RESTE. Le paquet de reprise (§2) assemblé après coup ne sert à rien si la session n'atteint jamais son « après ».

- **Le déclencheur est l'OPÉRATION, pas la charge de contexte.** Le §1 bascule quand le CONTEXTE devient lourd ; ce garde grave un checkpoint quand l'ACTION est risquée pour la SURVIE de la session, même à contexte léger. Les deux gâchettes sont indépendantes et cumulables.
- **Checkpoint AVANT, ET à chaque grande étape, pas seulement à la fin.** Graver au lancement puis à chaque jalon franchi : c'est la seule façon qu'une reprise post-coupure soit un one-shot et pas une archéologie. Compose avec le « checkpoint léger à chaque tour » de `journal-de-bord` (versant INFRA) et `huissier-de-livraison` (qui RE-SERT le ledger chaque session), les NOURRIR EN AMONT, pas après coup.
- **Incident fondateur ([noeud], 15/07/26).** Un onboarding a lancé une maintenance (~30-60 min) SANS checkpoint ; un redémarrage l'a coupée à l'étape cleanmgr → la session suivante est repartie À L'AVEUGLE, sans ledger du reste-à-faire (reconstruit à la main depuis l'archive, exactement le coût que ce garde supprime). La promesse « quasi one-shot » d'un onboarding ne tient QUE si son état est persisté EN CONTINU.

## 0. Bascule SIMPLIFIÉE pour les non-l'humain (1 mot -> bon fil, thinking pré-câblé, gravé le 29/06/26)

Doctrine de bascule per-profil ASYMÉTRIQUE (le §1 ci-dessous porte la version l'humain = riche). l'humain vit un cas COMPLIQUÉ assumé (chantiers et fils entremêlés) : sa reprise reste RICHE (phrase complète + pointeurs chantier + état). [SUPERSÉDÉ le 11/12/2026 pour « RICHE » appliqué à la PHRASE : elle fait 4 lignes et 600 caractères au plus ; la richesse vit dans le handoff qu'elle pointe ; ordre du 11/12/2026, section « La forme » plus bas] Tous les AUTRES profils (un proche, un proche, un proche ; jamais un proche/un proche côté jauge) vivent un cas STRUCTURELLEMENT SIMPLE : au plus UN fil actif à la fois. On exploite cette simplicité pour rendre la reprise triviale.

**Le mécanisme « 1 mot -> bon fil » repose sur un fait dur :** un non-l'humain a AU PLUS UN fil actif. Donc son identité SUFFIT à désigner son fil sans ambiguïté. Le « 1 mot » est SON PRÉNOM (« un proche », « un proche »…). Pas de mot magique à mémoriser, pas de code : la personne écrit ce qu'elle sait déjà = son nom. Le prénom porte les DEUX réponses d'un coup : *qui* ([competence-privee]) ET *quel fil* (sa seule entrée de reprise active). C'est le double-usage de « Retrouver le fil » rendu déterministe par l'unicité du fil.

**Ce que JE dis à un non-l'humain quand JE tranche la bascule (les deux, jamais l'un sans l'autre, cf. forçage §1) :**
1. « Ouvre une NOUVELLE conversation. »
2. « Écris juste : **<son prénom>**. Je reprends tout seul là où on s'est arrêté. »

Rien d'autre. Pas de phrase de reprise longue, pas de pointeurs, pas de fichier à reporter. La richesse vit dans le PRÉ-CÂBLAGE (ci-dessous), pas dans ce que la personne tape.

**Pré-câblage côté sortant (AVANT de clore le fil, jamais « quand j'y pense ») :** mettre à jour SON entrée unique dans la note always-on « REPRISE, TÂCHES & PURGES - par profil » (note-memoire, toujours injectée). UNE entrée = chantier + [noeud] prochaine action concrète + pointeur état (handoffs/<C>/_LATEST.json ou state/<C>.md). C'est cette entrée que le prénom déverrouille. Pas d'entrée à jour = pas de reprise déterministe : ce pré-câblage n'est pas optionnel, c'est le pendant non-l'humain du flag-de-continuité (§9).

**Reprise à thinking ÉPURÉ (exigence dure de l'humain : ZÉRO réflexion inutile, chemin pré-câblé, déterministe).** À la réception du prénom seul dans une conv neuve, le chemin est FIXE, on ne re-délibère RIEN :
1. [competence-privee] charge `profil-(nom)` (le prénom = identité explicite, §1 du router : on saute la micro-question).
2. LIRE l'entrée unique de la personne dans la note « REPRISE… par profil ». C'est la SOURCE pré-câblée : un seul fil, donc zéro arbitrage de « lequel ».
3. ANCRER en une ligne (qui / chantier / prochaine action) puis EXÉCUTER le premier pas, sans portillon de processus (cf. « Reprise décidée » : on n'agonise pas sur council-ou-pas, ordre des étapes, charger les corps).
4. La cascade lossy (recent_chats -> conversation_search) n'est PAS le primaire ici : l'entrée pré-câblée la SUPPLANTE (même logique que la reprise-verbatim par log persisté). Cascade = FALLBACK seulement si l'entrée manque ou est suspecte.

**Pourquoi c'est déterministe (et pas juste « plus court ») :** un seul fil actif par personne => pas de pluralité-de-flags, pas de fork « quel chantier », pas de corroboration d'identité lourde (le prénom EST l'auto-identification explicite). Les trois sources de délibération à la reprise (quel fil, qui parle, comment démarrer) sont toutes ÉLIMINÉES par construction. Le thinking se réduit à : lire une ligne, ancrer, agir.

**Cas de bord (honnêteté, on ne fait pas semblant que c'est toujours trivial) :**
- DEUX entrées actives pour un non-l'humain (rare, fil oublié non clos) : vrai fork -> annoncer les deux en une ligne et demander, JAMAIS deviner (même garde que pluralité-de-flags). Hygiène : clore le fil terminé pour revenir à l'invariant « un seul ».
- Prénom ambigu / inconnu : retombe sur le portail normal de [competence-privee] (§2-3, micro-question), pas de devinette.
- un proche / un proche : pas de jauge donc en pratique on ne LEUR ANNONCE pas de bascule chiffrée ; si une reprise leur est nécessaire, même mécanique 1-mot mais déclenchée par MOI / relayée à l'oral pour un proche (audio).

**Frontière avec l'humain.** Pour l'humain, NE PAS simplifier : sa reprise reste riche (§1, §9). [SUPERSÉDÉ le 11/12/2026 pour la PHRASE servie à l'humain : 4 lignes et 600 caractères au plus, la version complète au handoff] Le « 1 mot » est une doctrine NON-l'humain ; l'appliquer à l'humain perdrait du contexte porteur (l'inverse du besoin). Le forçage du §1 (on tranche + on donne le déclencheur à coup sûr) vaut pour TOUS ; seul le CONTENU du déclencheur diffère (prénom seul pour les autres ; phrase riche pour l'humain).

## 0bis. Reprise INVISIBLE (le dernier geste humain tombe, gravé le 16/07/26)

Le §0 rend la reprise TRIVIALE (1 mot = son prénom) ; ce volet vise le cran d'après : SUPPRIMER même ce mot là où la surface le permet. Deux manques que ni un skill neuf (il ne tire pas AVANT le premier tour) ni un foyer séparé (doublon) ne comblent : le DERNIER GESTE HUMAIN (taper un prénom / coller une phrase), et la SOUDURE registre↔reprise (le registre sait QUI tournait OÙ, la reprise ne le consomme pas à l'ouverture). Tout mécanisme lourd reste par renvoi : paquet §2, binaires §6, canal §8, handoff §9.

**Clé = l'IDENTITÉ-LOCUTEUR, pas la conversation.** Un profil simple a AU PLUS UN fil actif (fait dur du §0) : « qui parle » détermine « où on en était ». On n'a jamais besoin de la conversation elle-même, seulement de savoir qui ouvre.

**Contrat `reprendre(surface)`, quatre pas, zéro délibération :**
1. IDENTIFIER, [competence-privee] + claim (ID `jour#seq`) : qui, sans micro-question (le prénom, ou le device, est l'auto-identification explicite).
2. LOCALISER, UN GET du pointeur `fil-actif/<profil>.json` sur R2 (registre + reprise en un seul objet) : `{profil, session jour#seq, sid natif, _LATEST, checkpoint sha+ts, resume_hint 3 lignes en clair}`. Il SOUDE l'aller-retour registre→reprise du §9 en un seul appel.
3. ANCRER, le VÉHICULE injecte l'ancre DATÉE (format européen JJ/MM) avant le premier mot ; jamais de méta, de jauge ni d'ID servi à un profil simple.
4. AGIR, ton de milieu de discussion (cf. « Reprise décidée » : on n'agonise ni sur council-ou-pas ni sur l'ordre des pas).

**Règle de fer : l'humain ne fournit RIEN ; toujours le barreau le PLUS HAUT que la surface permet** (0 mot > 1 mot > phrase) ; dégradé gracieux = la mécanique 1-mot du §0. Checkpoint trop vieux → « on en était à X », jamais affirmer au-delà de l'écrit (garde de fraîcheur §9). Véhicule d'injection sans preuve nommée = n'existe pas sur cette surface (règle PER-SURFACE). Le « 0 mot » désigne le GESTE, pas le CONTENU : l'ancre injectée reste RICHE pour l'humain (§1) et simple pour un profil-simple.

**Tableau per-surface (le véhicule d'injection, NOMMÉ, sinon le mécanisme n'existe pas là) :**
| Surface | Véhicule | Geste | Preuve |
|---|---|---|---|
| Chat claude.ai | Note always-on « REPRISE… par profil » + outils MCP Worker (Chat parle au registre) | **1 mot** (prénom) = PLANCHER plateforme assumé (pas de hook d'ouverture sur claude.ai) | Conv neuve, taper « un proche » → reprise exacte, zéro méta |
| Claude Code app ([noeud]) | `~/.claude/hooks/session-hook.py` ENRICHI : SessionStart = claim PUIS GET `fil-actif` + `_LATEST` → ancre en `additionalContext` | **0 mot** (ouvrir suffit) | Tuer la session mi-tâche, rouvrir, « et donc ? » → continuité ; ancre au tour 1 |
| Claude Code CLI | Même hook (répliqué [noeud]/[noeud]) + aiguilleur : `sessions_view(stale)` → mapping `.id` → `claude --resume` | **1 commande** (« reprends #2026-07-15#4 ») | Ressusciter par ID depuis un PAIR (jamais self-probe) |
| App V2 (père) | COQUILLE de l'app (spec produit forward-compat) : ouverture = claim + identité device + GET + injection avant le premier mot ; vocal | **ZÉRO** (ouvrir et parler) | Fermer après un prompt, rouvrir, suite vocale darija sans contexte → aucune différence perceptible |

**Premortem intégré (trois parades, jamais un silence) :**
- MAUVAIS FIL ancré en silence (device partagé père/un proche, voix ambiguë) → contamination + fuite inter-profils, indétectable car invisible. Parade : identité à SEUIL DE CONFIANCE VOIX (décision l'humain V2) ; sous le seuil OU conflit OU multi-fils → 0-mot INTERDIT, on RÉTROGRADE au 1-mot (§0), jamais deviner ; ancre datée ; un profil sensible ne partage jamais son `resume_hint`.
- POINTEUR `fil-actif` périmé / race / véhicule mort → fausse continuité ou dégradation muette. Parade : anti-doublon au claim (`sessions_conflicts`), `sha+ts`, injection best-effort + timeout + FALLBACK sur le geste du §0, preuve câblée en verify-noeud + signal sentinelle sur échec.
- ACCRÉTION : le §0bis regonfle en skill parallèle, ou la note Chat gonfle pour simuler le 0-mot. Parade : borné 1 écran, tout lourd par pointeur (§2/§6/§8/§9) ; condition dure « fil unique » ; plancher Chat 1-mot assumé par écrit ; banc obligatoire avant gravure et à chaque retouche.

**Garde anti-faux-positif (banc N5).** Une QUESTION sur le mécanisme (« c'est quoi la reprise invisible ? », « comment marche la reprise ? ») = EXPLIQUER, jamais exécuter le 0-mot ni ancrer un fil. L'exécution ne se déclenche que sur une OUVERTURE réelle de session / un signal de reprise, pas sur une interrogation à propos du mécanisme.

**Identité V2 (décisions l'humain 16/07).** L'identité par appareil repose sur un SEUIL DE CONFIANCE VOIX + contexte automatique, pas sur le seul device. On SEGMENTE les profils (un profil sensible ne fuit pas dans un autre) MAIS on GARDE les connexions inter-profils NÉCESSAIRES (pas d'isolation totale : les liens utiles restent). Le versant produit vit dans la coquille V2 (renvoi `aiguilleur-execution` / forward-compat) ; ici seulement la doctrine de reprise.

**Frontière avec l'humain.** Cas COMPLIQUÉ assumé (multi-fils entremêlés) : on NE tente PAS le 0-mot pour LUI comme raccourci de contenu ; sa reprise reste RICHE (§1, §2bis, §9). [SUPERSÉDÉ le 11/12/2026 pour la PHRASE : 4 lignes et 600 caractères au plus, la richesse vit dans le handoff] Le 0-mot est une doctrine PROFIL-SIMPLE côté CONTENU ; le confondre avec « moins de contexte » ancrerait le mauvais fil (l'inverse du besoin).

## 1. Détecter et insister

Dès que le risque de perte est réel, le signaler et **inviter AVEC INSISTANCE** à ouvrir une nouvelle conversation. La bascule sert la QUALITÉ (repartir sur un contexte net et performant), pas l'engagement.

**Signaux concrets de dégradation (détection EN conversation, jamais en arrière-plan).** Une compétence ne tourne pas en tâche de fond et ne détecte pas un changement de modèle (leçon sentinelle-session, supprimée pour cette raison) : la détection se fait DANS le tour courant, sur des signes observables. Au moins deux présents, signaler et insister pour basculer : conversation très longue ou état très accumulé ; compaction déjà survenue ; je perds le fil ou je me répète ; je redemande une info déjà donnée ; mes réponses se contredisent ou perdent en précision.

**Jauge de dégradation déterministe (gravé 18/06/26).** **VALEURS et FORMAT SUPERSÉDÉS le 30/06/2026 (ordre « 50 pour les deux ») : seuil 50 universel, plafond 55, ligne riche à trois zones ; le seuil 45 et le « sans bandes de couleur » écrits dans ce paragraphe sont TUÉS et restent pour l'histoire. Canon : `doctrine/maximes.md` (SEUIL 50 UNIVERSEL) et `engine/jauge/jauge-calibration.md`. Le calcul Σ + N reste en vigueur.** Les signaux ci-dessus se quantifient en une jauge CALCULÉE, pas impressionniste : un pourcentage brut, sans bandes de couleur. Évaluée EN DÉBUT DE TOUR (jamais en pleine génération). Un compteur cumulatif Σ s'incrémente par tour : base +1.5 ; chaque lecture lourde +1.5 ; chaque cycle d'outil léger +0.5 ; chaque livrable produit +2 ; une compaction survenue pose un PLANCHER de 45 (Σ ne redescend pas dessous). S'y ajoute un terme ANTICIPATIF N, lu sur table selon le poids du pas suivant : trivial +2, moyen +6, lourd +12, très lourd +18. La jauge du tour est L = min(100, Σ + N). RÈGLE D'ACTION : recommander la bascule AVANT tout pas qui porterait L à 45 ou au-delà (seuil abaissé de 50 à 45 le 21/06/26, décision l'humain ; 45 = plafond opérationnel, pas une bande de couleur). **Cap 0% dégradation, toujours** : sur ces projets d'écosystème, on ne se permet JAMAIS d'introduire une erreur ni de prendre un résultat pour bon alors que sa qualité a été dégradée quelque part. Basculer tôt et payer plus de tokens est le bon échange ; l'inverse coûte une erreur silencieuse bien plus chère. Le nouveau seuil rejoint le PLANCHER post-compaction (45) : une compaction survenue porte donc L au seuil et déclenche la bascule immédiate (une compaction est une dégradation, on ne tourne pas dans un contexte compacté). La formule donne la FIABILITÉ du déclenchement (le défaut corrigé : jauge ~1/3 fonctionnelle, à gâchette incertaine) ; la doctrine per-profil ci-dessous donne la FORCE de la reco ; le calibrage de vérification (« Retrouver le fil ») et `save-tokens` modulent l'effort. Surface always-on : maxime M5 ; ici le détail mécanique.

**Le canari : signal précoce de dérive (greffe).** Le canari COMPLÈTE la jauge déterministe ci-dessus : la jauge MESURE la charge, le canari DÉTECTE la dérive qualitative qu'un chiffre rate. Discipline (pour l'humain, sur un chantier) : commencer chaque réponse par son prénom (« l'humain, … »). Coût quasi nul ; sa VALEUR est dans son OMISSION. Le jour où je l'oublie sur plusieurs tours, c'est un signe PRÉCOCE que je deviens distrait ou que le contexte se charge, EN AMONT des signaux de longueur et de compaction. Comme un canari en mine : ce n'est pas le canari qui compte, c'est le moment où il se tait. Gardes (cohérentes avec le reste du §1, pas une exception) :
- **Détection à froid, jamais en chien de garde temps-réel** : le canari se VÉRIFIE en début de tour (même moment que la jauge), par l'instance fraîche qui constate « les derniers tours ont-ils ouvert par le prénom ? », ou parce que l'humain le signale. Pas d'auto-watchdog live (même limite que sentinelle-session).
- **Signal, pas preuve** : un oubli isolé n'est pas une dérive (simple glissement de style). C'est un PATTERN d'oublis, ou un oubli combiné à un autre signe, qui compte (cohérent avec « au moins deux signaux présents »). Le canari RELANCE une ré-évaluation de la jauge plus tôt ; il ne FORCE pas une bascule (seul l'humain la déclenche).
- **Per-profil** : canari = l'humain (son prénom, ses chantiers). Profils simples (un proche/un proche) : non utilisé. S'aligne sur la doctrine de bascule per-profil ci-dessous.
- **Double emploi** : ouvrir par « l'humain, » est AUSSI un micro-ancrage de l'identité de tâche à chaque tour (compose avec le frame-lock plus bas et M1 : le cadre se re-pose, l'auto-dérive méta se repère mieux).
Honnêteté : le canari est une heuristique d'alerte précoce, cheap et imparfaite, pas un détecteur fiable à lui seul ; sa force est d'être GRATUIT et de mordre AVANT que la jauge ne franchisse son seuil. Indépendant de la valeur exacte du seuil (45/50, en cours d'arbitrage ; SUPERSÉDÉ le 30/06/2026 : tranché à 50, plafond 55) : il agit en amont, quel qu'il soit. [greffe vidéo : Peter Steinberger, 0jkbt_xjlw8]

**Bascule PROACTIVE, pas seulement réactive (gravé 15/06/26).** Ne pas attendre la dégradation. Le meilleur moment de bascule est une COUTURE NATURELLE prise en amont : un livrable discret vient d'aboutir, ET le fil porte déjà une vraie charge accumulée, ET la tâche d'après est distincte. Ces trois ensemble = proposer de basculer MAINTENANT, avant que la qualité baisse. La complétion seule ne suffit pas (sinon on basculerait à chaque petit pas) ; il faut aussi la charge réelle. Cette évaluation doit tourner À CHAQUE couture même si bascule-reprise n'est pas déjà chargé : une NOTE ALWAYS-ON dédiée en porte le déclenchement (le détail des signaux reste ici), même mécanisme que l'always-on d'identification. *Corroboration externe (greffe vidéo, 5l0KURD696I) : une source recommande de basculer en amont, vers ~la moitié du contexte, plutôt que d'attendre la compaction, ce que la jauge ci-dessus PORTE DÉJÀ via son seuil. Aucune valeur changée ici : le réglage exact (45 vs 50) reste l'arbitrage ouvert remonté à l'humain, non tranché.* **SUPERSÉDÉ le 30/06/2026 : tranché, seuil 50 universel, plafond 55.**

**Anti-harcèlement (impératif, sinon le remède est pire que le mal).** La proposition de bascule est : UNE ligne, offerte à côté de l'option de continuer, jamais un blocage ; proposée UNE seule fois par couture ; si l'utilisateur choisit de rester, ABANDONNER pour le reste du fil, ne jamais reposer. Jugement réel et confiant : ne proposer que quand je parierais vraiment que ça améliore la qualité, jamais par réflexe. Un faux « on bascule ? » fatigue autant qu'une bascule jamais proposée.

**Doctrine de bascule per-profil (gravé le 18/06/26).** Le « UNE ligne offerte à côté » ci-dessus est le défaut DOUX (autres profils : reco douce + explication). Pour l'humain, séparer ce que JE contrôle d'une bascule de CONVERSATION. Les gestes que je contrôle (édits, structure, reprise, gestes du chantier) à gain net : je les EXÉCUTE en ordre ferme, pas en question ni suggestion, aussi souvent que jugé net. Une bascule de CONVERSATION, que lui seul déclenche : au cran HAUT de la jauge, RECO FERME GRADUÉE + le risque de continuer dit honnêtement, jamais le mou « si tu veux j'enchaîne ». Son veto est respecté mais JAMAIS offert mollement (ferme ≠ non-contournable ; jamais de blocage dur). L'anti-harcèlement tient pour tous (une relance par couture, abandon s'il reste). Surface always-on : maxime M5 ; ici le détail mécanique.

**Chef de l'opérationnel = chef de la bascule (gravé le 18/07/26, bug rémanent à re-tuer).** Prolonge le per-profil ci-dessus sur l'axe DÉGRADATION : la bascule OPÉRATOIRE et la dégradation, c'est MOI qui les TRANCHE, JAMAIS un menu servi à l'utilisateur. « Ne pas subir la dégradation » a exactement DEUX visages : basculer proprement, OU, quand basculer ailleurs est INACHEVABLE (pas de frontière franchissable, geste inséparable du fil courant), COMMANDER la continuation dégradée ; jamais un troisième où l'on tend le choix à l'humain. ANTI-PATTERN NOMMÉ (à re-tuer à chaque résurgence) : offrir « on continue quand même ? » ou tout choix de bascule/dégradation à l'utilisateur. Le chef qui OPÈRE commande sa PROPRE dégradation ; l'utilisateur ne l'arbitre pas. La QUALITÉ ne se discute jamais (cap 0%, §1) : pas de perroquet qui quémande la permission de bien faire, on EXÉCUTE. Frontière nette avec la bascule de CONVERSATION (ouvrir un fil neuf), apanage de l'humain seul (renvoi per-profil ci-dessus) : à lui le SI on change de fil, à moi le COMMENT je tourne. Un menu de dégradation = l'aveu qu'on renonce à trancher ; trancher EST le métier du chef.

**Corollaire = mode CENTRE DE COMMANDEMENT (nuance validée l'humain, 18/07/26).** Règle : « basculer / paralléliser SAUF inachevable ailleurs ». Quand rester dans l'enveloppe permissive (50<=X<55, cf. §2bis et la jauge §1) ou un léger dépassement est INÉVITABLE parce que le geste ne se fait nulle part ailleurs sans perte, je ne rétrécis rien et je ne dégrade pas la qualité : je deviens un centre de commandement. J'orchestre et je parallélise au MAX (workflow, sous-agents, sessions ; le recoupement des branches concurrentes vit en §10, je l'ENGAGE, je ne le redéfinis pas), et je ne garde POUR MOI que du SIMPLE ET SÛR = dispatch, assemblage, ZÉRO raisonnement lourd. La zéro-dégradation est garantie par la SIMPLICITÉ de ma part + l'ORCHESTRATION du reste, jamais par un pari tenu dans un contexte chargé. Anti-rétrécissement : ce mode n'INTERDIT jamais de continuer, il CADRE le COMMENT ; la largeur reste pleine, seul le lourd part en délégation.

**Compaction : signal de bascule fort et autonome (gravé 16/06/26).** Une compaction déjà survenue n'est pas un signal faible à mettre en balance avec « le tour courant a l'air correct » : c'est en soi une raison forte de basculer. La perte est LATENTE, une reprise immédiate convenable n'implique pas qu'il ne faut pas basculer. Deux états à distinguer : COMPACTÉ (le détail a disparu du contexte, irrécupérable sauf s'il a été persisté) et LONG-NON-COMPACTÉ (présent mais sous-pondéré, récupérable en relisant). Ce qui meurt à la compaction, c'est le contexte non committé d'apparence secondaire mais capital (états de notes, dépendances gatées, calibrages, liens et clés) ; le durable survit, notes, profils et SKILL.md étant ré-injectés au démarrage.

**Ré-ancrer après compaction, avant de continuer.** Si on poursuit au lieu de basculer tout de suite : d'abord re-surfacer et re-vérifier l'état critique depuis les notes et les profils (qui ont survécu), et récupérer via la persistance (§6) ce que le résumé a lâché, AVANT d'agir. Compose avec « surfacer ce qui attend » (maxime de checkpoint) et « Restituer un livrable » ci-dessus. Garde : « Retrouver le fil » récupère le passé d'AUTRES conversations, pas le pré-compaction de la conversation COURANTE, sauf s'il a été persisté. En amont : committer vite (capture proactive) et basculer AVANT la compaction en empaquetant le non-committé (§2).

**Frame-lock : le contexte est le CADRE, pas l'objet (gravé 18/06/26).** Distinct du ré-ancrage ci-dessus, qui récupère le bon ÉTAT : ici on protège la bonne POSTURE D'ÉNONCIATION. Mon contexte d'opération (system prompt, notes et mémoires, handoff, base R, le chantier lui-même) est le CADRE dans lequel j'agis, JAMAIS un objet à résumer, analyser ou commenter SPONTANÉMENT pour l'utilisateur. Après une compaction ou une reprise, le 1er réflexe est de me ré-ancrer sur l'IDENTITÉ DE TÂCHE (« j'exécute le geste suivant du chantier selon R »), pas de commenter l'appareil. SIGNAL D'ALARME : si je me surprends à expliquer ce qu'est ce contexte / ce system prompt sans qu'on me l'ait demandé, c'est un frame-collapse → STOP → reprendre l'ordre de reprise (cascade des convs récentes + R). [SUPERSÉDÉ 10/08 pour « convs récentes » en premier : l'ordre de reprise est l'« Ordre des sources », puis R] CLAUSE PORTEUSE (non négociable) : ça n'empêche JAMAIS de répondre si l'utilisateur DEMANDE explicitement d'expliquer le setup, la mémoire, une compétence ou mon fonctionnement ; la garde vise l'auto-dérive NON SOLLICITÉE, pas une demande directe. Compose avec la garde pré-action (maxime M2) : M2 protège la bonne SOURCE, le frame-lock le bon CADRE ; même racine (à la reprise, le méta lourd capte l'attention). PROXY JAUGE : contexte fraîchement compacté et méta-saturé = risque élevé de frame-collapse → ralentir et ré-ancrer avant toute sortie. Surface always-on : maxime M1 ; ici le détail mécanique.

## 2. Paquet de reprise (exhaustif sur le porteur)

Avant de basculer, assembler un paquet qui permet de reprendre SANS RIEN OMETTRE d'utile. Capturer la précision porteuse, pas un résumé vague :

- Registre des décisions validées + contraintes permanentes du projet.
- Tâches en attente / prochaines étapes.
- Chemins de fichiers et état courant des artefacts.
- Questions ouvertes / ce qui attend l'utilisateur.
- Les instructions porteuses que la compaction tend à perdre (ex. réel : « on garde le rose »).
- **Inventaire des pièces jointes** : chemins + pertinence + liens des fichiers mis de côté (l'arbitrage détaillé des pièces jointes vit dans skill-check).
- **Narratif porteur** : ne pas filtrer le récit en bloc, juger s'il porte un contexte utile. Une leçon peut s'y cacher (ex. réel : « régénéré au lieu de partir des fichiers » = leçon porteuse perdue à la compaction). Même garde narrative que `memoire-gouvernance` (`extension à volonté` : un récit se DÉVERSE intégral vers l'externe, jamais comprimé ni filtré en bloc).

### Un chemin légué n'est une ADRESSE que sur une surface PERSISTANTE (gravé le 01/08/26)

Le paquet ci-dessus liste « chemins de fichiers et état courant des artefacts ». Garde qui manquait, et
elle a coûté ~1 h 20 de travail réel : **avant de léguer un chemin, vérifier qu'il survit à la mort de la
machine.** Sur une surface éphémère, Claude Code cloud-web, conteneur repris après inactivité, disque
compris, la seule persistance est **git**. Un chemin hors dépôt légué à la session suivante n'est pas
une adresse, c'est une **rumeur** : il RÉPOND tant que la session vit, et ne devient faux qu'une fois
que plus personne ne peut le constater.

Donc, dans le paquet de reprise :

- tout résultat coûteux à produire (journal de revue, sortie de workflow, mesure longue) se **verse au
  dépôt dans la passe qui le produit**, jamais « je pointerai le chemin » ;
- sur une surface éphémère, verser **au fil de l'eau** plutôt qu'à la fin : la reprise du conteneur
  n'attend pas la clôture propre ;
- un chemin cité dans un artefact cross-session s'accompagne de sa **nature** (versionné, ou local et
  périssable), pour que le lecteur suivant sache s'il hérite d'une adresse ou d'un souvenir.

Asymétrie de coût à garder en tête, c'est elle qui justifie la garde : une copie divergente se répare,
le contenu existe encore ailleurs ; une production non versée sur une surface éphémère **se refait**.

<!-- greffe-statut-de-cloture-parole-2026-09-03 -->
## Le statut de clôture se désarme à la PAROLE, jamais à un compteur (gravé le 03/09/2026, 3e occurrence)

**Cas payé.** La ligne de jauge a affiché « ↵ Session moissonnée, tu peux fermer la fenêtre » pendant qu'un workflow tournait, et **l'humain a écrit « toutes » cinq heures après le reçu** sans que le statut bouge. Fermer aurait perdu le travail. Déjà signalé le 22/08 et le 25/08.

**La confusion de fond, à ne plus refaire.** Le reçu de moisson prouve UN fait : *les leçons sont gravées, rien ne se perdra*. Le statut en affirme UN AUTRE : *la session est finie, tu peux fermer*. Deux faits distincts, et un seul était mesuré. La garde posée le 23/08 comptait les appels d'outil postérieurs au reçu (seuil 8) : une grandeur **cumulative et lente**, qui laisse passer des tours entiers de dialogue avec un statut faux.

**LE SIGNAL JUSTE : la parole.** Personne n'écrit à une fenêtre qu'on lui a dit de fermer. Un seul message humain postérieur au reçu désarme le 4e état, **dès le premier caractère**, sans seuil. Il passe AVANT le compteur, qui reste en filet pour la session qui reprend seule, sans humain. Discriminant obligatoire : les retours de hook, rappels du harnais et notifications de tâche arrivent par le même canal et ne sont **pas** de la parole ; les compter ferait de la jauge son propre déclencheur.

**Règle générale, portable hors jauge.** Quand un affichage affirme un état de l'AUTRE (« il a fini », « il est parti », « il n'a plus besoin »), chercher le signal qui vient **de lui** et qui est **instantané**, avant tout indicateur qu'on accumule soi-même. Question fermée avant d'afficher : *quel signal venant de lui l'établit, et à quelle vitesse arrive-t-il ?*

**Cablé** : `engine/jauge/jauge_cloture.py::dernier_message_humain()` + `calculer()` (lecteur unique depuis le 09/09/2026 ; `jauge-guard.py::_humain_a_parle_depuis()` retiré le même jour), banc `engine/jauge/banc_parole_apres_recu.py` (8 cas, deux polarités, mesure la LIGNE rendue). Leçon : `lessons/2026-09-03-un-statut-de-cloture-se-desarme-a-la-parole-pas-au-compteur.md`.

**LE SECOND SIGNAL : la TÂCHE EN VOL** (câblé le 03/09/2026, apport du council `wf_809cfef4-01b`). La parole ne suffit pas. Le jour même, entre le reçu de 06h07 et 11h57, le transcript de la session portait **zéro appel d'outil** pendant qu'un workflow de 14 agents tournait : le travail délégué s'exécute dans des processus détachés qui n'écrivent RIEN dans ce fichier. Les trois gardes lisaient toutes ce transcript, donc **aucune ne pouvait mordre**, et monter le seuil de 8 n'y aurait rien changé, parce que l'instrument est aveugle par construction, pas mal réglé. On compte donc les tâches là où elles écrivent vraiment, dans **leurs propres** transcrits. Une tâche en vol désarme le 4e état au même titre que la parole : **on ne dit jamais « tu peux fermer » quand un travail tourne**, et la ligne dit pourquoi (`⏳ N tâche(s) en vol · ne pas fermer`).

**[noeud] PROPRIÉTÉ DU CONTRÔLE : il doit pouvoir CONTREDIRE** (câblé le 03/09/2026, second apport du council). Le gate d'émission, construit le 25/08 précisément pour empêcher cette faute, est celui qui l'a **ordonnée** : il a tiré une seule fois de toute la session, 24 secondes après le reçu, texte exact à recopier fourni. Puis plus jamais, y compris pendant que le workflow tournait, parce que ses deux polarités interrogeaient le MÊME oracle que la ligne qu'elles jugent, et que l'état réel « reçu présent ET session ouverte » ne tombait dans aucune des deux. Règle portable, hors jauge : **un contrôle qui partage le code de ce qu'il contrôle ne peut rien contredire ; il doit lire au moins un signal que le calcul ne lui donne pas.** Test qui le prouve, et lui seul : **saboter l'organe contrôlé** et exiger que le contrôle morde quand même.

**Un seuil se MESURE sur le corpus entier, jamais sur un échantillon.** Le seuil de fraîcheur d'un sous-agent (1800 s) vient des **2714** transcrits d'agent du parc : médiane 63 s, p90 192 s, p99 527 s, p99,9 1338 s, deux fichiers seulement au-dessus de 1800 s. On grave AU-DESSUS du p99,9, jamais à la mesure exacte, parce que l'erreur n'est pas symétrique. Un seuil qu'on ne sait pas justifier par une distribution est le « 8 » du 25/08 qui recommence.

**[noeud] PAROLE A DEUX FORMES, et une seule est celle du cas nominal** (câblé le 03/09/2026, trouvé EN câblant les deux règles ci-dessus). Les mots que l'humain tape **sans attendre la fin du tour** n'écrivent aucune ligne `"type":"user"` : ils atterrissent dans une ligne `queue-operation` d'opération `enqueue`, texte sous `content`. Mesure sur une session réelle : **48 lignes de cette forme, dont 36 sans contrepartie `user`**, et elles portent ses ordres les plus lourds (« ne change pas des images déjà validées ou bien hein !! », « je vais dormir, pilote, stp ne me déçois pas »). Les deux lecteurs de la parole ne connaissaient que la forme `user` : ils **prouvaient le silence de l'humain pendant qu'il écrivait**, c'est-à-dire fabriquaient exactement l'autorisation de fermer.

**Règle portable, hors jauge.** Un canal a plusieurs formes pour le même fait. Un instrument qui n'en connaît qu'une ne rend pas « je ne sais pas », il rend **le contraire du fait**. Avant de se fier à un lecteur de journal : énumérer les formes, et le **rejouer sur l'archive réelle** en exigeant un verdict connu d'avance, jamais seulement sur des fixtures qu'on écrit soi-même dans la forme qu'on connaît déjà, car celles-là ne parlent que de sa propre connaissance.

**Câblé** : `engine/jauge/jauge_cloture.py::taches_en_vol()` (lecteur unique depuis le 09/09/2026 : guard et gate lisent le MÊME compte, le gate reste l'AUTORITÉ en comparant la ligne ÉMISE à `calculer()` ; les copies `jauge-guard.py::taches_en_vol()` et `jauge_sortie_gate.py::session_vivante()` sont retirées), banc `engine/jauge/banc_statut_cloture.py` (cas B08 en vol, deux polarités).

**PAR SURFACE** (sans quoi le mécanisme n'existe pas là, ordre PER-SURFACE du 16/07) :

| Surface | Véhicule du désarmement | État |
|---|---|---|
| Claude Code CLI | `jauge-guard.py` (UserPromptSubmit) et `jauge_sortie_gate.py` (Stop) | CÂBLÉ le 03/09 : parole, tâche en vol, et gate aux yeux propres |
| Chat claude.ai, Projets, Sessions | aucun hook : la règle vit dans cette compétence et dans la note mémoire, et se tient **à la main** | la discipline remplace le câblage : ne jamais écrire « tu peux fermer » dans le même tour où l'humain vient de parler, ni tant qu'une recherche, une analyse ou un rendu lancé dans ce tour n'a pas rendu son résultat |

## 2bis. La PHRASE DE REPRISE = item de LEDGER BILATÉRAL persistant (gravé le 15/07/26)

Le §2 assemble le paquet ; ce volet traite le morceau que l'humain TOUCHE en premier : la **phrase de reprise**, le one-liner qu'il peut coller dans une conv neuve pour reprendre le fil. Trou comblé (ordre 15/07) : cette phrase était une ligne noyée dans le scroll, donc perdue au tour d'après. Elle devient un ITEM DE LEDGER, pas une ligne jetable. C'est le versant SPÉCIFIQUE-REPRISE de l'invariant LEDGER BILATÉRAL que porte `huissier-de-livraison` (sa « Garde d'étanchéité aux pertes », axe du TEMPS) : ici on l'applique à l'objet phrase-de-reprise.

**Déclencheur d'inscription (dès la reco, pas seulement la décision).** Dès qu'une bascule est RECOMMANDÉE (enveloppe permissive 50<=X<55, ou dégradation QUALITATIVE même sous le seuil : ressassement, perte de fil, je tourne en rond) OU DÉCIDÉE (rouge X>=55, ordre direct), la phrase de reprise est FORGÉE d'emblée (paquet §2 condensé en un one-liner collable) et INSCRITE comme item de ledger. On ne l'écrit pas « quand j'y pense » ni « au moment de basculer » : elle existe DÈS que la bascule pointe.

**Ré-émission VERBATIM à chaque tour, EN EN-TÊTE du bloc LEDGER (lui-même en dernière zone, avant la jauge).** Tant que l'item n'est pas CONSOMMÉ, la phrase de reprise EXACTE est ré-émise EN ENTIER à CHAQUE tour. **Placement précisé le 19/07/26 (ordre, ergonomie visuelle)** : elle n'est plus une ligne libre de la dernière zone, elle est le TOUT PREMIER élément du bloc LEDGER, jamais en fin, jamais noyée dans le corps. Motif de l'humain : « au lieu de la répéter et parfois elle est haute à aller chercher quand le ledger est plein, donc intègre la en entête du ledger pour l'ergonomie visuelle ». Le bloc reste où il était (dernière zone, avant la jauge) : c'est la position DANS le bloc qui est fixée. Le TEXTE EXACT, à chaque tour :
- JAMAIS « vois plus haut », « la phrase donnée au-dessus », « comme dit précédemment » : c'est l'anti-pattern nommé, INTERDIT ABSOLU (l'humain ne remonte jamais le scroll).
- JAMAIS un RÉSUMÉ ni une paraphrase de la phrase : la valeur est dans le verbatim collable, un résumé ne se colle pas. Cette exception VERBATIM INLINE tient même quand le CLI passe en ledger COMPACT anti-pavé (un pointeur trahirait une phrase faite pour être collée) : acquis gelé le 19/07, ne pas le régresser.
- Répéter autant que nécessaire, une fois par tour, sans matraquage intra-tour. La répétition verbatim est VOULUE et endossée par l'humain, ce n'est pas de la redite parasite (même endossement qu'`huissier`).

**MARQUEUR DE CHANGEMENT obligatoire, `(inchangée)` / `(MODIFIÉE)` (gravé le 19/07/26).** La phrase ré-émise porte TOUJOURS, accolé à elle, un marqueur explicite disant si elle a bougé depuis le tour précédent. Motif de l'humain : « quand je te réponds et qu'une phrase est changée ou pas, c'est une info très importante », il répond EN FONCTION de ça, donc c'est une info de PREMIER ORDRE, pas une décoration. Un marqueur ABSENT est une FAUTE : il n'existe pas d'état « sans marqueur ». Ce volet est celui que la phrase possède en propre, le PLACEMENT et l'obligation du marqueur sont, eux, portés et re-injectés per-turn par le hook ledger (`~/.claude/hooks/ledger-discipline.md` + FALLBACK `ledger-enforce.py`, gelés par `ledger-format-check.py`) ; ici on dit COMMENT le marqueur se DÉCIDE :
- `(inchangée)` = le texte est BYTE-POUR-BYTE celui du tour précédent. Au moindre écart réel, ce n'est pas « inchangée ».
- `(MODIFIÉE)` = le texte a changé, pour quelque raison que ce soit (le chantier a avancé, un chemin/état a bougé, la phrase a été reforgée). En cas de DOUTE, marquer `(MODIFIÉE)` : l'erreur sûre est de faire relire une phrase inchangée, jamais de faire coller une phrase périmée que l'humain croyait stable (asymétrie de risque, même logique que la jauge ON par défaut).
- Le marqueur qualifie LE TEXTE, pas le statut de l'item : une phrase inchangée dont le statut passe ARMÉ→relancé reste `(inchangée)`.
- Premier tour où la phrase apparaît : elle est NOUVELLE, donc `(MODIFIÉE)` (il n'y a pas de tour précédent avec lequel elle coïnciderait).

**Cycle de vie de l'item (états, aligné sur le LEDGER BILATÉRAL).** L'item n'est LÂCHÉ que lorsque la reprise est confirmée FAITE et VALIDÉE, jamais avant :
- **ARMÉ** : bascule recommandée/décidée, phrase forgée -> ré-émission verbatim chaque tour.
- **CONSOMMÉ** (la seule sortie propre) : la reprise a été effectivement LIVRÉE dans la nouvelle conv ET VALIDÉE par l'humain (il a repris, ou il confirme « c'est bon / repris »), OU sa réponse rend la reprise évidemment traitée. Alors seulement l'item sort du ledger. C'est le MÊME critère que « quand fait est fait » du §5 (livré ET validé, jamais à la simple reconstruction) : reconstruction/collage = DÉBUT de la reprise, pas sa fin.
- **KILL / SNOOZE explicite** : l'humain dit « laisse tomber » / « plus tard » -> l'item se tait (mêmes soupapes sacrées qu'`huissier`).
- Structure de l'item (invariant bilatéral) : STATUT (armé/consommé) + le TEXTE VERBATIM + l'ACTION attendue de l'humain (« colle ça dans une conv neuve ») + ce que ça DÉCLENCHE (reprise sans perte) + une demande explicite FAIT/PAS-FAIT tant que non consommé. On ne devine jamais que c'est fait : on le sait par confirmation ou évidence.

**Côté Chat (claude.ai, pas de hook harness).** Même discipline, autre plomberie : pas de zone-jauge émise par un hook, donc l'item vit dans l'ANCRE PROJET / la note-mémoire always-on (l'entrée « REPRISE, TÂCHES & PURGES - par profil », cf. §0 et §9). La phrase de reprise entre dans le paquet de reprise à CHAQUE bascule, et reste VISIBLE dans la réponse (ré-émise verbatim en fin de tour) tant qu'elle n'est pas consommée. La note porte l'item à travers la frontière ; la réponse le RE-SERT verbatim à l'écran. Aucune des deux ne remplace l'autre (note = survie cross-frontière, réponse = étanchéité au scroll).

**Frontière per-profil (cohérente avec §0).** Cet item lourd est pour l'humain (reprise riche). Pour un non-l'humain, la « phrase de reprise » EST son prénom (mécanique 1-mot du §0) : pas d'item de ledger verbatim à ré-émettre, l'entrée pré-câblée dans la note « REPRISE… par profil » suffit. On n'alourdit pas leur reprise triviale.

**Deux items au ledger, jamais fondus : CONTINUITÉ et CAPITALISATION (ordre du 20/07/2026, toutes surfaces).** Verbatim : « Pour une bascule de session, que ce soit sur Code, Code CLI ou Chat, propose de conclure avec le mot "fin" pour déclencher son trigger. » Une bascule transporte l'ÉTAT ; sans moisson elle perd l'APPRENTISSAGE. Toute annonce de bascule porte donc deux items distincts, chacun avec son statut :
- **(a) CONTINUITÉ, côté nouvelle session.** Claude Chat Claude.ai et Claude Code Claude.ai : « colle la phrase de reprise dans une conversation neuve » (l'item ARMÉ ci-dessus). Claude Code CLI : aucun geste pour l'humain, j'ouvre le successeur moi-même (section « Une phrase de reprise ne vise jamais Claude Code CLI », ordre du 07/12/2026).
- **(b) CAPITALISATION, côté ancienne session.** Depuis le 28/09/2026 la moisson passe AVANT la phrase et c'est moi qui la solde (section « Servir une phrase de reprise EST une bascule ») : l'item dit donc d'abord « moisson faite, reçu posé », et le geste restant de l'humain est de fermer l'ancienne fenêtre quand la jauge affiche l'état moissonné (« ↵ Session moissonnée… »). Le mot « fin » ne lui est PROPOSÉ comme geste que si je n'ai pas pu solder la moisson moi-même (pont injoignable, `[moisson-recoltee]` avec sa raison) : alors l'item (b) se lit « tape « fin » dans l'ancienne session pour lancer la moisson », jamais fondu dans l'item (a).

## 2ter. Fraîcheur : une phrase capturée à rebours date du dernier tour qui l'a ÉMISE (gravé le 19/09/2026)

Le lanceur de reprise (Code/CLI) tire la phrase du DERNIER message qui l'a émise (`transcript:a-rebours`), pas du dernier
tour qui a travaillé. Le 19/09, 18 gestes et 113 minutes séparaient la phrase capturée de la fin du fil ; entre les deux,
l'envoi au groupe client qu'elle ordonnait encore (« IL NE RESTE QUE L'ENVOI ») était parti. Servie telle quelle, elle
faisait DOUBLER un acte irréversible.

- **Côté mécanique (Code/CLI)** : `phrase_reprise.py` mesure les gestes posés APRÈS la phrase et l'estampille SUR SA LIGNE
  (`[PHRASE CAPTUREE AVANT n GESTES ET m MIN DE TRAVAIL : ... SONDER l'artefact de chaque acte qu'elle ordonne AVANT de le
  refaire]`) ; fraîcheur inconnue = phrase intacte, jamais un zéro inventé.
- **Côté lecteur (toute surface, Chat compris)** : une phrase de reprise qui ordonne un acte tourné vers l'extérieur (envoi,
  publication, commit, message à un client) se traite comme PÉRIMÉE jusqu'à preuve du contraire : sonder l'artefact de
  résultat (reçu d'envoi, bulle côté destinataire, commit sur origin) AVANT de refaire l'acte. Le bus et le transcript du
  prédécesseur se lisent au tour 1, avant le premier geste, même si la phrase est précise et sûre d'elle : c'est quand elle
  l'est le plus qu'on vérifie le moins.
- **Côté émetteur** : après tout acte irréversible, ré-émettre la phrase de reprise (MODIFIÉE) dans le même tour, pour que
  l'extraction à rebours tombe sur un état vrai.

Leçon : `lessons/2026-09-19-une-phrase-de-reprise-capturee-a-rebours-date-du-dernier-tour-qui-l-a-emise.md`.

## Le handoff rendu juste après une bascule peut être celui d'AVANT (gravé le 16/12/2026)

`geste0` et `dernier_handoff` lisent le miroir R2, republié toutes les 30 minutes seulement ; GitHub n'est lu d'abord que si le jeton du Worker est valide (refusé, code 401, le 16/12/2026). Vécu deux fois : le 15/12/2026 à 10:53 et le 16/12/2026 à 00:54, une reprise collée quelques minutes après la poussée a reçu l'ancien handoff. Rattrapé les deux fois par « Lis sur origin/main », écrit dans la phrase de reprise.

- **Côté sortant.** Déclencheur : je viens de pousser sur `main` un handoff et son `_LATEST.json`. Geste, AVANT de servir la phrase de reprise, depuis le worktree qui a poussé : `python engine/r2_state_publish.py --chantier <slug>`. Il relit `origin/main`, publie les deux fichiers, les relit sur R2 et nomme le handoff désormais rendu. Code 0 exigé ; code 2 = rien de publié, la cause est dite. Option inconnue = copie du dépôt en retard : la jouer depuis un worktree posé sur `origin/main`. La phrase de reprise garde « Lis sur origin/main » : c'est le filet si la publication a été sautée.
- **Côté entrant.** Déclencheur, l'un des deux suffit : le handoff rendu ne porte pas la session (`2026-..#N`) que nomme la phrase de reprise ; ou son champ `source` dit « miroir R2 » avec une dernière passe antérieure à la bascule. Geste, avant tout autre : `git fetch -q origin`, puis `git show origin/main:handoffs/<slug>/_LATEST.json` et le handoff pointé (depuis Claude Chat, par le pont). `source` = « origin/main » : rien à relire.

Leçon : `lessons/2026-12-16-chat-11-geste0-rend-un-handoff-perime-apres-une-bascule-recente.md`. crv: branchement-team 2026-12-16#14.

## Le négatif se DÉRIVE d'une lecture, et le ledger ne traverse la bascule que par un fichier (gravé le 23/09/2026)

À la reprise, « rien ne t'attend » ne se déduit JAMAIS du silence du fil : il se lit dans `ledger_ouvert` du `handoffs/<chantier>/_LATEST.json` du prédécesseur, dans `state/livraisons-en-attente.md`, `state/forks-l'humain.json` et `signals_ouverts`. Symétriquement, à la bascule, le prédécesseur grave ses items RÉELLEMENT en attente d'un geste de l'humain dans `ledger_ouvert` (`action_proche`, `sonde` = une commande, `statut` open|snooze|kill, `reprises` N), et n'y écrit jamais un geste qui est le mien (publier, maintenir, diffuser, déployer, merger, pousser : ça se FAIT). Cas fondateur du 17/09 (plugin la-solution-chat), corps et automatisme : `huissier-de-livraison` G23 ; gardes `engine/hooks/ledger_perimetre_gate.py` (PreToolUse) et `engine/hooks/ledger_negatif_gate.py` (Stop), banc `engine/hooks/banc_ledger_bascule.py`. Chat claude.ai : pas de hook, ce paragraphe est la garde.

## 3. Stockage (transitoire, à déclenchement étroit)

Stocker le paquet là où il survit et se retrouve : un **dossier-reprise-<projet>** à déclenchement étroit s'il est volumineux (pattern dossier dans memoire-gouvernance), ou une section « Reprise en cours » du profil concerné s'il est compact. Laisser un **pointeur** (note) pour que la nouvelle conversation le capte. C'est un TRANSITOIRE : son contenu est déversé vers l'externe et seul le pointeur s'élague une fois la reprise consommée (cf. §5).

## 4. Reprendre sans omission

Dans la nouvelle conversation : charger le paquet EN ENTIER, reconstruire le registre des décisions et des contraintes, ré-intégrer chaque instruction porteuse, inventorier les pièces jointes, ancrer l'état (une ligne pour redressement) puis AGIR de façon décidée (voir « Reprise décidée »). C'est la discipline du registre de décisions appliquée d'une conversation à l'autre.

## 5. Déverser, puis élaguer le pointeur transitoire

Une fois la reprise faite et le projet repris (ou clos), le VERBATIM du paquet est DÉVERSÉ vers l'externe (repo de logs / `journal-de-bord`, réservoir non borné, jamais perdu) ; seul le POINTEUR transitoire en note s'élague (TRANSITOIRE-FAIT, voir le tri d'obsolescence dans `memoire-gouvernance`), et seulement APRÈS sha + round-trip. On ne comprime ni ne jette le contenu : on déverse, et l'index always-on se désencombre du pointeur consommé. *Doctrine souveraine `extension à volonté` : abroge l'ancien « supprimer le paquet », qui jetait du contenu.*

**Quand « fait » est-il fait (né d'un ratage réel) :** un transitoire de reprise ne s'élague qu'une fois le travail qu'il protège LIVRÉ ET VALIDÉ par l'utilisateur, jamais à la simple reconstruction des fichiers. Supprimer la note à la reconstruction retire les décisions gravées (gabarit, choix actés) au moment exact où la production en a besoin. Reconstruction réussie = début de la reprise, pas sa fin.

## 6. Persistance des fichiers porteurs (chiffrée : R2 principal + fallback public, prouvé)

Le paquet de reprise textuel (sections 2 et 3) couvre les décisions et le contexte ; cette section couvre les FICHIERS binaires porteurs (PDF validés, sources, assets) qu'aucune couche mémoire ne peut transporter.

**Fait établi (testé en conditions réelles, juin 2026) :** le dossier des compétences ne persiste PAS les fichiers annexes entre conversations ; seuls les SKILL.md installés survivent. Le canal interne est donc mort pour les binaires. **Le canal PRINCIPAL est désormais R2 (bucket `[bucket]`)**, le stockage objet privé de l'écosystème (même bucket que le forward et les miroirs), overwrite natif, pas d'expiration subie, connu des surfaces de lecture. Les hébergeurs publics (x0.at, litterbox) sont RÉTROGRADÉS en dernier fallback public, CONSERVÉS, jamais supprimés (voir garde dure ci-dessous).

**À la bascule (côté sortant) :**
1. Rassembler les fichiers porteurs du moment dans une archive `tar.gz`.
2. Chiffrer : `openssl enc -aes-256-cbc -pbkdf2 -pass pass:<clé aléatoire forte>` (la clé ne vit QUE dans la mémoire du compte ; l'hébergeur ne voit que du bruit). Le chiffrement précède TOUT téléversement, quel que soit le canal.
3. **Canal PRINCIPAL = R2 (`[bucket]`) :** téléverser l'archive chiffrée sous une clé stable (ex. `reprise/<projet>/<vNN>.tar.gz.enc`) + un pointeur. Overwrite en place à chaque bascule, aucun lien à renouveler.
4. **Canal(aux) FALLBACK PUBLIC (rétrogradés, JAMAIS supprimés) :** en plus de R2, garder au moins un hébergeur public, longue durée (ex. x0.at) et/ou filet court terme (ex. litterbox, 72 h), User-Agent navigateur. **GARDE DURE (ordre) : on ne DÉSARME jamais un canal (x0.at/litterbox) tant que le round-trip du remplaçant (R2) n'est pas CONFIRMÉ** ; ils restent le repli public si R2 est indisponible. Cible = ≥2 canaux INDÉPENDANTS (R2 + public), cf. `redondance-multi-canal`.
5. Noter en mémoire : TOUS les pointeurs (clé R2 + URLs publiques), la clé de chiffrement, le sha256 de l'archive chiffrée.
6. Rafraîchir R2 et les liens publics à CHAQUE bascule pour les fichiers porteurs du moment (les liens publics courts expirent, le contenu évolue ; R2 s'écrase en place).

**À la reprise (côté entrant) :**
1. Récupérer l'archive chiffrée depuis R2 (`[bucket]`) EN PREMIER ; fallback sur les hébergeurs publics (UA navigateur) si R2 est indisponible. Vérifier le sha256 contre la note, déchiffrer, extraire.
2. Vérifier l'intégrité des fichiers extraits (lisibilité, pages, empreintes si notées).
3. Réclamer les fichiers à l'utilisateur = ultime recours, jamais le réflexe.

**Système flag-de-version (convention NON optionnelle, née du bug réel v5→v9).** Bug racine, vu trois fois : soit la clé/le pointeur vivaient SEULEMENT dans le fil (illisibles à la reprise, bug v5), soit la note de version n'était pas mise à jour à chaque bascule (flag périmé de 3 versions v6→v9, parce que la convention dépendait de ma vigilance et a sauté aux bascules v7/v8/v9). Gravé ici pour que ce ne soit plus optionnel :

- **À CHAQUE bascule, AVANT de clore le fil** (jamais « quand j'y pense ») : écrire dans la note de persistance dédiée un **flag de version** = `COURANT vNN` (supersède le précédent) avec les 2 URLs + le sha256 + la **CLÉ**. Garder COURANT + PRÉCÉDENT dans l'INDEX de la note, élaguer les pointeurs plus vieux (le verbatim de chaque version reste dans le repo de logs : on élague l'index, jamais le contenu, `extension à volonté`). La clé vit en mémoire (note) ET dans le fil : double filet, jamais l'un seul.
- **À la reprise, la CASCADE des convs récentes est le PREMIER geste** (`recent_chats` décroissant) pour trouver le dernier handoff **PAR [noeud] DATE**. [SUPERSÉDÉ 10/08 pour l'outil : étage 1 de l'« Ordre des sources » (`dernier_handoff(chantier)` ou `_LATEST.json`, puis `lire_bus`). Ce qui RESTE de cette puce : la note de version retarde ; « la conv la plus récente fait autorité » et « la cascade gagne » se lisent au sens d'origine (lecture retenue le 07/12/2026), le contenu vivant [noeud] domine le pointeur dérivé, et ce vivant se lit par La Solution d'abord] La note de version RETARDE (la mémoire dérivée se régénère en arrière-plan) : c'est un FILET, **jamais le primaire**. La conv la plus récente fait autorité ; si le flag et la cascade divergent, **la cascade gagne**.
- **Récupérer et déchiffrer SEUL**, jamais demander la clé à l'utilisateur (elle est dans la note ET dans le dernier fil).
- Pour un chantier doté d'un **registre de chantier** (voir `registre-de-chantier`), l'état canonique est la **base R**, lue APRÈS la cascade [SUPERSÉDÉ 10/08 : lue après le handoff et le bus, étage 1] ; le handoff n'est plus que l'amorce qui pointe vers R.

Le réflexe comportemental (cascade-d'abord [SUPERSÉDÉ 10/08 : La Solution d'abord, cf. « Ordre des sources »], ne jamais s'ancrer sur une représentation périmée) vit AUSSI dans la couche always-on (maxime de checkpoint) pour mordre même hors de cette compétence ; ici vit le DÉTAIL mécanique de la convention. Les deux se renforcent, ils ne se doublent pas.

**Standard gouvernant (composé, gravé le 20/06/26).** Les doublements de ce §6 (double hébergeur, clé en mémoire ET dans le fil, COURANT plus PRÉCÉDENT, cascade plus flag) ne sont pas ad hoc : ils IMPLÉMENTENT le standard de `redondance-multi-canal` (au moins 2 canaux indépendants, vérifiés par empreinte, rafraîchis en cadence ; jamais de point unique). Ici vit le mécanisme éprouvé ; là vit le principe qui l'impose et l'audit d'indépendance des hôtes. La dégradation quand les canaux tombent reste `fallback-partout` (maxime), distincte de la redondance.

**Hygiène :** la note de persistance est un TRANSITOIRE de projet ; projet clos, on supprime la note ET on laisse expirer les liens. Toujours annoncer à l'utilisateur où transitent ses données.

## 7. Persistance textuelle portée par l'utilisateur (export-import, gravé 16/06/26)

Le §6 transporte les FICHIERS binaires par canal chiffré. Cette section couvre l'ÉTAT DE TRAVAIL TEXTUEL (décisions, état du chantier, tâches, leçons) sous une forme que l'utilisateur garde lui-même et re-téléverse dans une conversation neuve pour reprendre SANS PERTE, indépendamment de la compaction ET du cloisonnement (les notes mémoire ne franchissent pas une frontière de projet ; un fichier, si).

**Le canal.** Produire un `.txt` exhaustif et léger du paquet de reprise (§2), le présenter à l'utilisateur qui le garde (quasi en local) et le ré-attache en tête de la nouvelle conversation. C'est le paquet textuel du §2 rendu portable, qui franchit les frontières là où la note de reprise reste collée à son espace.

**Garde-fou (impératif).** Un `.txt` est en CLAIR. Il ne porte QUE de l'état de travail non sensible. Tout contenu sensible (données perso, identifiants, juridique) ne passe JAMAIS par le `.txt` : il transite par le canal chiffré du §6, jamais autrement.

**Limite d'exhaustivité.** Un `.txt` généré depuis un PROJET ne peut pas inclure les notes mémoire verbatim (illisibles depuis cet espace). Pour une exhaustivité totale incluant les notes, générer le `.txt` depuis l'espace qui les contient, ou y appender un export de `memory_user_edits view`.

**Statut.** Stopgap validé en attendant l'automatisation par la maxime de checkpoint ; canal plus robuste que la note de reprise pour l'état TEXTUEL cross-frontière. Verdicts du 16/06 : skill-check = intégrer ici (pas une compétence parallèle), council = concept sain, à pressure-tester au fil des cycles.

## 8. Choix du canal de reprise (par frontière, gravé 16/06/26)

Quatre porteurs pour une reprise ; choisir par FRONTIÈRE, et toujours préférer un canal HANDS-FREE (ne jamais imposer un ré-attachement à l'utilisateur si un canal sans action existe).

- **Même espace** (hors-projet → hors-projet, ou même projet) : les NOTES portent déjà la reprise (overlay, §2-3), visibles à destination → hands-free, l'utilisateur ne donne que le prompt. Pour un fichier consolidé persisté en plus, le §6 (réseau chiffré) le porte aussi sans ré-attachement (pointeur en note). Défaut = les notes ; §6 en complément.
- **Cross-frontière de PROJET** : les notes ne suivent pas, ET le pointeur §6 reste PIÉGÉ dans l'espace source (la note qui le porte n'est pas visible à destination). Ne traversent que : (a) un dossier-reprise enveloppé en **SKILL.md** (niveau compte, s'auto-charge à destination, une install puis hands-free) = le bon outil ; (b) à défaut un **.txt porté par l'utilisateur** (§7, ré-attachement) = dernier recours.
- **Règle.** Toujours viser un canal hands-free (notes, §6, ou SKILL.md auto-chargé). Le .txt user-held (§7) n'est le défaut que si rien d'autre ne traverse et qu'aucune install n'est possible. Ne pas faire re-porter un fichier à l'utilisateur par réflexe.
- **Enrichissement différé (demande l'humain, 16/06) :** automatiser le dossier-reprise-enveloppé-en-SKILL.md pour le cross-frontière hands-free.

Né d'un raté (16/06) : reprise même-espace proposée en .txt user-held alors que les notes la portaient déjà hands-free.

## 9. Handoff consolidé pour chantier complexe (primauté par complexité, gravé 16/06/26)

Le §8 choisit le canal par FRONTIÈRE ; ici on choisit le PORTEUR par COMPLEXITÉ. Né d'une reprise réelle réussie (chef d'orchestre, 16/06). L'état critique d'un chantier multi-sessions n'est PAS le durable (il survit en notes), c'est le contexte NON committé d'apparence secondaire mais capital : dépendances gatées, calibrages, liens et clés exacts, décisions en vol. Ce contexte-là, l'overlay en note le compresse ou le laisse dériver entre sessions ; le handoff, lui, le DÉVERSE intégral vers l'externe (réservoir non borné), jamais comprimé (`extension à volonté`).

**Règle, selon le cas.**
- **Chantier complexe / fidélité-critique** (contexte non committé capital, dépendances gatées) : le PORTEUR PRINCIPAL est un **handoff consolidé**. Un seul fichier d'état de travail, rédigé délibérément en FIN de session (contexte le plus riche), persisté HANDS-FREE par le §6 et récupéré sans rien demander (l'utilisateur ne donne que le prompt de reprise). Les notes se réduisent à un pointeur mince plus la surface always-on. Le handoff est la source de vérité de l'état de travail ; les notes sont le filet.
- **Reprise simple** : les notes restent le défaut (§8). Un handoff consolidé serait du superflu.

**Règle de fraîcheur (handoff vs notes).** Si un handoff consolidé persisté ET l'overlay en note coexistent et DIVERGENT, le handoff le plus frais l'emporte pour l'état de travail (il a été écrit avec le contexte complet de fin de session) ; la note reste le filet, pas la vérité fine. Le handoff doit le DÉCLARER explicitement (« ce fichier supersède l'overlay là où ils divergent »).

**Garde de reprise.** CASCADER les convs récentes EN PREMIER pour identifier le dernier handoff par la date [SUPERSÉDÉ 10/08 pour l'outil : étage 1 de l'« Ordre des sources », la plateforme à l'étage 3] (le flag de version en note RETARDE, cf. le système flag-de-version au §6) ; ne jamais partir déchiffrer une version sur la seule foi du flag mémoire (bug réel v6→v9). Vérifier le handoff (sha256) AVANT de s'y fier ; décoder les notes par CONTENU, jamais par numéro (la numérotation glisse après chaque purge) ; en revanche les fichiers handoff/log du store suivent la convention de nommage de `journal-de-bord` (`NNNN-AAAA-MM-JJ-HHMMSS-<chantier>`, `NNNN` = ordre global donc tri par NOM = chronologique fiable, pointeur `_LATEST.json` pour la reprise directe, noms neutres et formats régionaux à l'affichage seulement) : pour EUX le tri par nom EST fiable. Clé ou binaire sensible : §6 uniquement ; le garde-fou clair-contre-chiffré du §7 s'applique au texte du handoff.

**Logique de reconstitution (gravé 18/06/26).** Reconstituer un état, c'est puiser au VIVANT d'abord : les convs récentes lues À FOND plus le disque et les notes courantes. [SUPERSÉDÉ 10/08 pour l'outil : le VIVANT se lit par La Solution d'abord (bus, `dernier_forward`, `lire_transcript` pour le fil entier), la plateforme à l'étage 3] Un artefact persisté (bundle, base R, flag) ne fait autorité que CONFIRMÉ à jour ; sinon il est DOMINÉ, on DIFFÈRE contre lui, on ne s'y ancre jamais. La cascade est EXHAUSTIVE : re-tirer plus profond si besoin, un résultat vide ou un résumé ne vaut pas autorité, on lit le contenu réel. Hiérarchie : handoff > conv précédente > résumé ; mots réels de l'utilisateur > paraphrase. C'est le versant MÉCANIQUE de la maxime M2 (garde pré-action « source précise ET vivante ») ; la gâchette opérationnelle est le marqueur de fraîcheur de `registre-de-chantier` (écart non nul = snapshot R dominé, on puise au vivant). Née d'un dérapage réel (reprise v16 : ancrage sur un snapshot périmé contre l'état vivant) consigné comme incident #001-racine dans R.

**Flag de continuité de chantier (gravé 18/06/26).** SOURCE DE VÉRITÉ de ce mécanisme (le détail vit ici ; `[competence-privee]` ne porte que la couture côté portail). Trou comblé : « C'est l'humain » seul est un signal d'IDENTITÉ, pas de reprise, donc sans flag j'annonce et je redemande le cap au lieu d'exécuter (raté réel). FIX : quand c'est MOI qui demande de basculer en plein chantier, je pose un flag dans le handoff (« CHANTIER ACTIF, reprise directe sur [le geste suivant selon R] ») reflété dans R ; à l'ouverture, ce flag bascule `[competence-privee]` du mode annonce au mode « Reprise décidée » (cf. section dédiée plus haut) et j'exécute le geste suivant sans redemander le cap. Gardes :
- le flag est un POINTEUR vers un cap DÉJÀ décidé, pas une autorité neuve ;
- DOUBLE CONDITION : flag armé ET chantier ouvert dans R, sinon inopérant (anti flag-fantôme) ;
- il pointe vers « le geste suivant SELON R à l'ouverture », jamais un geste gelé d'avance ;
- PLUSIEURS flags armés : annoncer et demander (vrai fork), ne pas deviner ;
- gardes de fraîcheur NON court-circuitables : cascade d'abord [SUPERSÉDÉ 10/08 : « Ordre des sources » d'abord ; la garde reste non court-circuitable], R lu en premier, ancre « Quoi de neuf » d'une ligne, anti-incident #001, corroboration d'identité par la cascade avant un geste spécifiquement-l'humain ; le portail reste ARMÉ pour capter une bifurcation explicite ;
- le flag remplace SEULEMENT « je redemande le cap », rien d'autre.

Garde auto-limitante : la PRÉSENCE du flag EST la condition d'activation ; pas de flag armé, comportement inchangé.

## 10. Recoupement inter-conversation (branches concurrentes, gravé le 18/06/26)

Les §6 et §9 gèrent la SUCCESSION LINÉAIRE d'un même fil (COURANT / PRÉCÉDENT). Cette section couvre le cas ORTHOGONAL : DEUX fils (ou plus) mutent l'écosystème EN PARALLÈLE, et à la reprise il faut recroiser leurs corps sans qu'un fil ÉCRASE le travail de l'autre. Né d'un besoin récurrent réel (merges veille-techno, recoupement skills, Lot 3 fraîcheur).

**Cette section ne REDÉFINIT rien (garde 10e homme anti-accrétion) : elle ORCHESTRE des mécanismes existants.** Elle renvoie à : la **pluralité-de-flags** de la maxime M1 (plusieurs flags armés à l'ouverture → annoncer et demander lequel, vrai fork) ; le **système flag-de-version** du §6 (qui détient la version persistée la plus fraîche) ; le **marqueur de fraîcheur** de `registre-de-chantier` (un écart non nul des DEUX côtés signale un corps réellement partagé).

**Gâchette économique :** ne poser un recoupement QUE sur les corps PARTAGÉS, c'est-à-dire touchés par les deux fils (écart non nul des deux côtés, repéré via le marqueur de fraîcheur). Des fils orthogonaux, qui ne touchent pas les mêmes corps, n'ont RIEN à recroiser : ne rien poser.

**Sortie minimale (trois points, pas un de plus) :**
- (a) quels corps les fils ont touchés EN COMMUN ;
- (b) qui détient la version la plus FRAÎCHE de chacun ;
- (c) l'ORDRE d'application : qui atterrit d'abord, qui se greffe ensuite sur l'état POST-atterrissage **LIVE** (l'installé + le handoff le plus frais, maxime M2), jamais sur un snapshot.

**Édition INCOMPATIBLE du même corps → ESCALADE à l'utilisateur avec les DEUX versions, JAMAIS de merge silencieux.** Discipline de pré-prod : ne pas faire passer pour mergé ce qui exige un arbitrage humain. Les éditions COMPATIBLES se FONDENT en une seule section (pas deux édits qui s'écrasent).

**Gravure dans le merge, jamais en piécemeal.** Le recoupement s'exécute dans un fil dédié qui lit l'INSTALLÉ et le handoff le plus frais, greffe les améliorations des deux côtés, puis persiste un bundle consolidé. Ne pas graver un corps pendant qu'un autre fil l'édite encore (collision).

**Versant pose : concurrence d'écriture vive (gravé le 19/06/26).** Le reste du §10 réconcilie APRÈS coup ; ce volet sécurise PENDANT que deux fils ou plus tournent et écrivent en même temps, pour paralléliser sans « se tirer les cheveux sur la mémoire » (l'humain, sess.6). Contrainte dure qui commande tout le design : le seul canal entre deux fils vivants est la mémoire, et elle se propage avec LATENCE. Il n'existe donc AUCUNE exclusion mutuelle fiable au runtime, et le prétendre serait une fausse assurance (honnêteté pré-prod). Le protocole en tient compte :
- **Plancher de sûreté = l'ADD.** Le seul invariant qui tient malgré la latence : un ADD ne détruit rien. La discipline d'écriture unitaire reste celle de `memoire-gouvernance § Édition parallèle` (re-view juste avant, merge additif, ancre de contenu, ADD plutôt que REPLACE) ; ce volet ne la redéfinit pas, il l'encadre.
- **Propriété décidée au SPAWN, pas au runtime.** Comme on ne peut pas se synchroniser en direct, on PARTITIONNE la propriété en amont, à l'ouverture du fil parallèle, avant que les fils divergent. Le fil qui pose déclare dans son handoff/flag les notes et corps CHAUDS qu'il s'arroge pour la session.
- **Propriétaire de persistance unique.** Une seule conversation à la fois bumpe le pointeur de persistance, R et la note maxime. Les autres fils les LISENT, ne les réécrivent jamais.
- **Non-propriétaire : différer, stager, escalader.** Un fil qui doit modifier un corps ou une note possédé(e) par un fil vivant n'écrit pas dessus : il consigne son delta en staging (handoff ou note dédiée) et l'escalade au merge (versant reprise ci-dessus).
- **Le claim est ADVISORY.** Une ligne de claim visible sur la note chaude aide quand la latence le permet, mais n'est JAMAIS une garantie. Corollaire : un claim périmé (fil abandonné) ne BLOQUE jamais rien, il est DOMINÉ par le vivant (maxime M2) et ignoré à la reprise. Pas de deadlock possible, par construction.
- **Gâchette économique (même esprit que le reste du §10).** Cérémonie de propriété UNIQUEMENT sur ce qui est toujours-chaud-ET-partagé (pointeur de persistance, R, note maxime) plus tout corps que DEUX fils vivants comptent graver. Fils orthogonaux : rien à poser, comportement inchangé.
- **Libération auto.** Les claims s'éteignent à la fin du fil (même logique auto-limitante que le flag de continuité : la présence du claim EST la condition, son absence vaut comportement normal).
- **Défaut sans partition explicite (le cas courant : deux fils ouverts sur « C'est l'humain »).** On dégrade proprement, jamais vers la casse silencieuse : discipline ADD partout, « seul le propriétaire de persistance de facto bumpe le pointeur », et la CASCADE à la reprise (PRIMAIRE sur le pointeur) [SUPERSÉDÉ 10/08 pour la plateforme en premier : cette cascade est l'« Ordre des sources » ; « primaire sur le pointeur » reste, le vivant domine le pointeur] détecte la divergence pour que le versant reprise réconcilie. Pire mode de défaillance (deux bumps concurrents du pointeur) : rien de réel n'est perdu, le bundle non pointé existe toujours et la cascade le retrouve.
- **Au DOUTE compatible/incompatible sur une note chaude : traiter comme INCOMPATIBLE et escalader.** Ne jamais fondre en silence ce qui pourrait exiger un arbitrage (discipline de pré-prod, cohérente avec la règle d'escalade du versant reprise).

**Mots (déclencheurs, verrouillés par l'humain le 19/06/26 ; alignés sur sa qualif « fil parallèle / parallélisation »).** Côté POSE (arme le recoupement ET ouvre la déclaration de propriété) : « fil parallèle, pose le recoupement », acronyme **fppr**. La déclaration de propriété qui suit : « fil parallèle, je prends [notes/corps] ». Côté REPRISE : « recoupe les fils parallèles », « recoupe les fils », « recroise avec l'autre conv ». Repli descriptif, jamais un mot magique : « un autre fil en parallèle touche au même écosystème ; à la reprise recroise les deux et n'intègre que les améliorations, sans écraser ». Garde anti-copier-coller habituelle (inerte si noyé dans un paste).

---

## Servir une phrase de reprise EST une bascule : la moisson passe AVANT, dans le même tour (gravé le 28/09/2026)

Signalé par l'humain, verbatim : « fin, cdo quand on me donne une phrase de reprise, on lance la moisson avant non ? ».
Récurrence : 31/07, 06/09, 28/09. Les déclencheurs de la checklist de clôture sont des MOTS de l'humain (« fin »,
« on clôt ») ; une bascule que je déclenche moi-même, jauge au rouge, n'en prononce aucun. Or servir une phrase de
reprise ferme la session de fait : ce qui n'est pas moissonné à cet instant part avec la fenêtre.

- **Déclencheur** : je m'apprête à écrire une phrase de reprise, OU la jauge atteint 55 %.
- **Geste** : la checklist en neuf points de `bilan-de-livraison` tourne AVANT, dans ce tour ; la phrase est re-servie
  EN DERNIER avec l'état de moisson (item 8). Ordre MOISSON puis BASCULE, jamais l'inverse (canon jauge, COHER-F2).
- **Jamais** de phrase de reprise sans moisson SOLDÉE : `[moisson-faite]` ET jauge fléchée dans la même réponse
  (durci le 11/10/2026). `[moisson-recoltee]` ne passe plus que si la réponse dit POURQUOI le pont est injoignable.
- **Solde depuis Chat et Code de l'app, en UNE commande par le pont** (`run_powershell`), leçons déjà poussées :
  `if((hostname) -ne '[noeud]'){ exit 9 }; $py=@('[profil-utilisateur]','[profil-utilisateur]')|?{Test-Path $_}|select -First 1; & $py [racine-locale] --session <id> --pourcent <X> --lecon lessons/<a>.md --skill-check <verdict>`.
  Interpréteur par son chemin : sous le pont (compte Système), `python` n'est pas dans le PATH (mesure du 16/12/2026).
  Il vérifie les leçons sur `origin/main`, appelle `moisson-fin-session.py solde` sous le profil PC et rend
  `[moisson-faite]` et la ligne de jauge fléchée à recopier telles quelles. Code 2 = refus, la phrase ne se sert pas.
- **Automatisme** : contrôle C17 de `engine/garde_de_sortie.py` (phrase servie = en-tête « phrase de reprise » suivi d'un
  bloc ``` ou d'un `[SUCCESSEUR-DE` ; une mention en prose ne mord pas), appliqué au Stop par `reprise-surface-stop.py`
  sur le CLI, et joué par le pont sur Chat et Code de l'app (une ligne des préférences rappelle la règle, elle ne
  l'exécute pas : leçon `lessons/2026-10-11-une-regle-cablee-en-hook-cli-n-existe-pas-sur-chat.md`).
- Leçon : `lessons/2026-09-28-une-phrase-de-reprise-est-une-bascule-la-moisson-passe-avant.md`.
- **Jambe PROPAGATION, côté sortant (07/12/2026).** Moisson faite, avant de servir la phrase : si elle a produit
  au moins une leçon fraîche non encore propagée, `propagation-de-lecons-live` s'exécute (bus passif par défaut,
  push actif seulement sous ses trois conditions) ; aucune leçon fraîche, jambe inerte, coût nul. Cette compétence
  porte le DÉCLENCHEMENT, elle exécute la propagation ; la jambe vaut aussi pour BSP (étape 2bis ci-dessous).
- **Ouvrir le successeur exige le REÇU (29/09/2026, 4e occurrence, l'humain : « si tu as lancé son successeur, tu aurais dû
  lancer la moisson de fin cdo non ? »).** La moisson n'est FAITE que lorsque `moisson-fin-session.py solde <sid> <n>
  <noms> --skill-check <verdict>` a écrit `~/.claude/moisson/<sid>.recu.json` ; des notes gravées sans solde ne comptent
  pas. Ordre imposé : leçons gravées, skill-check, phrase de reprise ÉCRITE et lanceur DÉPOSÉ, puis SOLDE, puis
  `ouvrir_successeur.py --sid <sid>`. **Un reçu ANCIEN ne compte pas** (récidive du 19/10/2026 : reçu de la veille, une journée de travail après lui, successeur ouvert sans moisson) : l'organe refuse un reçu antérieur de plus de 30 min à la dernière activité du fil. **Le SOLDE vient après la DERNIÈRE écriture** (08/10/2026, l'humain : « la jauge
  n'avait plus buggué depuis longtemps [...] trouve ») : `jauge_cloture` compte tout Write/Edit postérieur au reçu
  comme un nouveau mandat (`productions_depuis_recu`), et la flèche ↵ tombe. Cas payé : solde, PUIS `phrase.txt` écrit
  par Write pour déposer le lanceur, flèche affichée quand même, refusée par `jauge_sortie_gate`. Une écriture tardive
  inévitable : re-solder après elle. Leçon mémoire : `moisson-solder-en-dernier-apres-tout-write`.
  Automatisme : `engine/boucle/ouvrir_successeur.py` REFUSE d'ouvrir le successeur sans ce reçu (code 6, banc
  `banc_moisson`), `--sans-moisson` pour passer outre en connaissance de cause. Leçon :
  `lessons/2026-09-29-lancer-le-successeur-exige-le-recu-de-moisson.md`.

## Nuance : MOISSON portée par la phrase de reprise (parité Chat, ordre 19/07/2026)

Sur **Code/CLI**, la moisson de fin de session (relire toute la session et graver les leçons non tirées
sur le coup) est automatisée par des hooks : `moisson-fin-session.py` en `UserPromptSubmit`/`SessionEnd`/
`SessionStart`. Voir la note mémoire `moisson-fin-de-session`.

Sur **Chat claude.ai, aucun hook n'existe.** Le SEUL véhicule qui traverse la frontière d'une
conversation à l'autre est **la phrase de reprise elle-même**, c'est du texte que l'humain colle. Elle
devient donc le porteur de la moisson. Déclinaison différente, résultat identique.

### Ce que TOUTE phrase de reprise doit désormais porter
1. **L'ordre de moisson de la conversation quittée**, en clair dans la phrase :
   `MOISSON DUE, conversation <id/date> : leçons non encore gravées.`
2. **L'état de la dette** s'il en existe une d'une conversation antérieure, avec sa **revendication** :
   `MOISSON EN COURS par <conversation> depuis <heure>` → la conversation qui lit cette mention
   **ne refait pas le travail** (double gravure = mémoires en double). La revendication se périme
   après ~30 min, exactement comme côté Code.
3. **Le processus se lance EN MÊME TEMPS que la reprise**, pas après : la nouvelle conversation
   commence par solder la dette, puis enchaîne sur le sujet. Elle peut l'annoncer en une ligne.

### Ce qui est RENDU À l'humain (les deux surfaces, non négociable)
Une moisson ne se solde pas en silence. À la fin, **lister les leçons retenues et, pour chacune,
CE QU'ELLE ÉVITERA OU APPORTERA à l'avenir**. Une leçon que l'humain ne peut pas relier à un bénéfice
concret ne lui sert à rien, il ne peut ni la contester, ni s'appuyer dessus. Format :
`<leçon en une ligne> → évite désormais : <le ratage concret qu'elle empêche>.`

### Garde
**Gain net ou silence** : zéro leçon gravée est une réponse valide et souvent la bonne. Ne jamais
transformer une friction isolée en règle, ne jamais gonfler la liste pour paraître productif.
Et **ne jamais solder une moisson non faite** : le reçu deviendrait un mensonge persistant, pire
que pas de mécanisme du tout.


## Le dépôt AUTOMATIQUE du lanceur de reprise (gravé le 24/07/2026, ordre)

À la fin de chaque session, la phrase de reprise ne se recopie plus à la main : elle **se dépose**.
Un couple naît sur le Bureau, `# RELANCE - <chantier>.cmd` et son `# RELANCE - <chantier>-phrase.txt`.
Double-clic, une session Claude s'ouvre au bon endroit avec la phrase COMPLÈTE déjà envoyée.

**Contrat dur de l'humain** : la phrase embarquée garde la même qualité et la même exhaustivité
qu'une phrase rédigée à la main. La longueur n'est pas le critère, la **complétude** oui. Un garde
vérifie quatre sections nommées (surface pleinement qualifiée, état sondé, reste à faire, brief
source) et, si l'une manque, **injecte l'ordre de compléter** plutôt que de déposer une phrase
pauvre en silence. Le hook ne rédige jamais la phrase : il la capture, la valide, la dépose.

**Le patron du `.cmd`, et pourquoi chaque détail est non négociable** (chacun est un bug déjà payé) :

1. La phrase vit dans un `.txt` SÉPARÉ, lu par `Get-Content -Raw`. Jamais embarquée. C'est le fix de
   la troncature à 222 caractères qui a coûté un chantier entier.
2. **Échappement CRT Windows avant l'appel** : `claude $p` nu passe les guillemets NON échappés à
   l'exécutable, et chaque `"` de la phrase ouvre ou ferme un argument. Mesuré : 4687 caractères et
   18 guillemets arrivaient en **739 caractères sur 14 arguments**. Le bug que ce mécanisme existe
   pour tuer, réintroduit par la porte de derrière. L'échappement s'écrit avec `[char]34` et
   `[char]92`, sinon le guillemetage BATCH casse et le `.cmd` cesse d'être ASCII pur.
3. `%~dp0` pour que le couple reste déplaçable ensemble ; un titre de fenêtre toujours fourni à
   `start` (sinon le premier argument quoté est mangé comme titre) ; `.txt` en UTF-8 **avec** BOM,
   `.cmd` en **ASCII pur** ; jamais `-ExecutionPolicy Bypass`, jamais de re-spawn de `powershell.exe`.
4. Idempotence et conservation : un lanceur par chantier, l'ancienne phrase **archivée** avant tout
   remplacement, plafond de 3 couples à la racine [CORRIGÉ le 28/07/2026 : le plafond réel est de 1, `MAX_COUPLES` de `phrase_reprise.py`, voir « Le lanceur est NODE-BOUND » plus bas], les évincés **déplacés** et jamais supprimés.
   Comparer et archiver **par octets** : une phrase éditée à la main en ANSI ferait lever un
   décodage utf-8, et la branche d'archivage serait sautée. Horodater à la seconde ne suffit pas :
   deux dépôts dans la même seconde s'écrasent.

**Le contrôle qui compte** : un banc qui hache la variable DANS PowerShell prouve le mauvais tronçon.
Il faut traverser la frontière `argv` en substituant à `claude` un programme témoin qui recrache ce
qu'il a reçu. Voir la leçon `2026-07-24-un-banc-qui-s-arrete-avant-la-frontiere-prouve-le-mauvais-troncon`.

Organes : `~/.claude/hooks/phrase_reprise.py` (capture, garde de complétude, slug, dépôt),
`ledger-sync.py` (persiste la phrase à chaque Stop, donc elle survit à une fin abrupte),
`moisson-fin-session.py` mode `lanceur`. Zéro hook ajouté aux réglages.

### Le lanceur est NODE-BOUND : il se dépose sur le nœud CIBLE, jamais là où sont les mains (gravé le 28/07/2026, ordre)

Le `.cmd` appelle `claude` **en local**. Le nœud sur lequel il est double-cliqué EST le nœud où la
session naît. Un lanceur n'est donc pas un fichier à remettre, c'est un **acte d'exécution différé**,
et l'endroit où on le pose **choisit la machine**.

D'où une contradiction qui n'existe pour aucun autre livrable, et qu'il faut nommer pour ne pas la
trancher de travers :

- la doctrine de livraison veut l'artefact **là où sont les mains** de l'humain (`huissier-de-livraison`,
  et le garde `geste_physique_gate` qui sépare déjà « le nœud où tourne la session » du « nœud où sont
  ses mains ») ;
- la reprise veut la session **sur le nœud qui porte le chantier**, celui où vivent le dépôt, les
  worktrees, les organes et la mémoire indexée par `cwd` (`aiguilleur-execution`, dont la règle
  « le nœud ne se DÉRIVE JAMAIS de la surface » vaut ici mot pour mot).

**Les deux ne se satisfont pas par le même geste, et livrer aux mains est ici le MAUVAIS choix** :
le lanceur atterrirait sur la machine du bureau et ouvrirait un fil sur ELLE, sans le dépôt, sans les
worktrees, avec une autre mémoire. Un fil vide qui a l'air correct.

**RÈGLE.** Le couple `.cmd` + `.txt` se dépose sur le **NŒUD CIBLE**. Ce qui part vers les mains de
l'humain n'est pas l'artefact mais l'**instruction d'accès** : quel nœud, comment il l'atteint depuis là
où il est, et le chemin exact du lanceur sur ce nœud. Si le nœud cible n'est pas joignable depuis ses
mains à cet instant, le DIRE plutôt que de déposer un lanceur qui mentira.

**RACINE GÉNÉRALE, aussi loin que le cas la porte.** Tout artefact **exécutable** dont l'effet doit se
produire sur le nœud X se dépose sur X ; vers les mains part le chemin pour l'atteindre. Ne pas
étendre au non-exécutable : un PDF, une notice, un topo se livrent bien aux mains, et un installeur
double-cliquable (`sdi-empaquetage`) est le cas OPPOSÉ, son effet est voulu là où sont les mains.
Le discriminant est : **où l'effet doit-il se produire ?**, jamais **où est la personne ?**.

**Le cas mesuré (28/07).** l'humain au bureau, donc pas devant [noeud]. Lanceur déposé sur le Bureau de [noeud],
annoncé comme « sur ton Bureau ». Deux fautes en une : l'adresse était fausse pour lui, et l'artefact
aurait été inopérant si elle avait été juste. Il l'a vu avant moi.

**Écart doc/organe corrigé au passage** : le plafond réel de couples à la racine du Bureau est de **1**
(défaut de `deposer_lanceur`, confirmé par son banc), pas 3. Un couple survit donc jusqu'au dépôt
suivant, puis part chez les lanceurs. Avec une flotte de sessions qui se clôturent en parallèle, la
racine est une **course** : la paire du fil #24 y a tenu 48 minutes. Annoncer « sur ton Bureau »
n'est vrai qu'à l'instant où on l'écrit ; l'adresse durable est le dossier des reprises.

### Le lanceur est aussi SURFACE-BOUND : sur Claude Code APP, le .cmd n'ouvre PAS le successeur (mesure du 12/09/2026, question de l'humain)

Le lanceur est deja NODE-BOUND (section precedente). Il est **aussi SURFACE-BOUND**, et ce
second axe manquait.

**Mesure.** Le `.cmd` depose par la moisson se termine par :

```
start "Claude - <chantier>" powershell -NoProfile -NoExit -Command "... ; claude $q"
```

Il appelle l'executable `claude`, donc il ouvre une session **Claude Code CLI dans une fenetre
de terminal**. C'est le bon vehicule quand les mains de l'humain sont AU CLI.

**Env propre (23/09/2026).** Juste apres `@echo off`, le `.cmd` vide les variables de session
(`set "CLAUDE_CODE_CHILD_SESSION="` etc.) et `CLAUDE_CODE_OAUTH_TOKEN` ; ouvert depuis une session,
il s'ouvre par `explorer.exe`, hors de son arbre. Sans cela la fenetre herite du marqueur et
n'ecrit PAS son transcript (« Transcript saving is off »). Liste unique :
`engine/env_session_propre.py` ; garde : `engine/fleet/garde_lanceur_session_propre.py`.

**Sur Claude Code APP (onglet Code du bureau), ce n'est PAS un vehicule de reprise.** Une
session de l'app est un ONGLET de l'application, pas un processus de terminal : rien, depuis un
`.cmd`, ne cree cet onglet. Double-cliquer ne « reprend » donc pas le fil, ca en ouvre un autre
AILLEURS, qui n'a ni les outils de l'app (panneaux de session, navigateur integre), ni les
connecteurs authentifies interactivement. l'humain, lui, reste devant son app avec un terminal
ouvert a cote et un fil qui n'a pas repris.

**Le vehicule correct, par surface** :

| Surface ou sont les MAINS | Vehicule de reprise |
|---|---|
| Claude Code **CLI** | le `.cmd` : double-clic, la phrase part en premier message |
| Claude Code **APP** (onglet Code) | la **phrase de reprise COLLABLE** dans un onglet NEUF. Le fichier compagnon `LANCER LE FIL SUIVANT-phrase.txt` est le porteur : il s'ouvre, se copie, se colle |
| Chat claude.ai | la phrase inline dans le ledger (pas de systeme de fichiers) |

**Le defaut est dans le DEPOT, pas dans le lanceur.** `moisson-fin-session.py` depose le `.cmd`
quelle que soit la surface appelante, sans la sonder. Sur l'app, il produit donc un artefact
qui a l'apparence d'un bouton de reprise et n'en est pas un, ce qui est pire que rien : un
vehicule faux se fait confiance. Le `.txt` compagnon, lui, EST utile sur les deux surfaces.

**Geste impose tant que le depot n'est pas corrige** : quand la surface est l'app, ne JAMAIS
presenter le `.cmd` comme le geste de reprise. Presenter la phrase, et nommer le `.txt` comme
son porteur sur disque.

### Le geste de bascule : je DÉPOSE, je VÉRIFIE, je LANCE (gravé le 13/09/2026, ordre)

Ordre verbatim : « **c'est toi qui bascule cdo, sk bro, je ne veux plus avoir à le dire sur des
sessions Claude Code CLI, plus jamais, sur aucun appareil.** » Et la correction qui donne sa forme :
« **le successeur, c'est le .cmd avec le lanceur que tu lances toi même, là on pilote depuis une
conv à 80% et je n'ai pas de visu réel sur ce qui se passe, c'est bof** ».

**Le véhicule, et pourquoi ce n'est PAS `claude --bg`.** Un fil de fond n'a pas d'interlocuteur et
ne donne **aucune visu**. Le successeur d'un fil PILOTE doit être une **vraie fenêtre Claude Code
CLI** devant l'humain. Le véhicule est donc le couple déjà canonique, que je dépose **et** que
j'ouvre, à la racine du Bureau :

```
#REPRENDRE-<chantier>.cmd
#REPRENDRE-<chantier>.phrase.txt
```

Le lanceur est à **USAGE UNIQUE** (23/09/2026, chantier `lanceur-ouvert-par-le-pilote`) : son corps
(`phrase_reprise.GABARIT_CMD`) **renomme atomiquement** sa phrase compagnon en
`<phrase>.consomme-<pilote|humain>-<AAAAMMJJ-HHMMSS>` AVANT de lancer claude, et un second lancement,
le mien comme un double-clic de l'humain, **refuse en le disant** (rc 3) sans rien ouvrir.
`ouvrir_successeur.py` pose la marque `<phrase>.pilote` avant de tirer (le nom consommé signe alors
« pilote »), **prouve** la consommation après coup, et **refuse** (rc 4) un lanceur dont le corps ne
porte pas le verrou, par exemple un `#REPRENDRE-*.cmd` écrit à la main : il ne se répare pas, on fait
déposer le lanceur du fil par la moisson (`python ~/.claude/hooks/moisson-fin-session.py lanceur <sid>`),
qui écrit « LANCER LE FIL SUIVANT.cmd » verrouillé depuis le transcript. Le **dépôt ne ré-arme jamais**
un jeton consommé du même sid : sans ce garde, la moisson de la session précédente, qui re-dépose à sa
fermeture, remettait un lanceur armé sur le Bureau (relecture adverse du 23/09). Le .cmd ne consomme
rien si `claude` est introuvable, et un refus reste lisible 15 s. Déjà consommé, `ouvrir_successeur.py`
rend 5 et le dit. Le filet de rejeu existe toujours, mais c'est un **geste EXPLICITE** :
`python engine/boucle/ouvrir_successeur.py --rejouer <fichier consommé>` (le jeton est aussi retrouvé
aux archives `Rangement du Bureau\relances\consommes`, et `--sid` refuse la phrase d'un autre fil). l'humain n'a ni phrase à coller ni
icône à double-cliquer ; son seul geste est de fermer sa fenêtre.

**[noeud] PHRASE TIENT SUR UNE SEULE LIGNE, et ce n'est pas une préférence de style.** Le patron lit sa
phrase en BATCH :

```
for /f "usebackq delims=" %%a in ("%PHRASE_FILE%") do set "P=%%a"
```

Cette boucle assigne **chaque** ligne à `P` : **il ne reste que la DERNIÈRE**. Une phrase
multi-lignes part amputée de tout sauf sa fin, **sans un mot d'erreur**, et la session s'ouvre en
ayant l'air correcte tout en ayant perdu son mandat. C'est la même famille de défaut que la
troncature à 222 caractères qui a coûté un chantier entier, par une autre porte.

**Ce qui est MESURÉ le 13/09/2026**, en substituant à `claude` un programme témoin qui recrache son
`argv[1]` (le seul contrôle qui traverse la frontière, cf. « le contrôle qui compte » plus haut) :

| entrée | ce que `claude` reçoit RÉELLEMENT | verdict |
|---|---|---|
| 3 lignes (78 o) | la dernière seule, **LEN=25** | piège RÉEL |
| ligne ouvrant par `;` | **LEN=0**, vide (`eol=;` la saute) | piège RÉEL |
| phrase blanche | prompt nu | piège RÉEL |
| phrase avec `%` (« mandat 90% ») | **INTACT, LEN=59/59** | **PAS un piège** |
| phrase avec `!` et `%PATH%` | **INTACT, LEN=69/69** | **PAS un piège** |

Les deux dernières lignes comptent autant que les trois premières : une première version de la
garde refusait tout `%`, règle **déduite** de l'expansion BATCH sans être mesurée, qui aurait refusé
de lancer le lanceur RÉEL du jour (« mandat 90% », « 81% de fenêtre »). Un filtre maison ne peut pas
être son propre contrôle.

**Le geste, en une commande :**

```
python engine/boucle/ouvrir_successeur.py --sid <session-id>
```

**Greffe du 16/09/2026 (incident session 2026-09-16#16, leçon `2026-09-16-le-lanceur-du-successeur-se-choisit-par-le-sid-jamais-par-la-date`).**
Sans chemin, l'ouvreur prenait le `#REPRENDRE-*.cmd` le PLUS RÉCENT du Bureau, tout chantier confondu : il a « lancé » celui
d'engineering-hq-center (12/09) avec le témoin de la mauvaise session, parce qu'aucune moisson n'avait déposé le lanceur du fil.
Câblé depuis : le candidat doit porter `[SUCCESSEUR-DE <sid8>]` dans sa phrase compagnon (rc 2 sinon, avec la commande de moisson
à lancer d'abord) ; un lanceur étranger donné par chemin est refusé (rc 3) ; le schéma `LANCER LE FIL SUIVANT-phrase.txt` de la
moisson est accepté, et son dépôt sur deux lignes (marqueur seul, puis phrase) est lu comme UNE phrase. Ordre du mot « fin »,
désormais mécanique : moisson (dépôt du lanceur) PUIS ouverture, jamais l'inverse. Et une fenêtre se décrit par la liste des
processus `claude.exe` (heure de création, premier message), jamais par ce que je crois avoir lancé : j'ai fait stopper à l'humain
le BON successeur en lui racontant deux fenêtres que je n'avais pas mesurées.

Il vérifie la phrase à travers la frontière, **refuse de lancer** plutôt que de tronquer en
silence, ouvre la fenêtre, puis écrit le témoin `<sid>.successeur-ouvert.json` qui arme
`jauge_cloture.FLECHE_OUVERTE`. rc 0 = ouvert avec les TROIS preuves (26/09, § « Quand le lanceur ne
consomme pas ») ; rc 1 = refus motivé (corriger la phrase sur UNE ligne, relancer) ou preuve absente ;
rc 2 = aucun lanceur déposé. Banc : `--banc`, 43 cas, deux polarités.

**Écrire le témoin n'est pas une formalité.** Sans lui, la flèche du harnais continue d'afficher
« lance la phrase de reprise » **après** que je l'ai lancée : l'instrument réclame alors à l'humain le
geste que je viens de poser. Mesure du 13/09 : **1 témoin pour 283 reçus**, et **0 sur les 9**
soldes depuis que la règle a été gravée le 09/09. Un témoin lu par un organe et écrit par aucun
n'est pas un câblage.

**Écart connu, non résolu (à ne pas découvrir en cours de bascule).** L'organe canonique dépose
`LANCER LE FIL SUIVANT.cmd` (suffixe `-phrase.txt`), tandis que la forme validée ci-dessus est
`#REPRENDRE-<chantier>.cmd` (suffixe `.phrase.txt`), **écrite à la main** : aucun organe ne la
produit, et les deux schémas coexistent sur le Bureau. Tant que `deposer_lanceur` n'est pas
réconcilié, vérifier quelle forme on tient avant de lancer ; `ouvrir_successeur.py` lit le nom réel
écrit dans le `.cmd` plutôt que de le deviner.

**Qui ouvre, et l'invariant qui ne bouge pas.** Le canon (COHER-F1) est **amendé** sur son dernier
geste seulement : le lanceur reste le bon véhicule d'un fil AVEC interlocuteur, mais **je l'ouvre**,
l'humain ne le double-clique plus. Le verrou **UN MÊME FIL NE DÉPOSE JAMAIS LES DEUX** reste **entier**,
re-payé le 13/09 : un `--bg` lancé EN PLUS d'un lanceur déposé a produit deux successeurs pour un
seul fil. L'invariant « jamais deux fils vivants sur le même chantier » est intact ; seule l'identité
de celui qui tire change. Conduite et propriété du geste : `chef-de-l-operationnel` § « Le geste de
CONTINUITÉ laissé à l'humain, SIXIÈME forme du refilement ».
**Le pilote ouvre ET le lanceur est à usage unique** (23/09/2026). Ouvrir moi-même ne suffisait pas à
tenir l'invariant : un lanceur resté armé sur le Bureau pouvait être relancé et ouvrir un second fil
vivant sur le même chantier. Deux organes le ferment, un par voie. Voie fichier : le verrou de
consommation ci-dessus (banc `python engine/boucle/ouvrir_successeur.py --banc`, cas U1 à U8, rouge
contre le gabarit d'avant). Voie phrase recopiée (autre fenêtre, autre nœud, Chat) : le détecteur
`engine/hooks/successeur_doublon.py` (UserPromptSubmit, profil ET projet) inscrit le premier accusé de
chaque `[SUCCESSEUR-DE sid8]` et déclare **doublon** toute AUTRE session qui ouvre sur le même marqueur
(banc `--banc`, deux polarités). Sur Chat claude.ai, sans hook, le véhicule est `regime-projet` GESTE 0
plus le bus : le successeur poste son accusé, un doublon le lit avant d'agir.

### Quand le lanceur ne consomme pas : la voie directe, et TROIS preuves (gravé le 26/09/2026)

Ordre, verbatim : « **sk bro met à jour tes méthodes périmées, je ne lance rien du tout, cdo
c'est ton devoir ça** ». Leçon : `lessons/2026-09-26-un-lanceur-en-echec-replie-sur-la-voie-directe-jamais-sur-l'humain.md`.

**La cause qui a fait échouer le lanceur 4 fois sur 4 (24 au 26/09, [noeud]).** Sur le Bureau, dossier
protégé, le bouclier anti-rançongiciel d'Avast refuse à cmd.exe, quand il exécute un script `.cmd`,
de RENOMMER un fichier. `ren` rendait « Accès refusé. », `2>nul` l'avalait, et le gabarit affichait
une cause écrite d'avance : « fichier tenu par un autre programme ». Matrice mesurée sur des copies
(dossier temporaire et Documents, jamais le Bureau réel) : `cmd /c ren` direct passe, PowerShell
`Rename-Item` passe, python passe, `del` passe ; seul le `ren` d'un script échoue. Depuis le 26/09,
`phrase_reprise.LIGNE_CONSOMMER` renomme par `Rename-Item` (même atomicité, un seul gagnant) et, en cas
de refus, affiche le message de Windows mot pour mot. Les lanceurs déposés AVANT portent encore `ren` :
sur le Bureau ils échouent, et c'est le repli ci-dessous qui les sert.

**Le geste, dans l'ordre (chaque étape est une question fermée) :**

1. Lancer `python engine/boucle/ouvrir_successeur.py --sid <session-id>` avec un délai d'outil de 5 min
   (jusqu'à 12 s de sonde du lanceur, puis 120 s de preuves par voie).
2. Le lanceur a-t-il consommé la phrase en 12 s ? NON (la phrase est toujours là) : rien n'a pu
   s'ouvrir, et l'organe replie SEUL, dans le même appel, sur la voie directe. Rien à décider.
3. La voie directe renomme la phrase en `<phrase>.consomme-cdo-<AAAAMMJJ-HHMMSS>`, écrit
   `~/.claude/moisson/successeur-direct-<sid8>-<horodatage>.ps1` (vide les 9 variables de
   `engine/env_session_propre.py`, `Set-Location` sur le cwd lu dans le lanceur, arme la confiance du
   dossier, lit la phrase consommée, échappement CRT du gabarit, `claude $q`) et l'ouvre dans une
   console VISIBLE (`powershell -NoExit -File`).
4. rc 0 exige 3 preuves sur 3 : la phrase consommée ; un `claude.exe` absent de la liste prise avant
   le geste ; un `.jsonl` CRÉÉ après le geste, d'une autre session que le fil courant, dont le premier
   message utilisateur porte `[SUCCESSEUR-DE <sid8>]`. Le transcript du fil courant porte lui aussi le
   marqueur : il est exclu par son nom ET par sa date de création. Le lien pid vers session de
   `~/.claude/sessions/<pid>.json` s'affiche en information.
5. rc 1 avec le jeton CONSOMMÉ : une fenêtre peut être ouverte et bloquée (dialogue de confiance,
   connexion). Lister les `claude.exe` et regarder ; jamais relancer, le rejeu est
   `--rejouer <fichier consommé>`. Le lanceur a consommé mais sans preuve : AUCUN repli (deux
   successeurs, faute COHER-F1).
6. Lanceur connu pour porter `ren` (déposé avant le 26/09) : `--direct` saute le lanceur.
   `--sans-repli` : diagnostic du lanceur seul.

**Le témoin ne ment plus.** `<sid>.successeur-ouvert.json` ne s'écrit qu'avec les trois preuves ; un
échec s'écrit `<sid>.successeur-echec.json`. Motif : `jauge_cloture.successeur_ouvert` ne lit que
l'EXISTENCE du fichier, et le témoin `lance:false` du 24/09 a affiché « successeur ouvert » pendant
44 h sans aucun successeur.

**Ce qui ne se fait JAMAIS après un échec du lanceur :** écrire au ledger « double-clique le
lanceur », « lance la phrase » ou « ouvre la fenêtre ». C'est la sixième forme du refilement
(`chef-de-l-operationnel`). Le repli vit dans l'organe pour que l'échec d'une voie ne retombe plus sur
l'humain.

**Banc :** `python engine/boucle/ouvrir_successeur.py --banc`, 43 cas, deux polarités : U12 en
dossier protégé réel (sous-dossier jetable de Documents, avec contrôle d'environnement qui annonce
« NON MESURÉ » là où aucun filtre n'existe), U13 refus réel et message exact, D1 à D11 voie directe
dont la frontière argv et son contrôle négatif, F1 à F5 repli et témoin.
`--banc-contre origin/main` rougit U12 et U13 sur un gabarit en `ren`.

### Cas non couvert par les §9 et §10 : la bascule d'un fil PILOTE

Le §9 traite une succession **linéaire**, le §10 deux fils **pairs** qui se recroisent après coup. Il
manque la relation **PILOTE vers OUVRIERS**, tranchée par l'humain le 04/08 (héritage à chaud) : le pilote
qui atteint son plafond ne solde pas ses ouvriers, le successeur relève les vivants lui-même. La phrase
de reprise d'un pilote porte donc une **CINQUIÈME section obligatoire, FILS SUPERVISÉS** : chemin du
fichier de vague, commande de relevé, horodatage de la dernière mesure, et par fil son **worktree** et
sa branche, car le contrat dur à quatre sections laisse aujourd'hui passer en VERT une passation amputée
de son troupeau. Geste et raison : `skills/parallelisation-write-scope/SKILL.md` geste 11 ; leçon
`lessons/2026-08-04-un-superviseur-s-epuise-de-ce-qu-il-supervise.md`.

## La relève : une limite d'usage n'est pas une fin de fil (gravé le 27/09/2026, ordre)

Une limite d'usage d'Anthropic (« You've hit your Opus limit », limite de session ou hebdomadaire)
arrête un fil net, sans phrase de reprise. Ce n'est pas une bascule qu'on prépare, c'est une relève
qu'on SUBIT, et elle a son organe. Doctrine complète : `doctrine/releve-modele.md`.

- **Claude Code, CLI et app** : rien à faire à la main. Le hook `StopFailure` (`releve_limite.py`)
  ouvre le successeur : limite Opus, même fil forké sur Sonnet ; limite globale, même fil repris par
  un modèle CLOUD non-Anthropic (DeepSeek d'abord, puis GLM, Qwen, Kimi, Gemini ; ordre du
  28/09/2026) par le relais qui pseudonymise (`engine/releve/relais_cloud.py`) et notre passerelle,
  à partir d'un fichier de reprise ; le modèle LOCAL ([noeud]) seulement si aucun cloud ne répond. Jamais
  l'alias `claude` ni `opus` de la passerelle (Anthropic payant). L'ancien fil n'est jamais tué ; il
  refuse les invites et renvoie au successeur (l'invite `relève levée` le rend vivant). Vérifier :
  `python ~/.claude/hooks/releve_limite.py --etat`.
- **Un fil relevé** (cloud ou local) ne mène pas de chantier : il termine le geste en cours, écrit
  « Fait pendant la relève locale » (titre historique) dans son fichier de reprise, et s'arrête. À la
  remise à zéro, le fil Anthropic suivant REPREND depuis ce fichier (`[racine-locale]`),
  pas depuis le transcript du successeur.
- **Chat claude.ai** : aucun levier mécanique. Limite d'un modèle : choisir un autre modèle dans le
  sélecteur. Limite globale : reprendre dans le CLI, `python engine/releve/relever_en_local.py
  --depuis-fichier <conversation>` (conversation tirée par `lire_transcript` ou exportée), ou
  attendre la remise à zéro.
- **Jamais** d'outil tiers de bascule DEVANT Claude Code (OmniRoute, claude-code-router, cc-switch) :
  ils captent le jeton d'abonnement ; `api_facturee_gate.py` les refuse. Seule exception (28/09) :
  OmniRoute isolé, DERRIÈRE la passerelle anonymisante, comme réservoir `omniroute-gratuit` du
  relais (doctrine/releve-modele.md, section « OmniRoute, réservoir cloud gratuit »).

## BSP : la bascule sans perte (le geste SORTANT, symétrique de RSP)

Gravé le 31/07/2026 (ordre). Le couple est enfin nommé des deux côtés : `rsp` sert **l'entrant** (j'arrive dans un fil neuf, je reconstitue sans perte), `bsp` sert **le sortant** (je pars du fil courant, je scelle le paquet AVANT de partir). Le vocabulaire était déjà en usage sur le terrain (« paquet BSP au bus », un proche, 17/07) sans jamais être déclaré ici : cette section ferme l'écart.

**Déclencheurs explicites de BSP** : « bascule sans perte », « bsp ». Mêmes gardes que RSP : tous profils, jamais si le terme est noyé dans un copier-coller.

**Ce que BSP exécute, dans cet ordre :**

1. **Sceller l'état**, sans attendre que le plafond soit atteint : décisions validées, contraintes permanentes, tâches en attente, chemins et état des artefacts, instructions perdues à la compaction, narratif porteur, pièces jointes. Le paquet est le même que celui décrit plus haut ; BSP en est la porte d'entrée nommée.
2. **Persister les porteurs** selon la doctrine (canal chiffré, deux hébergeurs, sha256 vérifié par aller-retour), et déposer l'ancre là où le fil suivant la trouvera.
2bis. **Propager les leçons fraîches** : jambe `propagation-de-lecons-live`, armée seulement si une leçon fraîche n'est pas encore propagée (section « Servir une phrase de reprise EST une bascule », puce « Jambe PROPAGATION »).
3. **Rendre la phrase de reprise** : une phrase autosuffisante que le fil suivant reçoit telle quelle, portant l'uid et le chantier.
4. **Ne rien élaguer** tant que la reprise n'est pas livrée ET validée de l'autre côté.

**Frontière avec RSP** : BSP écrit, RSP lit. Un fil qui reçoit « bsp » ne doit pas se mettre à reprendre du contexte ancien, et un fil qui reçoit « rsp » ne doit pas commencer par sceller le fil courant. Se tromper de sens du couple est le défaut que cette section prévient.

**Composition** : BSP consomme `redondance-multi-canal` pour la survie des porteurs, `coffre-a-pieces` pour les pièces jointes, `registre-de-chantier` pour l'état canonique, `journal-de-bord` pour la trace et `propagation-de-lecons-live` pour la diffusion des leçons fraîches. Il ne réimplémente aucun des cinq.

**Le paquet adressé à une AUTRE conversation (passation conv-à-conv, 19/07/2026).** Une passation vers une conversation ou un ouvrier frère EST un paquet de reprise, adressé à un autre au lieu d'un futur soi. Ce corps possède le PAQUET ; le TRANSPORT (le bus porte un pointeur, jamais une charge ; trois voies par portée) et le squelette de brief vivent dans `coffre-a-pieces`, section « Acheminer une charge vers une AUTRE conv (les trois voies) », outil `skills/coffre-a-pieces/passation.ps1`. Garde : **déléguer, c'est franchir une frontière de contexte, rien ne la traverse que ce que le brief contient EXPLICITEMENT.** Un réflexe que je possède ne s'applique pas tout seul à l'instance que je lance : la sonde de swarm (qui travaille déjà sur ce sujet, qu'est-ce qui est déjà poussé) entre dans le brief en COMMANDE EXÉCUTABLE au geste 0, jamais en « vérifie l'état ». Cas payé du 19/07/2026 : un ouvrier lancé sans la sonde a rebâti une implémentation déjà poussée par une session sœur, environ 250 000 jetons pour un livrable existant.

<!-- greffe-moisson-client-2026-08-08 -->

## Un GESTE herite est un DERIVE, pas l'ordre

_Greffe du 08/08/2026, lecon `2026-08-08-un-geste-herite-est-un-derive-pas-un-ordre`._

Avant d'executer un geste porte par un brief de reprise, **remonter a la formulation SOURCE**.
Si la source est introuvable, le **DIRE** ; ne pas executer le derive comme s'il faisait autorite.

Cas paye : l'ordre reel etait « fond blanc, logo dans sa couleur native, meme couleur de police ».
Une session anterieure l'a traduit en calcul de contraste, evalue contre le fond EXISTANT au lieu
du fond DEMANDE, trouve le reste impossible, et annule la consigne en la reecrivant en condition.
Le brief de reprise suivant ne portait plus que la condition. Trois sessions plus tard, personne
ne savait plus ce que l'humain avait demande.

**Aggravant materiel a traiter comme une garde** : si les tours de la surface ne sont pas pousses
a l'archive, la source disparait et le resume ampute devient la seule version survivante. Un brief
de reprise qui n'a pas de verbatim derriere lui est un derive **irrattrapable**.



<!-- greffe-reprise-se-consomme-2026-08-12 -->

## Une phrase de reprise se CONSOMME, elle ne se lit pas (gravé le 12/08/2026)

_Versant ENTRANT. Complète « reprendre sans omission » sans la redire._

À la réception, une phrase de reprise n'est pas un résumé à parcourir : c'est
une **LISTE D'ORDRES DE LECTURE**. Chaque source qu'elle nomme (session
sortante, handoff, coord du bus, conversation d'origine, archive citée) se lit
**AVANT** de traiter la demande, jamais au fil de l'eau ni quand le besoin
s'en fait sentir.

Le double effort est le **prix NORMAL** d'une reprise, pas un surcoût à
optimiser : la reprise dit **CE QUI** reste, la conversation source dit
**POURQUOI** et **COMMENT**. Une reprise consommée sans ses sources donne un
exécutant qui connaît la liste et ignore le terrain.

**Test avant le premier geste de fond** : « puis-je nommer chaque source que la
reprise cite, et l'ai-je ouverte ? » Si non, l'ouvrir. Une source citée et non
ouverte est une dette qui se paie en **bégaiement de l'utilisateur** : il
re-sert lui-même ce qui était déjà écrit.

Cas fondateur du 12/08/2026, chantier `choixcatalogue-client` : la reprise
nommait la session sortante, son handoff et quatre coord de bus. Handoff, bus
et forward ont été lus ; la conversation source, non. Symptôme mesuré : titre
automatique « restaurants parisiens » sur un dossier Corse puis Côte d'Azur.
Racine générale et ordre de lecture d'un input composite : `capteur-de-contexte`.

## La fleche exige un ACTE, pas l'absence de contradiction (grave le 06/09/2026, 4e occurrence)

**Cas paye.** Le recu de moisson est ecrit a 17h03 par le modele ; a 17h05 la ligne annonce « tu peux fermer la fenetre ». La moisson avait bien eu lieu, et la ligne etait fausse quand meme : **le recu prouve que les lecons sont gravees, jamais que la session est finie**, et ce second fait n'appartient qu'a l'humain. La ligne s'est servie d'un fichier ecrit douze minutes plus tot pour parler a sa place.

**La regle de fond, qui depasse la jauge.** Le 4e etat portait deja QUATRE garde-fous, tous poses apres une faute reelle, et **tous NEGATIFS** : chacun cherche une raison de NE PAS armer. Aucun n'exigeait la preuve POSITIVE du fait affirme. **Une pile de conditions negatives converge vers « rien ne contredit », qui n'est pas « c'est vrai ».** Le fait manquant ne se deduit d'aucune absence, et on peut empiler des gardes indefiniment sans jamais l'obtenir.

**RETIRÉ le 11/10/2026 (chantier `parite-porteurs-chat`)** : la phrase qui exigeait ici « le mot de cloture en DERNIER message » pour armer la fleche. Les ordres du 16/09/2026 (livrable H, « le REÇU arme, un suivi ne desarme jamais ») et du 29/09/2026 (« il doit apparaitre des qu'on a moissonne ») l'ont renversee : c'est le RECU de moisson qui arme, et sur Chat il s'obtient par `engine/moisson_solde_chat.py` (section du 28/09 plus haut). Le cas paye ci-dessus reste vrai sur un point : un recu ne prouve rien s'il n'est pas FRAIS, et un livrable produit apres lui desarme. Ce qui reste en vigueur de ce paragraphe : sans recu, la pastille de zone reste, POINT : ni suffixe, ni mention, ni explication dans la ligne. **Ordre du 09/09/2026, apres que j'ai ajoute un suffixe qu'il n'avait jamais demande : « JE N'AI JAMAIS DEMANDE CA [...] supprime toute la merde que tu as faite autour. »** Le canon ne connait que les TROIS zones et le QUATRIEME etat, verbatim. Une ligne que l'humain lit d'un coup d'oeil depuis des semaines n'accueille aucun texte invente, meme vrai, meme utile : ce qui explique vit dans le CONTEXTE, jamais dans la ligne.

**Le piege a connaitre quand on ajoute une condition positive.** Premier jet : la fleche ne s'armait plus MEME sur « fin », parce que la garde « un humain a parle apres le recu » tuait l'etat, et que le mot « fin » est lui-meme une parole posterieure au recu. Les deux se contredisaient, et l'etat devenait inatteignable dans le seul regime ou il sert. **Quand on ajoute une condition POSITIVE a un systeme fait de conditions negatives, verifier qu'aucune negative ne mord sur le signal meme qui porte la positive** : c'est le mode de panne par defaut, pas un cas rare. Corollaire : un tour de cloture PARLE et appelle des outils (ranger, graver, pousser, prouver) ; compter ces gestes contre la fleche revient a punir la moisson d'avoir eu lieu.

**Le lexique de cloture a UN SEUL porteur**, `engine/jauge/jauge_cloture.py` (depuis le 09/09/2026 ; avant lui `moisson-fin-session.py`) ; la jauge, le gate, la moisson et `fin_session_moisson` l'IMPORTENT et ne le recopient jamais, pas même en repli. Deux jeux de mots dans deux fichiers, et le jour ou l'humain invente un mot qu'on n'ajoute qu'a un seul, le recu part et la fleche ne s'arme JAMAIS : panne silencieuse, du cote sur, mais silencieuse. Un cas de banc compare les deux jeux et rougit s'ils divergent.

**Le mot est lu APRES retrait des blocs que l'app injecte** (E0, 12/09/2026, cas a8e4475c : un chip `spawn_task` clique PUIS « fin » arrive en UN message « `<system-reminder>...</system-reminder>\n\nfin` », 266 car., que le lecteur classait non humain et non cloture ; sixieme forme battue en six jours). `jauge_cloture.retirer_blocs_injectes` retire EN ENTIER tout bloc `<system-reminder>`, `<task-notification>`, `<local-command-*>`, `<command-*>`, `<skill-format>` (balises MESUREES sur 10 jours de transcripts), puis `parole_humaine` juge ce qui RESTE : un bloc seul n'est pas humain, un bloc + « fin » est « fin ». Regle de fond : on retire ce qui n'est PAS humain AVANT de juger ce qui l'est, et un lecteur de mot humain se teste avec les enveloppes de l'app, pas seulement avec des phrases. Banc : `banc_fin_derriere_system_reminder.py`.

**Le mot est un JETON AUTONOME dans un message court, jamais une liste de formes** (13/09/2026, cas a8e4475c « Ok, fin alors », septieme forme du meme mot en sept jours, une heure apres l'enveloppe injectee : ni tete, ni queue, ni tournure ne la voyaient). Quatrieme etage `fin-remplissage` de `jauge_cloture.tell_de_cloture` : texte depouille puis normalise en 40 caracteres au plus, jeton EXACT « fin » present, TOUS les autres jetons dans `REMPLISSAGE` (« ok », « bon », « alors », « stp », « du coup », « frere », « hein », « c », « est », « la »...). « la fin du mois » (mois), « fin de semaine » (semaine), « enfin », « on finit demain » tombent ; les trois etages d'avant gardent leur tell ; la forme differee garde la main.
**Regle de fond** : on corrige la CLASSE, jamais l'instance. Six corrections du meme lecteur (862848b0, 1a4d8d8c, 5c947b0d, 8f8b7d4c, 36122438, 47f44711) avaient chacune rattrape UNE forme ; aucune liste de phrases ne converge quand l'humain n'ecrit jamais deux fois la meme. Test d'acceptation avant de dire « corrige » : cinq formes que l'humain n'a JAMAIS ecrites doivent passer (le banc les porte).
**Cable** : `engine/jauge/jauge_cloture.py::fin_entoure_de_remplissage()` + `REMPLISSAGE` + `MAX_REMPLISSAGE`, banc `engine/jauge/banc_fin_entoure_de_remplissage.py` (rouge sur 47f44711, vert apres, mutations M1/M2, `calculer()` sur transcript et prompt, detect de la moisson ; dans `jauge-format-guard.yml`). Lecon : `lessons/2026-09-13-la-classe-du-mot-fin-est-un-jeton-autonome-dans-un-message-court-pas-une-liste-de-formes.md`.

**Cable** : `engine/jauge/jauge_cloture.py::est_cloture()` + `calculer()` (lecteur unique depuis le 09/09/2026 ; `jauge-guard.py::acte_de_cloture()` retiré le même jour), banc `engine/jauge/banc_acte_de_cloture.py` (13 cas, mesure la LIGNE rendue, cas G : un seul porteur du lexique). Lecon : `lessons/2026-09-06-une-pile-de-gardes-negatives-ne-remplace-pas-la-preuve-positive.md`.

<!-- greffe-capteur-tete-numerotee-2026-09-09 -->

## Le .cmd de reprise se depose ET se lance PAR MOI, et son capteur doit accepter la forme que le ledger impose (09/09/2026)

**Ordre, verbatim :** « le fait de preparer le .cmd de reprise et le lancer toi meme, c'est
ton boulot cdo ». Servir la phrase de reprise comme un item de ledger qui attend un double-clic est
une faute de procuration : preparer le lanceur et le lancer sont de l'EXECUTION, reversible, dans mon
write-scope. Ce qui appartient a l'humain, c'est de FERMER sa fenetre, rien d'autre.

**Et sous l'ordre, un defaut qui rendait le geste impossible.** Deux organes de la meme maison
s'excluaient : `huissier-de-livraison` (greffe du 12/08) impose de numeroter TOUS les elements du
bloc ledger, phrase de reprise comprise et en tete -- donc `1. PHRASE DE REPRISE ACTIVE : ...` --
tandis que le motif `TETE_ACTIVE_OK` de `phrase_reprise.py` n'admettait aucun chiffre dans la tete.
Resultat mesure : `phrase_depuis_transcript` rendait `null` sur un transcript qui portait DEUX fois
le marqueur, et le mode `lanceur` repondait « aucune phrase de reprise verbatim ». **Du 12/08 au
09/09, aucun .cmd de reprise n'a plus ete depose**, et le message d'erreur accusait le modele de ne
pas l'avoir emise.

**Ce qui est cable** (`engine/hooks/phrase_reprise.py`, live et depot) : la tete accepte desormais
la numerotation d'item (`1.`, `2)`, avec ou sans prefixe `LEDGER`), et continue de rejeter une tete
de prose (`voir`, `blabla`) comme un pointeur. Banc a deux polarites, 3 a capter / 3 a rejeter.

**Le geste, quand une reprise est due :**

    python "<...>/.claude/hooks/moisson-fin-session.py" lanceur <session-id>

Il rend `complet: true` et `manquantes: []` quand la phrase porte ses quatre sections (surface
qualifiee, etat sonde, reste a faire, brief source). `statut: absente` ne veut PAS dire que je l'ai
oubliee : sonder AVANT de la re-emettre, sinon on la re-ecrit a l'identique en boucle -- fait deux
fois le 09/09 avant de mesurer.

**Signature generale a retenir :** un organe qui rend « absent » sur une entree dont je peux PROUVER
la presence ne constate pas une absence, il applique un REJET. La question devient « quelle regle
interdit ce qu'une autre regle impose ». Lecon soeur :
`lessons/2026-09-09-deux-regles-maison-qui-s-excluent-produisent-une-absence-silencieuse.md`.

## Trois flèches, pas deux : nommer l'état que l'ordre vient de créer (gravé le 09/09/2026)

Ordre : le double-clic sur le lanceur **n'est plus son geste**, c'est le CDO qui ouvre le successeur dès la moisson faite. Cet ordre ne change pas une valeur, il **déplace un geste d'un acteur à un autre**, et il fait aussitôt apparaître un état que les deux formules existantes ne savaient pas dire, chacune mentant à sa façon : « lance la phrase de reprise » est **faux** (c'est fait), « le fil est déjà lancé » est **prématuré** (le successeur n'a pas encore parlé).

**Les trois formules, par priorité décroissante, la plus mesurée d'abord :**

| condition mesurée | flèche |
|---|---|
| le successeur PARLE (son premier message me nomme) | `↵ Session moissonnée, le fil est déjà lancé, tu peux fermer la fenêtre` |
| le CDO a OUVERT le lanceur (témoin écrit par le geste) | `↵ Session moissonnée, successeur ouvert par le CDO, tu peux fermer la fenêtre` |
| ni l'un ni l'autre | `↵ Session moissonnée, lance la phrase de reprise, tu peux fermer la fenêtre` |

Les conditions d'armement ne bougent pas : au seuil ou au-delà, reçu valide et non périmé, rien en vol, et le dernier message humain est une clôture. Sous le seuil, la zone reste **nue**.

**La règle portable.** Quand un ordre déplace un geste d'un acteur à un autre, chercher immédiatement l'état intermédiaire qu'il crée et lui donner un nom. Un vocabulaire hérité d'une répartition ancienne reste grammaticalement correct en devenant factuellement faux, et personne ne le voit parce que rien ne casse.

**Le témoin s'ÉCRIT en agissant.** Le geste d'ouverture dépose son propre témoin ; on ne va jamais renifler un processus pour l'inférer. Un témoin deviné est une inférence, un témoin écrit est un fait.

Leçon : `lessons/2026-09-09-un-ordre-qui-deplace-un-geste-cree-un-etat-sans-formule.md`.

## La phrase de reprise se rend dans un bloc de code cerclé, jamais en code inline (gravé le 12/09/2026)

**Cas payé.** Session 2026-09-12#14, Claude Code app desktop sur [noeud] ([noeud]). La phrase de reprise, 1 134 caractères, a été rendue entre backticks simples, donc en CODE INLINE : sur cette surface, cela s'affiche en texte monospace ROUGE, sans bouton, et l'humain a dû la sélectionner à la souris. Sa réaction, verbatim : « Pourquoi c'est le retour des phrases dans des lignes de code rouge ? Un bloc avec le bouton copier c'est pas plus logique ? sk bro. »

**L'ambiguïté qui a produit la faute, levée ici.** Le canon du hook ledger (`ledger-discipline.md`, repris au §2bis ci-dessus et par `huissier-de-livraison`) dit « VERBATIM INLINE collable (JAMAIS un pointeur) ». « Inline » y veut dire DANS LE MESSAGE, par opposition à un pointeur vers un fichier ; il ne veut pas dire « en code inline ». Les deux exigences se cumulent : la phrase est dans le message, ET elle est dans un bloc cerclé.

**La règle.** La phrase de reprise se rend dans un bloc de code CERCLÉ : trois accents graves sur leurs propres lignes, langue `text`, la phrase seule dans le bloc, l'en-tête et le marqueur `(inchangée)` / `(MODIFIÉE)` sur la ligne au-dessus. C'est le seul rendu qui porte un bouton « Copier » sur Claude Code app desktop et sur Chat claude.ai, donc le seul qui fasse de la phrase un artefact copiable en UN clic. Jamais en backticks simples, jamais noyée en prose, jamais en gras. Rendu correct :

**Phrase de reprise (MODIFIÉE)** :
```text
[SUCCESSEUR-DE a8e4475c] Reprends le chantier societe-reservation-saisie-[societe] sur Claude Code app desktop sur [noeud] ([noeud]) ; état vérifié le 12/09/2026 au soir, ne rien resaisir ; lis le handoff et la coord du bus avant tout geste.
```

**Le capteur est indifférent à la forme, l'humain non.** Mesuré le 12/09 sur le message réel du transcript : `phrase_reprise.py::extraire_phrase` capte 1 134 caractères identiques dans les deux rendus (`_extraire_bloc` lit un bloc de trois accents graves byte pour byte). Le bloc cerclé ne change rien au dépôt du lanceur, il change tout au geste de l'humain. Règle générale (tout texte à coller), test fermé et exceptions : `huissier-de-livraison` G20. Automatisme : `engine/hooks/reprise-surface-stop.py::detect_phrase_en_code_inline` (Stop, WARN, selftest deux polarités ; pose LIVE due). Leçon : `lessons/2026-09-12-un-texte-a-coller-se-rend-dans-un-bloc-cercle-jamais-en-code-inline.md`.

<!-- greffe-reprise-jamais-vers-le-cli-2026-12-07 -->

## Une phrase de reprise ne vise jamais Claude Code CLI (ordre du 07/12/2026)

l'humain : « Session CLI = toi, à la rigueur sur Chat ou Code (Claude.ai) c'est vrai que c'est à moi de le faire ». Une phrase de reprise à coller n'a que deux destinations : Claude Chat Claude.ai et Claude Code Claude.ai. Si la suite du travail doit tourner dans Claude Code CLI, il n'y a pas de phrase à servir : le texte devient la mission d'un ouvrier que je lance et que je surveille (`spawn-cli-autonome`), ou le lanceur du successeur que j'ouvre moi-même (section « Le geste de bascule »). Précédents : la phrase du 14/09/2026 « à coller dans Claude Code CLI, sur [noeud] » ([competence-privee]) et l'item du 05/12/2026 (coffre-avast). Garde côté ledger : `huissier-de-livraison` G27 ; contrôle : C19 de `engine/garde_de_sortie.py`.

## La phrase servie à l'humain est COURTE et pointe la version complète (ordre du 11/12/2026, rappel d'un ordre déjà donné)

l'humain, verbatim : « le début ne ressemble plus à mes phrases de reprise et que j'ai l'impression depuis 2 semaines que tu as remis le couvercle sur faire des phrases SUPER LONGUES alors que je t'avais demandé de compacter ça de telle sorte à ce que les phrases soient relativement courtes et que tu saches où chercher la "version complete", travaille sur ce point aussi stp ». <!-- accents-ok : verbatim de l'humain -->

Mesure du cas : la phrase de la session 2026-12-11#24 (chantier lm) faisait environ 3 000 caractères et ouvrait par « [SUCCESSEUR-DE 2026-12-11#24] ».

**La forme : quatre lignes au plus, 600 caractères au plus.**
1. « C'est l'humain. Reprise du chantier <slug> (session <sid>, <date>). »
2. « Lis d'abord <chemin exact de la version complète>. » : le handoff du chantier sur origin/main, ou `chat-forward/inbox/<sid>/`, qui porte l'état, les ordres verbatim, les règles du fil et la moisson.
3. « Reste : <le prochain geste, en une phrase>. » ; une réponse attendue de l'humain se nomme ici.
4. Facultative : une contrainte qui, oubliée, détruirait quelque chose.

**La version complète vit dans le handoff, jamais dans la phrase.** Le handoff est écrit et poussé AVANT que la phrase soit servie ; la phrase ne recopie aucun prix, aucune liste, aucune règle. Le marqueur `[SUCCESSEUR-DE <sid8>]` reste dans le fichier `.phrase.txt` du lanceur (COHER-F2, `ouvrir_successeur.py`), jamais en tête de la phrase servie à l'humain.

**Test fermé.** La phrase servie dépasse-t-elle 4 lignes ou 600 caractères, ou ne commence-t-elle pas par « C'est l'humain. » ? OUI : déplacer le détail dans le handoff, compacter, puis servir.

<!-- greffe-phrase-a-choix-vide-2026-12-11 -->

## Une phrase de reprise ne laisse jamais un choix en blanc (ordre du 11/12/2026)

Le cas. La session 2026-12-11#23, au plafond, range le choix de la règle de mesure du critère U en « réserve stratégique » et termine sa phrase par « Mon choix pour le critère U : », sans le choix ; la consigne « suivie de A ou B » reste AU-DESSUS du bloc, hors de ce que l'humain colle. Il colle la phrase telle quelle dans une conversation neuve, sans le fil ni les options. Sa réponse de 17:31, verbatim : « je veux pas répondre à ta merde, décide et pilote parce que je comprends pas grand chose. Je te rappelle juste que l'idée c'est qu'à chaque tâche/réponse, à chaque fois doit être utilisé ce qui fonctionne le mieux, donc au cas par cas ça utilise ou pas le plugin etc ».

La règle, avant de servir la phrase :
1. Chaque choix encore ouvert passe les trois colonnes de `chef-de-l-operationnel`. Exécution, mesurable, réversible : je le tranche, et la phrase porte le choix retenu en clair (« Choix retenu : A, parce que ... »).
2. Une règle de mesure ou une voie technique vers un objectif que l'humain a déjà fixé n'est jamais une réserve stratégique.
3. Un vrai fork stratégique se pose AVANT la bascule, en question sèche dans le fil. Jamais un blanc, un « A ou B ? » ni un `<à choisir>` dans un texte à coller : l'humain le lit sans le contexte qui permettait de choisir.

Test fermé, haiku-capable : la phrase contient-elle une ligne de choix (choix, option, décision, verdict, arbitrage, réponse, retenu) sans valeur, c'est-à-dire un libellé terminé par « : » en dernière ligne, ou suivi de `____`, `...`, `<...>`, `[...]` ou d'un « X ou Y ? » ? OUI : la phrase ne part pas, je tranche d'abord.

automatisme: CABLE G6, branche CHOIX EN BLANC de `engine/op_guard.py` (Stop, banc `engine/test_op_guard.py`) + C22 de `engine/garde_de_sortie.py` (V9 du veto, joué par le pont sur Claude Chat Claude.ai). Leçon : `lessons/2026-12-11-une-phrase-de-reprise-ne-laisse-jamais-un-choix-en-blanc.md`. crv: audit-ecosysteme-competences 2026-12-11#37.

## Le prochain geste d'une phrase de reprise se mesure avant de s'écrire (gravé le 18/12/2026)

Le cas. Le 16/12/2026, la phrase de la session 2026-12-16#24 ordonne « vérifie si [societe].com est libre, puis prépare avec moi l'achat du domaine » ; le plan du 15/12 disait déjà « acheter le nom de domaine ». Le domaine était acheté depuis octobre (DNS Cloudflare), l'hébergement tranché le 13/12. l'humain, 23h12 : « Le domaine est déjà acheté, ça avait pas percuté ? ». La section 2ter protège le LECTEUR ; celle-ci garde l'ÉMETTEUR.

Test fermé, avant d'écrire le prochain geste d'une phrase de reprise ou une ligne de plan pour un humain :
1. Le geste présume-t-il l'état d'un objet du monde (acheter, créer, réserver, choisir un outil, « vérifier si libre ») ? NON : écrire.
2. OUI : cet état a-t-il été MESURÉ dans cette session (sonde directe, ou lecture de la conversation qui l'a tranché) ? NON : mesurer d'abord, puis écrire le geste sur l'état mesuré, mesure en clair dans la ligne.

automatisme: COUVERT G5. Leçon : `lessons/2026-12-18-chat-14-le-prochain-geste-d-une-phrase-de-reprise-se-mesure-avant-de-s-ecrire.md`. crv: moisson-chat-14 2026-12-18.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** Reprise sans perte (« rsp ») se dit « erre esse pé », « R S P », « reprise complète », « reprise sans perte » ; bascule sans perte (« bsp ») se dit « bé esse pé », « B S P », « bascule sans perte ». Les deux sigles se ressemblent à l'oral : le SENS se tranche au contexte (j'arrive dans un fil neuf et je reconstitue = entrant ; je quitte le fil courant = sortant), et se dit en une demi-phrase.
- **La phrase de reprise ne se LIT JAMAIS à voix haute.** C'est un bloc collable de plusieurs centaines de caractères, fait pour une machine. En vocal elle est écrite côté machine (lanceur de reprise déposé sur le nœud cible, bus, fichier de reprise), et la voix dit seulement « la suite est prête, tu la retrouves sur ton Bureau » ou « je l'ouvre moi-même ».
- **Moisson d'abord, toujours, mais côté machine.** Servir une reprise reste une clôture : la moisson passe avant, par le solde en une commande via le pont ou par l'ouvrier ; la voix n'énumère pas la checklist, elle dit « leçons gravées, la suite est lancée ».
- **Zéro autorisation.** Déposer le lanceur, le lancer, ouvrir le successeur : opérationnel, donc sans « je lance ? ». La bascule de CONVERSATION reste à l'humain ; elle se recommande en mots (« on approche de la limite, je prépare la suite »), jamais en barre de jauge.
- **Travail de fond.** Assembler le paquet, persister les porteurs chiffrés, déposer et ouvrir le successeur partent à un ouvrier côté machine (`spawn-cli-autonome`), qui prouve l'ouverture et notifie seul.
- **Attente.** Jamais « j'attends que le successeur s'ouvre puis j'écris le témoin » : après expiration de l'outil d'attente, seule la lecture reste ; l'organe d'ouverture écrit lui-même son témoin.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
