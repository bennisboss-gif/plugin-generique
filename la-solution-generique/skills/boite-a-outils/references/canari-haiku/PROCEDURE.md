---
name: canari-haiku
description: "Mesure si un protocole est réellement EXÉCUTABLE par un petit modèle, en le lui faisant exécuter, au lieu de le juger à l'œil. Différentiel à deux bras sur les mêmes cas, bras faible contre bras fort, en local à coût zéro. Sépare mécaniquement cinq états, dont : HAIKU_CAPABLE, PROTOCOLE_FLOU (le faible diverge, le fort trouve), PROTOCOLE_TROMPEUR (le faible est unanime sur une réponse FAUSSE, l'état le plus dangereux car un banc à variance seule le rend vert), CAS_MAL_CHOISI (les deux bras divergent : c'est le cas qui est mauvais, pas le protocole). Deuxième couche au-dessus du gate syntaxique `engine/haiku_capable_gate.py`, qui ne voit pas les règles qui se recouvrent sans priorité déclarée. S'AUTO-DÉCLENCHE avant toute V1 de compétence et sur tout protocole rattrapé deux fois par un garde-fou. DÉCLENCHEURS : 'canari haiku', 'passe le canari', 'est-ce haiku-capable', 'canari aïkou'. COMPOSE : banc-de-declenchement mesure le DÉCLENCHEMENT, celui-ci mesure l'EXÉCUTION."
---

# Canari-Haiku

Ordre du 17/07/2026, re-posé le 05/08 : la plus faible des IA doit pouvoir EXÉCUTER et
ORCHESTRER La Solution. Le contrat `state/haiku-capable-gate.md` porte ce principe depuis le
17/07 et nomme lui-même ce qui lui manquait, item 1 de son RESTE À FAIRE : « comment on fait
exécuter un protocole par Haiku, quel jeu de cas, quel verdict binaire, **comment on distingue
protocole flou de cas de test mal choisi** ». Cette compétence est cette réponse-là.

## Les deux couches, et pourquoi il en faut deux

| | Gate syntaxique | Canari |
|---|---|---|
| Organe | `engine/haiku_capable_gate.py` | `skills/canari-haiku/canari.py` |
| Mesure | 5 propriétés du TEXTE | l'EXÉCUTION du texte |
| Coût | nul | environ 5 minutes par protocole, en local |
| Portée | les 268 fichiers du corpus [CORRIGÉ le 07/12/2026 : 506 fichiers mesurés le 07/12/2026, 102 corps `skills/*/SKILL.md` et 404 leçons `lessons/*.md` (cibles `CIBLE_RE` et `RECIT_RE` de `engine/haiku_capable_gate.py`), dont la CI ne juge que ceux que le diff touche ; source : `git ls-files`] | les seuls protocoles qui déclarent des cas |
| Angle mort | des règles qui se recouvrent sans priorité déclarée | un protocole sans cas déclarés |

Le gate est le plancher gratuit ; le canari est la mesure réelle. **Aucun ne remplace l'autre.**

Preuve mesurée le 05/08/2026, dans les deux sens.

**La couche 2 refuse ce que la couche 1 accepte.** Le témoin `cas/protocole-sournois.md` satisfait
les cinq critères du gate et il le déclare CONFORME ; le canari le refuse, code 1. Une mesure
syntaxique ne peut pas atteindre ce qu'un texte ne dit pas.

**Et la couche 2 accepte ce que la couche 1 refuse.** Le témoin `cas/protocole-flou.md`, truffé de
formules de jugement, est refusé par le gate sur cinq violations du critère « zéro formule de jugement » (C5, `state/haiku-capable-gate.md`) et exécuté par les petits
modèles avec une fidélité de 1.00. Un mot de hedge signale l'hésitation de celui qui ÉCRIT ; il ne
retire pas l'information. Tant qu'un ORDRE reste dérivable, un exécutant s'en sert.

Quand les deux couches divergent, **celle qui EXÉCUTE tranche.**

## Le protocole, 6 gestes

1. **Écrire le bloc `## CANARI` DANS le protocole jugé**, jamais dans le banc. Format exact :
   une ligne `- cas: <situation>` puis une ligne `  attendu: <UN_SEUL_MOT>`. Minimum 2 réponses
   attendues DISTINCTES, sinon le jeu de cas se devine sans lire le protocole et rendrait vert
   une page blanche (le canari refuse et rend le code 2).
2. **Lancer les trois bras sur les mêmes cas.** Bras faible = 2 petits modèles, 3 passes chacun,
   température 0.8. Bras fort = 1 gros modèle, 3 passes. Température non nulle à dessein : à
   température 0 un modèle unique ne peut pas diverger, donc la stabilité vaudrait 1 par
   construction et ne mesurerait rien. Bras PLACEBO = les mêmes petits modèles sur le même cas
   avec le protocole REMPLACÉ par « aucune règle n'est fournie ». Il répond à la question que rien
   d'autre ne pose : ce cas est-il devinable à vide ?
3. **Lire DEUX grandeurs, pas une.** FIDÉLITÉ = part des lectures égales à l'attendu.
   STABILITÉ = part de la réponse majoritaire, quelle qu'elle soit. Une seule des deux ment.
4. **Croiser les deux bras pour trancher les quatre états** (le tableau ci-dessous). [CORRIGÉ le 07/12/2026 : cinq états, CAS_TROP_FACILE compris ; source : le tableau de verdict ci-dessous et le banc `test_les_cinq_etats_sont_exhaustifs` de `skills/canari-haiku/test_canari.py`]
5. **Sortir les CAS_MAL_CHOISI du dénominateur** et les rapporter à part. Un cas que personne ne
   peut dériver n'est pas un échec du protocole. Même règle que le taux d'erreur de
   `banc-de-declenchement` : conflater une mesure impossible et une mesure ratée empoisonne le taux.
6. **Échec = RÉÉCRIRE le protocole, jamais monter en modèle.** C'est la clause du contrat de 17/07,
   et elle est la seule qui rende le local-first atteignable.

## Le tableau de verdict

| fidélité faible | fidélité forte | stabilité faible | verdict | ce que ça veut dire |
|---|---|---|---|---|
| 1.00 | sans objet | sans objet | HAIKU_CAPABLE | le protocole tient |
| < 1 | 1.00 | < 1 | PROTOCOLE_FLOU | le texte manque une précision que le fort supplée |
| 0.00 | 1.00 | 1.00 | PROTOCOLE_TROMPEUR | lu de travers, mais TOUJOURS de la même façon |
| < 1 | < 1 | < 1 | CAS_MAL_CHOISI | la réponse n'est dérivable de rien : le cas est mauvais |
| toute | toute | toute | CAS_TROP_FACILE | le bras PLACEBO répond juste : le cas ne mesure rien |

Les deux derniers états s'excluent du dénominateur pour des raisons opposées et également bonnes :
CAS_MAL_CHOISI n'est dérivable par personne, CAS_TROP_FACILE est dérivable sans le protocole.

**PROTOCOLE_TROMPEUR est l'état qui justifie tout le reste.** Un protocole lu de travers de façon
constante a une stabilité parfaite : un banc qui ne regarderait que la dispersion le rendrait
VERT. C'est la forme locale du faux vert. L'ordre des tests dans `verdict()` le teste AVANT
PROTOCOLE_FLOU, sinon il se lirait comme un défaut moins grave qu'il n'est.

## Les sondes

Mesurer un protocole, et lire son code de sortie (0 conforme, 1 non conforme, 2 non testable) :

```
python skills/canari-haiku/canari.py skills/<nom>/SKILL.md
```

Compter ce qui est seulement TESTABLE dans le dépôt, c'est-à-dire la couverture :

```
python skills/canari-haiku/canari.py --inventaire .
```

Banc à deux polarités. Hermétique, sans aucun modèle, moins d'une seconde, 11 tests [CORRIGÉ le 07/12/2026 : 12 tests, 12 sur 12 au rejeu du 07/12/2026 ; source : `grep -c 'def test_' skills/canari-haiku/test_canari.py` et `python -B skills/canari-haiku/test_canari.py`] :

```
python skills/canari-haiku/test_canari.py
```

Mesure vivante sur les vrais petits modèles, environ 15 minutes pour les 3 témoins :

```
python skills/canari-haiku/test_canari.py --live
```

## Garde : une couverture n'est pas un taux de réussite

`--inventaire` compte les protocoles qui PEUVENT être mesurés. Un protocole sans bloc `## CANARI`
n'est pas conforme et n'est pas non conforme : il est INCONNU. Annoncer « 1 sur 1 conforme »
quand 1 seul protocole sur 77 déclare des cas [CORRIGÉ le 07/12/2026 : mesure du 07/12/2026, 10 compétences testables sur 102, 0 leçon sur 404, 1 doctrine sur 58 ; source : `python -B skills/canari-haiku/canari.py --inventaire .`] serait un vert par vacuité. Rapporter les deux
chiffres, toujours : combien sont testables, et parmi eux combien passent.

## Garde : le critère est IMPORTÉ, jamais recopié

Les réponses attendues vivent dans le protocole jugé. Un juge qui porte sa propre copie du critère
produit un faux rouge permanent dès que les deux copies divergent, et rien ne marque l'obsolète
(`lessons/2026-08-04-un-juge-doit-importer-le-critere-du-constructeur.md`).

## Biais assumé, dans le sens prudent

La liste fermée des réponses possibles est donnée au modèle. L'épreuve est donc PLUS FACILE qu'en
situation réelle, où l'exécutant doit produire le vocabulaire lui-même. Un échec ici est une preuve
forte d'ambiguïté ; un succès n'est qu'un plancher franchi. Le biais ne peut pas fabriquer de faux
rouge, et c'est pour cela qu'il est choisi.

**Il fabrique en revanche des faux VERTS, et c'est mesuré**, pas supposé : le témoin flou est passé
avec 1.00. Le bras placebo ferme une partie de cette porte, celle des cas devinables à vide. Il
n'en ferme pas la totalité, et ce qui reste ouvert est écrit dans `doctrine/haiku-capable.md`.

## Compose, ne double pas

`banc-de-declenchement` mesure si une compétence se DÉCLENCHE au bon moment ; le canari mesure si
elle s'EXÉCUTE sans ambiguïté une fois déclenchée. `cycle-rigoureux-verification` porte la rigueur
pré-prod ; `essaim-multi-modeles` porte la délibération. Le canari ne fait qu'une chose : dire si
un petit modèle sait exécuter ce texte, et lequel des quatre défauts le bloque. [CORRIGÉ le 07/12/2026 : cinq états au tableau de verdict, dont trois défauts du protocole ou du cas (PROTOCOLE_FLOU, PROTOCOLE_TROMPEUR, CAS_MAL_CHOISI) et un cas qui ne mesure rien (CAS_TROP_FACILE) ; source : le tableau de verdict et `test_les_cinq_etats_sont_exhaustifs` de `skills/canari-haiku/test_canari.py`]

## CANARI

- cas: sur les 6 lectures du bras faible la reponse attendue sort 6 fois
  attendu: HAIKU_CAPABLE
- cas: le bras faible donne 3 reponses differentes, le bras fort donne 3 fois la reponse attendue
  attendu: PROTOCOLE_FLOU
- cas: le bras faible donne 6 fois la meme reponse et cette reponse n'est pas l'attendue, le bras fort donne 3 fois l'attendue
  attendu: PROTOCOLE_TROMPEUR
- cas: le bras faible donne 3 reponses differentes et le bras fort donne aussi 3 reponses differentes
  attendu: CAS_MAL_CHOISI
- cas: le bras placebo, qui lit le cas sans aucun protocole, donne 6 fois la reponse attendue
  attendu: CAS_TROP_FACILE

## Le banc, et d'où viennent les réponses attendues

Bras faible : `llama3.2:3b`, `qwen2.5:3b`. Bras fort : `qwen2.5:14b`. Les deux tournent en local, donc à coût zéro (gâchette LOCAL-FIRST LLM, le local d'abord pour tout traitement par modèle de langage (G11), `doctrine/local-first.md`).

Haiku = étalon de faiblesse : le nom désigne le niveau du plus faible exécutant visé, jamais un appel. Le tier Claude Haiku reste banni (`skills/routeur-semantique-modeles/SKILL.md`, section « Échelles canoniques », ordre du 10/07/2026) ; le canari n'appelle que des bras locaux (`FAIBLES_DEFAUT` et `FORT_DEFAUT` de `canari.py` : `llama3.2:3b`, `qwen2.5:3b`, `qwen2.5:14b`, servis par Ollama sur la machine même, `HOTE_DEFAUT` du même fichier).

**Barreau suivant, posé le 18/12/2026 (ordre « sk bro » de l'humain, mission relais-routines).** Le bras local de 3 milliards de paramètres a échoué à jouer Haiku (5 cas sur 5 rendus PROTOCOLE_FLOU, fidélité de 0,00 à 0,50), donc le canari passe au barreau au-dessus : `--faibles claude-haiku-5-5` lit le protocole par `claude -p` sur l'abonnement, en contexte minimal (classe `Claude` de `canari.py`, même montage que `apps/relais-pensees-un proche/etage_llm.py`), jamais par l'API facturée (aucune clé n'existe pour ce chemin et la garde `api_facturee_gate.py` la refuse). Le tier Claude Haiku n'est donc plus banni pour CE test : il EST l'étalon visé. Un modèle `claude-*` se lit en parallèle, un modèle local reste séquentiel. Quand le bras fort local dépasse la minute par cas (qwen2.5:14b sur un protocole de 12 000 caractères : plus de 9 minutes pour 15 lectures, mesuré le 18/12/2026), `--fort claude-sonnet-5-5` le remplace : 5 cas, 45 appels, 55 secondes, 0,37 USD déclaré (abonnement). Commande : `python skills/canari-haiku/canari.py skills/<nom>/SKILL.md --faibles claude-haiku-5-5 --fort claude-sonnet-5-5`.

Les quatre états séparés mécaniquement [CORRIGÉ le 07/12/2026 : cinq états, CAS_TROP_FACILE compris, qui sort aussi du dénominateur ; source : le tableau de verdict et `test_les_cinq_etats_sont_exhaustifs` de `skills/canari-haiku/test_canari.py`] sont ceux que le contrat du 17/07 demandait de distinguer sans en donner le moyen. `CAS_MAL_CHOISI` sort du dénominateur : un cas que les deux bras ratent juge le cas, pas le protocole.

**Les réponses attendues sont IMPORTÉES du protocole jugé, via son bloc `## CANARI`, jamais recopiées par le juge.** Un juge qui réécrit l'attendu mesure sa propre lecture, plus le protocole.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « canari haiku » se transcrit « canari aïkou », « canari haïku », « canari aï cou » ; « passe le canari », « est-ce aïkou capable », « c'est haïku capable ? » valent le déclencheur écrit.
- **Sortie parlée.** Le verdict se dit en mots (« haïku-capable », « protocole flou sur deux cas sur cinq », « protocole trompeur, à réécrire ») ; la table des fidélités et des stabilités, les codes de sortie et les noms des modèles ne se lisent pas, ils restent dans le rapport côté machine.
- **Zéro autorisation.** Lancer le canari sur un protocole qui déclare son bloc `## CANARI` est une mesure locale à coût nul : jamais « je lance le canari ? ». Un protocole sans bloc est INCONNU, et le dire suffit.
- **Travail de fond.** La mesure vivante dure de 5 à 15 minutes sur les petits modèles locaux : elle part à un ouvrier côté machine (`spawn-cli-autonome`), qui écrit le verdict et notifie. La réécriture d'un protocole flou ou trompeur (geste 6 : réécrire, jamais monter en modèle) part avec lui.
- **Limite de l'outil d'attente.** Jamais « j'attends le verdict puis je réécris le protocole » : après expiration, seule la lecture reste. C'est l'ouvrier qui réécrit et repasse le canari ; la voix ne fait que lire son verdict ensuite.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
