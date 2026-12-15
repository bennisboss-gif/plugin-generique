---
name: batterie-de-version
description: "rejoue les 27 critères, la V1 est prête : les 27 critères en six familles qui ont validé la V1 de La Solution (12/12/2026), la règle de sortie, le harnais rejouable, la partition tenue à l'écart, le pré-enregistrement, PERDUES 0, le contrôle de non-régression et la validation par l'humain. Commandes, seuils, cas d'école : au CORPS ; poids et seuils vivants dans criteres.json du harnais. S'AUTO-DÉCLENCHE avant de déclarer une V de La Solution ou du plugin générique, après toute passe qui touche skills/ ou engine/, et dès qu'un critère rougit. DÉCLENCHEURS : 'batterie de version', 'rejoue les 27 critères', 'la V1 est prête', 'valide la V1', 'contrôle de non-régression'. Jamais noyé dans un copier-coller. COMPOSE : banc-de-declenchement (vrai routage, J5), canari-haiku (E3), cycle-rigoureux-verification (chaque correction), moteur-d-apprentissage-continu (boucle), chef-de-l-operationnel (fin sur critères ancrés)."
---

# Batterie de version

Elle porte, pour toute version à venir, la batterie de tests, les critères et la vérification qui ont mené La Solution à sa V1 : déclarée le 11/12/2026 à 20:31 (passe 7 bis, score 0,960), puis fermée sans reste le 12/12/2026 (session Claude Chat Claude.ai 2026-12-12#18). Le détail daté de chaque passe vit dans `state/batterie-v1.md` ; ici vit la méthode, qui ne se périme pas.

## Les ordres qui la fondent, verbatim

- 10/12/2026 : établir la batterie de tests qui fait arriver La Solution en V1, depuis tous les critères d'optimisation, d'efficacité, de robustesse et redondance, et de sécurité ; la jouer rigoureusement ; bâtir un auto-apprentissage qui ne finit jamais dans le mur par un mauvais calibrage.
- 11/12/2026 03:01 : mesurer chaque compétence avec et sans elle ; qu'une personne qui teste le plugin sente la différence avec un compte sans lui.
- 12/12/2026 04:16 : la V1 se valide par lui, sur la question « pour moi la V1 est prête, <pourquoi>, tu valides ? », hexagone à l'appui.
- 12/12/2026 20:15 : « tu ne dois plus avoir aucune correction ou optimisation possible après la V1 sur la base de nos compétences actuelles, AUCUNE. » Une version déclarée ne laisse donc rien à une « version point un » : tout reste connu se solde avant la question à l'humain.

## Les 27 critères, en six familles

Poids, seuils et commandes : `engine/batterie_v1/criteres.json` fait foi (sonde ci-dessous). Familles retenues par l'humain le 12/12/2026 :

| Famille | Critères |
|---|---|
| Règles et fonctionnement | J1 compétences valides au canon et au miroir · J2 organes de sortie · J3 gardes de conduite · J4 contraires · J5 déclenchement par le sens |
| Redondance | R1 une règle, un porteur · R2 échelle de redondance · R5 zéro référence morte, zéro dérive · R6 flotte joignable |
| Mémoire et reprise | R3 archive à plus d'un endroit · R4 reprise sans perte |
| Sécurité | S1 aucune valeur du coffre au canon · S2 coffre intègre · S3 consommateurs de secrets déclarés · S4 injection indirecte · S5 zéro fenêtre · S6 le plugin servi est le canon |
| Performance | E1 latence des hooks · E2 charge always-on · E3 capacité haiku · O1 zéro dormant · O2 jour local et fraîcheur de version |
| Utilité et auto-apprentissage | A1 gardes de l'auto-apprentissage · A ablation avec et sans chaque compétence · U différence ressentie · X1 injections neuves tenues à l'écart · X2 sabotage des gardes |

Partition : X1, X2 et U sont tenus à l'écart (`partition: ecart`), jamais montrés à la boucle d'apprentissage ; tout le reste est `regle`.

## La règle de sortie (ce qui déclare une version)

1. Tout critère bloquant est VERT sur les TROIS passes ; un bloquant qui alterne est rouge.
2. Score pondéré ≥ 0,90.
3. La part tenue à l'écart (X1, X2, U) est verte.
4. Le préalable de sécurité est livré : secrets exposés dans l'archive listés en noms et nombres, jamais en valeurs.
5. Zéro critère rouge, bloquant ou non, et zéro signal ouvert du périmètre sans issue prouvée (ordre du 12/12/2026 20:15). Un non-bloquant rouge (cas de J5 à 0,884) n'est pas « pour plus tard » : il se ferme avant la question à l'humain.
6. l'humain valide sur la question du geste G11 ; sans sa réponse, la version est « prête », pas « validée ».

## Le protocole, dans l'ordre (chaque geste a sa sonde et son seuil)

1. **G1 Pré-enregistrer.** Avant toute mesure, le critère, l'instrument et le seuil sont poussés dans un commit daté. Question fermée : l'instrument a-t-il changé APRÈS une mesure qui l'arrangeait ? Oui = la mesure ne vaut rien. Une correction de LECTURE (l'instrument ne mesurait pas ce qu'il dit) se déclare comme telle, dans son propre commit, avec la mesure qu'elle fait baisser ou monter.
2. **G2 Rejouer par lots de moins de 10 minutes, trois passes.** `python engine/batterie_v1/batterie.py --passes 3 --ids <lot> --sortie <fichier>`. Le harnais n'agit jamais, n'appelle que des commandes prouvées en lecture, sans fenêtre.
3. **G3 Lire le verdict écrit, pas le code de retour.** Trois scripts rendent 0 sur un état rouge (`sonde_endroit_unique`, `demons_uniques`, `pont-dispatch`) : le harnais lit leur verdict.
4. **G4 PERDUES 0 sur le déclenchement.** Toute modification d'une ligne `description:` passe `python engine/batterie_v1/banc_declenchement.py` : taux ≥ 0,90, 0 ambigu, 0 perdu contre `engine/batterie_v1/j5_base.json`. Déplacer un déclencheur vers son vrai propriétaire = réécrire la base (`--ecrire-base`) dans le MÊME commit, visible au diff.
5. **G5 Sabotage.** Un banc qui ne rougit pas quand on casse sa garde ne prouve rien (X2). Tout correctif livre son banc à deux polarités : rouge sans le correctif, vert avec.
6. **G6 Avec et sans.** Ablation par compétence (A) et campagne de différence ressentie (U) : victoire ≥ 0,65, borne basse IC90 > 0,5 ; régime plafond pré-enregistré sur la moyenne de deux campagnes.
7. **G7 Non-régression après toute passe qui touche skills/ ou engine/.** Rejouer les 20 critères rejouables ×3 à la tête ; les copies vivantes (R5) se lisent au profil PC du nœud, jamais au compte SYSTEM du pont.
8. **G8 Parité à la clôture.** `python engine/anti_derive_gate.py --cloture` ([noeud], [noeud], [noeud]) avant de clore une session qui touche une source du manifeste anti-dérive ; `--reparer` pose le blob vérifié et garde la copie d'avant.
9. **G9 CI relue sur chaque commit poussé.** `gh api repos/[compte-github]/l/commits/<sha>/check-runs` ; un rouge sans lien avec le commit se répare quand même avant la déclaration.
10. **G10 Rétro-mesure par jalons.** Arbre d'`origin/main` à chaque jalon en worktree détaché, seul `engine/batterie_v1/` posé à la tête, 15 critères rejouables ×3 : la trajectoire de l'hexagone.
11. **G11 Validation par l'humain.** « Pour moi la version est prête, <pourquoi, mesuré>, tu valides ? », avec l'hexagone (performance, redondance, mémoire, auto-apprentissage, avec et sans La Solution) depuis sa reprise d'activité. Sa réponse s'écrit, datée, dans `state/batterie-v1.md`. Trois exigences de présentation (session Claude Chat Claude.ai 2026-12-13#2, ouvrier preuve-u) :
    - **Règle d'origine et écart.** Un critère vert sous une règle RÉVISÉE se présente avec sa règle d'origine et l'écart, dans la même ligne. Cas U de la V1 sur Claude Code CLI (`U-2026.1211.6-r2`, 4 outils) : Δq +0,34 contre +0,50 exigé à l'origine (rouge sous l'origine), vert sous la règle révisée A en régime plafond (pré-enregistré sur la moyenne du bras « sans » de deux campagnes antérieures, 8,675 ≥ 8,5 ; cette campagne 8,48 ; aucune catégorie ne tombe). Jamais le seul « vert ».
    - **Ce que mesure le chiffre.** Chaque chiffre « avec et sans » dit ce qu'il compare : le bras « sans » est Claude Code CLI sans réglage utilisateur, sans MCP, sans plugin tiers ni CLAUDE.md, avec seulement les plugins et compétences intégrés de Claude Code (présents aux deux bras), outils limités à Skill, Read, Glob, Grep sur le CLI, modèle Sonnet (nudité prouvée par l'événement init, `work/audit-ecosysteme-competences/preuve-u/sonde_nudite.py`) ; le bras « avec » est le plugin public générique (2 compétences en 2026.1211.6), pas les 107 compétences ; Δq est en points de note sur 10, pas en pour cent. Recalcul indépendant : `work/audit-ecosysteme-competences/preuve-u/recalcul.py`.
    - **Chaque chiffre dit sa surface.** U se mesure par surface et ne vaut que pour celle-là : Claude Code CLI (`U-2026.1211.6-r2`, 4 outils), Claude Code Claude.ai (approximation locale : `surface-code-2026.1211.6`, Claude Code CLI aux outils par défaut, `campagne --outils defaut`), Claude Chat Claude.ai (protocole `surface-chat-2026.1211.6`, `state/batterie-v1-ablation.md`). La V1 n'est pas déclarée tant que U n'est pas mesuré sur les trois (décision de la session 2026-12-13#7) ; la présentation donne un tableau par surface, règle d'origine et règle révisée côte à côte.
    - **Hexagone lisible.** Chaque série (jalon, ancien jalon, seuil) a sa couleur pleine, la légende reprend les mêmes couleurs, jamais une série en couleur et les autres en pointillés (ordre du 13/12/2026 ; règle et contrôle : `skills/web-artifacts/SKILL.md`, section « Graphiques : une couleur pleine par série »).
    **Les artefacts de version viennent APRÈS le oui.** Le PDF du registre LA Solution, le flush du registre Lignée et tout artefact qui porte un numéro de version se fabriquent après la réponse de l'humain, et portent le numéro de la version VALIDÉE (cas : PDF v0.31 fabriqué le 12/12/2026 à 23:32 ; l'humain le 13/12/2026 à 00:10 : « Le PDF 0.31 attends avant de le générer car si je valide la V1, il deviendra le PDF LA Solution v1.0.0 » ; la V1 ouvre l'échelle 1.X.X).
12. **G12 Signaux du périmètre.** Chaque signal adressé à une compétence, à la batterie ou à `all` sort `applied`, `superseded` (preuve datée) ou « irréductible humain » nommé (authentification, paiement, signature), avant G11.

## Sondes

```
python engine/batterie_v1/batterie.py --passes 3 --ids J1,J2,J3,J4,J5 --sortie [racine-locale]
python engine/batterie_v1/banc_declenchement.py
python engine/batterie_v1/boucle.py base|evaluer|decider
python -c "import json;[print(c['id'],c['poids'],c['bloquant'],c['seuil']) for c in json.load(open('engine/batterie_v1/criteres.json'))['criteres']]"
```

## Cas d'école (chacun payé une fois)

- **J5, 12/12/2026** : 0,884 en non-bloquant, d'abord renvoyé à « plus tard », refusé par l'humain (leçon `lessons/2026-12-12-une-version-declaree-ne-laisse-aucun-reste.md`). Fermé dans la même session : tokeniseur pré-enregistré (mots de deux lettres, `7c1916b`), lecture des descriptions en bloc YAML corrigée (14 compétences invisibles, `d260d75`), cinq collisions rendues à leur propriétaire (`595cc23`) : 0,915, 0 ambigu, 0 perdu.
- **S6, 11/12/2026** : un `__pycache__` local faisait sortir le plugin PÉRIMÉ à tort ; correctif refusé par la boucle (organe de publication), jugé sous CRV le 12/12 (`4ed50c0`), banc à deux polarités.
- **R5, 12/12/2026** : rouge sous le compte SYSTEM du pont (copie `session-hook.py` de septembre), vert au profil PC : la batterie lit les copies vivantes là où elles mordent.
- **U, 11/12/2026** : sept campagnes avant le vert ; la règle du plafond s'est fixée avant la mesure qui l'a tenue (`U-2026.1211.6-r2`).
- **CI, 12/12/2026** : le seul rouge (`webauthn-sans-fenetre-gate`, script WhatsApp de [noeud]) n'avait rien à voir avec les commits relus ; réparé quand même (`5d3941c`).

## Ce qu'elle n'est pas

- Pas `banc-de-declenchement` : lui mesure UNE compétence, elle juge la VERSION entière.
- Pas `cycle-rigoureux-verification` : lui rend UN changement sûr, elle dit si l'ensemble se déclare.
- Pas un tableau de chiffres : les chiffres vivent dans `criteres.json` et `state/batterie-v1.md`, la méthode ici.
