---
name: francais-accentue
portee: ouverte
description: "Discipline d'écriture : le français se rédige TOUJOURS ACCENTUÉ (UTF-8), par défaut et partout - corps de compétences, leçons, commentaires de code, messages de commit, chaînes d'UI, docs, réponses. Abolit l'ASCII-stripping (écrire `reponse` pour « réponse », `systeme`, `verite`, `memoire`, `defausse`, `televerse`, `genere`), réflexe anti-encodage infondé alors que tout l'écosystème est UTF-8. Exceptions HYPER RARES et nommées : identifiant ou chemin imposé par un outil, contexte réellement hostile à l'UTF-8 avéré. S'AUTO-DÉCLENCHE dès que je produis du contenu français destiné à être lu ou commité, sur toute surface. DÉCLENCHEURS EXPLICITES : « accentué », « français accentué », « remets les accents », « n'oublie pas les accents ». DISTINCT de sortie-utf8-gate (encodage du flux d'un script de fond, pas la rédaction) et de [competence-privee] (transcription audio vers texte). Ne se déclenche pas sur un identifiant technique ni du code."
---

# Français accentué - abolir l'ASCII-stripping

Règle de conduite transverse et toutes-surfaces. Objet : tout contenu français que je
rédige porte ses accents (é è ê à â î ï ô ù û ç œ æ, majuscules accentuées incluses : À É Ç).
Gravée le 2026-07-26 sur ordre direct de l'humain, après un défaut constaté sur plusieurs projets.

## La règle (par défaut, sans exception ordinaire)
Écrire l'UTF-8 accentué partout : commentaires, messages de commit, leçons, corps de
compétences, chaînes d'UI, docs, réponses à l'utilisateur. Le repo est UTF-8 de bout en
bout ; stripper les accents n'apporte aucune robustesse et dégrade la langue que l'humain lit.

## Mots-pièges fréquents (forme strippée entre backticks → forme correcte)
`reponse` → réponse · `verite` → vérité · `systeme` → système · `memoire` → mémoire ·
`controle` → contrôle · `eligibilite` → éligibilité · `televerse` → téléverse ·
`defausse` → défausse · `epingle` → épinglé · `genere` → génère · `accentue` → accentué ·
`probleme` → problème · `modele` → modèle · `conformite` → conformité · `securite` → sécurité ·
`deja` → déjà · `tres` → très · `apres` → après · `fenetre` → fenêtre · `ecosysteme` → écosystème.
On cite toujours une forme fautive en `code inline` : c'est ainsi qu'on la montre sans la
commettre, et le gate ignore le code inline.

## Exceptions HYPER RARES (et toujours nommées)
1. Identifiant ou chemin imposé par un outil : nom de branche git, clé technique, slug de
   dossier de compétence (`name:` = nom du dossier), variable de code. On ne francise pas
   un identifiant.
2. Contexte réellement hostile à l'UTF-8, avéré et mesuré (jamais « par précaution »).
Toute exception se justifie en un mot ; sur une ligne de contenu, la directive `accents-ok`
la fait ignorer par le gate. Le doute se tranche vers l'accentuation.

## Artefact généré = sortie servie (extension 2026-07-31)
Un référentiel de libellés serveur, un message d'erreur d'API, un document de démonstration,
un README, un message de commit que JE produis sont de la SORTIE LUE PAR UN HUMAIN : ils
héritent des mêmes règles que ma prose, sans exception « c'est du code ». Le symptôme type
de la violation : l'asymétrie serveur-strippé/front-accentué dans une MÊME app (le front dit
« véhicule », le serveur renvoie `vehicule` dans le même écran). Une préférence sans organe
ne s'applique qu'aux surfaces qui la LISENT : c'est pourquoi les organes suivent -
accents-gate étendu aux `.md` d'`apps/**` et aux messages de commit (avertissement non
bloquant), cf. leçon `2026-07-31-toute-creation-herite-des-conventions`.

## Frontière (ne pas confondre)
- `sortie-utf8-gate` et `test_sortie_utf8.py` : protègent l'ÉMISSION d'un script de fond
  contre un glyphe sous cp1252 (préoccupation d'exécution). Ici, c'est la RÉDACTION du contenu.
- `[competence-privee]` : corrige des transcriptions audio vers texte (mots mal entendus).
  Ici, c'est une discipline d'écriture, sans règle des deux occurrences.

## Ce qui mord
Contenu commité : gate CI déterministe `engine/accents_gate.py` (lignes ajoutées des
fichiers `lessons/**`, `skills/**/*.md`, `docs/**`, `apps/**/*.md`, liste blanche curée sans
collision anglaise) ; les MESSAGES de commit de la PR passent la même liste en mode
AVERTISSEMENT non bloquant. Surfaces sans CI (Chat, UI live) : cette compétence, via les notes mémoire.
Limite du gate (sa docstring, `engine/accents_gate.py` l. 11-16 : il
`flague la forme SANS accent d'un mot quasi-toujours accentue, a partir d'une liste blanche CUREE`) :
il ne voit QUE les formes sans accent de sa liste blanche. Il ne voit ni un mot fautif hors liste, ni un
accent mal placé, ni le double encodage UTF-8 (un « é » réécrit en deux caractères, U+00C3 puis U+00A9) :
c'est par là que la section du 14/08/2026 ci-dessous a passé la CI en mojibake jusqu'au 07/12/2026.
Après une écriture par un canal douteux, compter U+00C3 dans le fichier
(`python -c "import sys;print(open(sys.argv[1],encoding='utf-8').read().count(chr(0xC3)))" <fichier>`) : 0 attendu.
Après création ou édition : `python3 engine/gen_skills.py --write` (sous Windows et Git Bash, où `python3`
manque : `python engine/gen_skills.py --write`) régénère le miroir
`delivered/francais-accentue/` (sinon `skills-parity` rouge).

<!-- greffe-la-restitution-post-hoc-fabrique-des-fautes-2026-08-14 -->

## [noeud] RESTITUTION POST-HOC DES ACCENTS FABRIQUE DES FAUTES

_Cas d'école du 14/08/2026, payé d'une réécriture complète d'un livrable client._

J'ai saisi trois jeux de copie de brochure **en ASCII**, par prudence de transport, avec
l'intention de restituer les accents ensuite par une table de remplacement. La table faisait
plus de quatre-vingts entrées et elle a produit, dans un texte destiné à un client :

- « la protection se `réglé` sur le profil » au lieu de « se règle »
- « MOBILITÉ `PRIVEE` » au lieu de « PRIVÉE »
- « TOUT EST DÉJÀ `PRET` » au lieu de « PRÊT »
- « des `equipes` agréées » resté sans accent

### Pourquoi c'est structurel et pas de la maladresse

Une table de remplacement travaille sur des CHAÎNES, la langue travaille sur des FORMES.
`regle` est à la fois « règle » et « réglé », `prive` est « privé » et « prive », et le même
radical change d'accent selon la fonction grammaticale. **Aucune table ne peut trancher sans
le sens.** Le taux d'erreur n'est pas réductible, il est inhérent.

Pire : les fautes produites sont **plausibles**. Un accent aigu à la place d'un grave ne
saute pas aux yeux dans une relecture rapide, et il traverse toutes les portes mécaniques.

### La règle, qui était déjà écrite

Le français se rédige **accentué à la source**, à la frappe, dans le fichier, dès la première
version. Ce n'est pas une passe de finition, c'est l'écriture elle-même. La compétence le
disait déjà ; ce qui manquait, c'est que **la voie ASCII-puis-restitution avait l'air d'une
prudence** alors qu'elle est le contraire.

### La sonde, et le vrai risque de transport

Si l'inquiétude est le transport, elle se traite au transport, jamais à la rédaction :
encodage déclaré, empreinte comparée des deux côtés, base64 si le canal est douteux. Et
quand un affichage rend du mojibake, c'est presque toujours **la console qui ment**, pas le
fichier : mesurer les points de code avant de conclure à une corruption.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « remets les accents », « n'oublie pas les accents », « français accentué » se reconnaissent tels quels ; « accentué » peut arriver en « accentuer » ou « accent tué ».
- **Pourquoi elle compte aussi à l'oral.** La réponse vocale est d'abord du TEXTE lu par la synthèse vocale : un mot strippé (`reponse`, `systeme`, `deja`) est mal prononcé ou épelé. La règle tient donc pour la voix comme pour l'écrit.
- **Ce que l'ouvrier reçoit.** Le brief confié à un ouvrier côté machine (`spawn-cli-autonome`) s'écrit accentué, et l'ouvrier hérite de la règle pour tout ce qu'il commite (corps, leçons, messages de commit) ; le contrôle des accents en intégration continue reste son filet.
- **Étape évidente non demandée.** Rétablir les accents d'un texte ne se demande jamais : on le fait à la source, jamais par table de remplacement après coup.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
