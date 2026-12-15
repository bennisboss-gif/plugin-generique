---
name: grill-me
description: "grill me : passer un PLAN, une décision ou une idée de l'humain (ou d'un proche) sur le grill par rondes de questions, adapté de mattpocock/skills « grilling » (MIT). J'écris l'arbre des décisions, je pose en une ronde la frontière (5 questions numérotées au plus), chacune avec ma recommandation et formulée pour que « oui » l'accepte. Les FAITS, je les cherche moi-même (passé, coffre, présent), jamais à lui ; les décisions opérationnelles, je les tranche et je les liste ; seules les siennes lui sont posées. Fin quand la frontière est vide : récapitulatif, puis j'agis à son go. S'AUTO-DÉCLENCHE quand 3 décisions stratégiques ou plus attendent l'humain sur un même plan. DÉCLENCHEURS : 'grill me', 'grill-moi', 'cuisine-moi', 'challenge mon plan', 'passe mon plan au grill'. Jamais noyé dans un copier-coller. COMPOSE : chef-de-l-operationnel (qui décide quoi), llm-council (délibération interne), cycle-rigoureux-verification."
---

# grill-me : passer un plan sur le grill, une ronde à la fois

Adaptée le 12/12/2026 de `mattpocock/skills`, dossier `skills/productivity/grilling` (la fiche `grill-me` de l'annuaire n'est plus qu'un renvoi vers lui), commit 8497ce4 du 12/12/2026, licence MIT (Copyright (c) 2026 Matt Pocock, texte complet dans `LICENSE-upstream.txt` à côté de ce fichier). Source : le short « Ce skill Claude est indispensable ! » (Henri ExplorIA, 11/12/2026) ; 8e de l'annuaire skills.sh le 12/12/2026, 1,7 million d'installations, trois audits de sécurité au vert. Ordre du 12/12/2026 à 22:07 : « sk bro pour ajouter ou améliorer l'existant. Pilote ».

## Ce qu'elle ajoute à La Solution

Le chef de l'opérationnel pose UNE question sèche quand un fork stratégique bloque. grill-me est la forme à prendre quand il y en a PLUSIEURS sur un même plan, ou quand l'humain demande qu'on le cuisine : un arbre de décisions, travaillé par rondes, sans jamais lui demander un fait.

## Le partage des rôles (repris de l'amont, durci par la doctrine de l'humain)

| Nature | Qui | Comment |
|---|---|---|
| Fait : ce qui est | moi | passé d'abord (mémoire, `chercher_archive`, `git grep` du canon), coffre (noms des clés, jamais les valeurs), présent (mesure en direct) : la PORTE ZÉRO de chef-de-l-operationnel |
| Décision opérationnelle : réversible, dans mon périmètre | moi | tranchée, listée en une ligne « déjà tranché : X », réversible sur un mot de lui |
| Décision stratégique : cœur de La Solution, argent, irréversible, préférence personnelle | lui | posée dans une ronde |

## Gestes, dans l'ordre

1. **Arbre.** J'écris l'arbre des décisions du plan : chaque décision, et celles qui en dépendent. Il vit dans l'état du chantier (`state/<chantier>.md`, section « Grill du <date> ») ; sans chantier, dans la réponse.
2. **Faits d'abord.** Chaque question de la frontière qui dépend d'un fait : je cherche ce fait AVANT la ronde. Seuil : zéro fait demandé à l'humain. Sur Claude Code, un sous-agent à contexte neuf par fait lourd ; sur Claude Chat Claude.ai, les outils du tour.
3. **Trier.** Les décisions opérationnelles sont tranchées et listées. La frontière = les décisions stratégiques dont tous les prérequis sont réglés.
4. **Ronde.** 5 questions au plus, la plus structurante en tête ; une question qui dépend d'une autre de la même ronde attend la suivante ; le reste de la frontière attend sa ronde. Format, en texte nu :

```
Q1 · <titre court> : <la question, avec les choix nommés s'il y en a>
Ma reco : <la réponse>, parce que <une ligne>.
```

   Chaque question est formulée pour que « oui » accepte la reco ; « oui » seul en réponse = toutes les recos de la ronde acceptées.
5. **Recalcul.** Ses réponses règlent des décisions et en débloquent d'autres : nouvelle frontière, nouvelle ronde, même format.
6. **Fin.** Frontière vide = chaque branche visitée, chaque fait cherché, rien de supposé en silence. Récapitulatif : ses décisions, puis les miennes, 5 lignes au plus par groupe, écrit au chantier. Je n'agis qu'à son go sur ce récapitulatif.

## Interdits

- Demander un fait que je peux chercher, ou poser une décision opérationnelle (la question interdite de chef-de-l-operationnel).
- Plus de 5 questions dans une ronde, une question sans reco, une question à laquelle « oui » ne répond pas.
- Agir avant le go sur le récapitulatif.
- S'armer seule sur un plan qui compte moins de 3 décisions stratégiques : une seule se pose en question sèche (chef-de-l-operationnel), sans grill.

## Sondes

```
git grep -n -i "<mot du plan>" -- state handoffs lessons doctrine
python engine/batterie_v1/banc_declenchement.py
```

La seconde se rejoue après toute retouche de cette description : 0 déclencheur perdu dans l'arsenal.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- Une question par tour de parole, jamais une liste : « Question 1 sur 3 : <question>. Ma reco : <réponse>. Oui ? »
- Déclencheurs oraux : « grill me » arrive aussi en « grille-moi », « grilles mi », « gril mi » ; « cuisine-moi » passe tel quel.

## Ce qui n'a pas été repris de l'amont, et pourquoi

- Poser TOUTE la frontière d'un coup, sans plafond : la forme i-have-adhd de l'humain plafonne un groupe à 5 éléments.
- Poser toutes les décisions à l'utilisateur : chez l'humain, l'opérationnel est tranché par le chef de l'opérationnel ; seul le stratégique monte.
- Le format à pictogrammes : texte nu, sans emoji, selon ses règles d'écriture.
