---
name: livres-de-design
portee: ouverte
description: "Neuf livres de design en fiches de travail (Refactoring UI, typographie du web, Krug et Nielsen, Don Norman, guide iOS d'Apple, micro-interactions, niveau Awwwards, Lean UX, revue à la Steve Jobs), chacun avec son diagnostic en questions oui ou non. Aiguille du SYMPTÔME vers UN livre, puis une section. S'AUTO-DÉCLENCHE quand un écran, un site ou une appli cloche sans qu'on sache dire pourquoi (c'est moche, amateur, plat, trop chargé, illisible, confus, les gens se perdent), qu'on veut un rendu qui marque, une police, un accord de polices, une appli iPhone, un bouton qui répond, ou un avis de design tranché. DÉCLENCHEURS : 'livres de design', 'pourquoi c'est moche', 'revue de design', 'audit UX', 'quelle police'. COMPOSE : [competence-privee] et web-artifacts fabriquent, [competence-privee] (annexe design) tient les portes chiffrées, ui-ux-pro-max les données. PAS pour l'identité [societe] ou [societe]."
---

# Livres de design

Reprise le 22/12/2026 de `wondelai/skills` (commit a060189 du 19/12/2026, MIT, texte dans `LICENSE-upstream.txt`), sur ordre : son short « 9 livres de design en skills Claude ». Les neuf compétences d'origine tiennent ici en une seule, pour que l'aiguillage se fasse par le symptôme et sans nom à connaître. Les fiches sont en anglais, telles quelles ; seuls les liens d'affiliation, les notices d'auteur et une liste de sites tiers (avertissement W011 de Snyk) ont été retirés.

## Quel livre ouvrir

Lire la colonne de gauche, s'arrêter à la première ligne vraie. UN livre par question.

| Ce qu'on constate ou demande | Livre (`livres/<nom>/LIVRE.md`) | Section |
|---|---|---|
| Ça fait amateur, plat, tout se vaut, trop de couleurs | `refactoring-ui` | 1. Visual Hierarchy, puis 4. Color |
| Texte dur à lire, quelle police, quel accord, quelle taille | `web-typography` | 3 à 6 |
| Les gens se perdent, ne trouvent pas, abandonnent un formulaire | `ux-heuristics` | les dix règles, puis `references/audit-template.md` |
| On se trompe toujours au même endroit, on ne devine pas quoi faire | `design-everyday-things` | The Two Gulfs, puis 3. Signifiers |
| Application iPhone ou iPad, widget, permission | `ios-hig-design` | la section du composant |
| Un bouton, un interrupteur, une attente qui semble morte | `microinteractions` | 1. Triggers et 3. Feedback |
| Un site qui doit marquer, un premier écran mémorable | `top-design` | The Seven Pillars |
| On n'est pas sûr que l'idée serve, on veut l'essayer vite | `lean-ux` | 2. Hypothesis Statements |
| Trop de fonctions, est-ce assez bon pour sortir | `steve-jobs-design-review` | 2. Focus, puis 7. Running the Review |

Afficher le diagnostic du livre choisi, quelle que soit la surface (rien d'affiché : le nom du livre est faux, relire la table) :

```bash
D=$(ls -d /mnt/skills/plugins/la-solution-chat:livres-de-design ~/.claude/plugins/synced/*/la-solution-*/skills/livres-de-design ~/.claude/plugins/cache/la-solution/*/*/skills/livres-de-design [racine-locale] skills/livres-de-design 2>/dev/null | head -1)
awk '/^## Quick Diagnostic/{p=1;next}/^## /{p=0}p' "$D/livres/refactoring-ui/LIVRE.md"
```

## Gestes

1. Afficher le tableau « Quick Diagnostic » du livre choisi (commande ci-dessus) et le jouer sur la page réelle, capture à l'appui. Chaque ligne : oui, non, ou sans objet.
2. Aucun non : le dire et s'arrêter. Le livre suivant ne s'ouvre que sur un autre symptôme.
3. Des non : corriger les trois plus gênants, chacun avec la section du tableau. Un fichier de `references/` ne s'ouvre que si la section y renvoie.
4. Rejouer le tableau après correction, sur une nouvelle capture.
5. Rendre en français, sans nom de livre ni note sur dix : ce qui gênait, ce qui a changé.

## Ce qui passe avant les livres

- L'identité [societe] ou [societe] : `[competence-privee]`, `canon-du-passe`, et pour le site d'[societe] la section « L'allure » de son README.
- Les demandes de l'humain : une seule proposition, aucune planche de variantes, phrases courtes, langue par drapeaux.
- Les portes chiffrées de `[competence-privee]` (contraste, cibles, longueur de ligne) quand un livre donne un autre chiffre.
- « Smooth-scroll library » et curseur dessiné, conseillés par `top-design` : non. Le défilement et le curseur restent ceux du visiteur.

## Premier passage, le site d'[societe] (22/12/2026)

| Livre | Avant correction | Corrigé |
|---|---|---|
| `refactoring-ui`, 8 lignes | 1 non : lignes des mentions légales trop longues | largeur ramenée à 66 caractères |
| `web-typography`, 10 lignes | aucun non : 19 px, interligne 1,5, 100 Ko de polices | |
| `top-design`, 12 lignes | 2 non : sélection de texte par défaut, défilement par défaut | sélection au vert de la marque ; défilement gardé exprès |

## Surface vocale

« quelle police », « pourquoi c'est moche » passent tels quels ; « Awwwards » arrive en « awards », « Krug » en « crug ». La voix rend au plus trois corrections, sans titre de livre.
