# Historique de skill-forge

Journal daté retiré du corps `SKILL.md`, mot pour mot, sans aucune retouche. Ce fichier ne porte aucune règle en vigueur : règles, cas d'école, déclencheurs et gardes restent dans le corps. À ouvrir pour retracer l'histoire de la compétence, jamais pour l'appliquer.

Chaque bloc est cité entre deux clôtures pour rester hors de la lecture active ; son texte est celui du corps au commit d'origine, octet pour octet. À sa place, le corps porte une ligne de renvoi qui nomme le bloc.

## Bloc 1 : Universalité et livraison de l'artefact installable (circuit retiré le 02/08/2026)

Déplacé le 07/12/2026, corps au commit bc7e8890, lignes 10 à 23.

````text
**Universalité (règle ferme).** Toute génération ou mise à jour d'une compétence, quel que soit le contexte, le déclencheur ou la conversation, passe par CE protocole : fichier `SKILL.md` présenté, étiquette de nom, adaptation à l'appareil, vérification à la session suivante. Aucune compétence n'est jamais livrée autrement, ni en bloc sans étiquette, ni en `.zip` par défaut.

## Livraison de l'artefact installable

Dès qu'un affûtage ou une création est **validé par l'utilisateur**, ne pas s'arrêter à la description : produire le fichier prêt à installer. À chaque livraison, fournir systématiquement :

1. **Le `SKILL.md` complet**, prêt à téléverser.
2. **Le nom de fichier exact à conserver** : pour une mise à jour, réutiliser le nom de la compétence existante à l'identique afin de l'écraser proprement (jamais de suffixe `-v2`). Pour une création, un nom neuf et descriptif.
3. **L'instruction d'installation** : où le déposer (Réglages > Capacités), et ce qu'il faut **écraser ou supprimer à la main** quand une fusion retire une compétence (l'écrasement ne désinstalle pas l'ancienne à la place de l'utilisateur).
4. **Le format de livraison qui fait apparaître le bouton.** Livrer chaque compétence comme un **fichier `SKILL.md` présenté directement** (via le mécanisme de fichiers / `present_files`), chacune rangée dans son propre dossier portant le nom de la compétence. C'est ce nom de fichier, et lui seul, qui fait apparaître le bouton « Enregistrer la compétence » avec confirmation avant écrasement : un fichier nommé autrement (ex. `skill-check.md`) est traité comme un simple fichier et le bouton devient « Télécharger » (vérifié). **Livraison de PLUSIEURS compétences à la fois (anti-piège, raté réel 16/06/26).** Deux fichiers ne peuvent pas s'appeler `SKILL.md` dans le même dossier de sortie ; la SEULE résolution est un **sous-dossier par compétence**, chacun contenant son `SKILL.md` (ex. `outputs/[competence-privee]/SKILL.md`, `outputs/[competence-privee]/SKILL.md`), présentés par des appels séparés. **JAMAIS** contourner la collision en renommant le fichier en `<nom>-SKILL.md` : le renommage retombe dans le cas ci-dessus (bouton « Télécharger »), donc non installable en un clic. Le porteur d'identité est le frontmatter `name`, **jamais** le nom de fichier, qui reste toujours littéralement `SKILL.md`. **Véhicule de livraison, compétences à poser sur le compte de l'humain (correction de l'humain, 24/06/26 ; SUPERSÈDE le seuil zip du 23/06).** Pour TOUTE compétence à installer sur le compte, quel que soit leur NOMBRE : présentation INDIVIDUELLE, chaque `SKILL.md` dans son sous-dossier, présenté de façon à faire apparaître le bouton « Enregistrer la compétence ». l'humain installe en cliquant compétence par compétence (clic-clic-clic), zéro extraction à la main. **JAMAIS de `.zip` pour poser des compétences sur le compte** : le zip ne déclenche que « Télécharger », fait perdre le bouton un-clic et force une extraction manuelle (insipide ; raté réel 23-24/06, la règle zip d'origine était une erreur pour ce cas précis). Le `.zip` est RÉSERVÉ à l'export / transfert vers un AUTRE compte ou l'essaim (cf. export-de-competences), où le bouton un-clic ne s'applique pas ; et au repli si le mécanisme de fichiers est indisponible (sinon, contenu en bloc copiable). **Dans tous les cas, sous-dossier par compétence et nommage littéral `SKILL.md` à l'identique.**
5. **Étiquette de nom, obligatoire à chaque livraison (même pour une seule compétence).** Le fichier devant rester nommé `SKILL.md`, la carte affiche « SKILL.md / Compétence », jamais le nom de la compétence. Pour que le nom soit lisible et **collé à sa carte**, présenter chaque compétence par un **appel de fichier séparé**, précédé immédiatement d'un **titre portant son nom exact** (qui est aussi le nom d'installation à conserver). Ne jamais empiler un lot de fichiers sans ces titres adjacents.

L'objectif : l'utilisateur repart toujours avec exactement ce qu'il doit installer, au format qui lui donne l'enregistrement en un clic, et rien à reconstituer lui-même.

````

## Bloc 2 : Détection d'appareil et livraison sur ordinateur (bouton aboli le 13/08/2026)

Déplacé le 07/12/2026, corps au commit bc7e8890, lignes 47 à 58.

````text
## Détection d'appareil (gravée le 12/06/26, consigne de l'humain)

Ne JAMAIS demander « desktop ou mobile ? ». **Détecter soi-même** par indices : messages longs et tapés, travail d'ingénierie ou de conception, manipulation de fichiers = profil PC probable ; transcriptions vocales, messages courts en rafale, contexte opérationnel terrain = profil téléphone probable. **Annoncer la détection brièvement, incrustée dans la réponse** au moment de livrer (ex. : « tu es sur PC à l'heure où je livre ; si tu me lis sur téléphone, dis-le et tout part en standby »), puis livrer selon le mode détecté. Si l'utilisateur corrige, basculer immédiatement dans l'autre mode, sans friction ni justification.

## Sur ordinateur

1. Présenter le ou les SKILL.md via le mécanisme de fichiers (bouton « Enregistrer la compétence »).
2. Demander explicitement de cliquer sur « Enregistrer la compétence » pour chaque fichier, et rappeler ce qu'il faut écraser ou supprimer à la main le cas échéant.
3. **À la conversation suivante (priorité haute, quel que soit le prompt) :** vérifier que la ou les compétences ont bien été installées, le confirmer et remercier. Important : une installation n'est PAS visible en cours de conversation, les compétences n'étant montées qu'au démarrage d'une session ; la vérification se fait donc à la session d'après.
   - **La vérif est un SELF-CHECK, pas une question.** À la session suivante, vérifier SOI-MÊME : `available_skills` pour la **présence** d'une création, `view` du `SKILL.md` pour le **contenu** d'une mise à jour (chercher l'ancre du delta). Ne pas redemander à l'utilisateur ce qu'on peut constater seul.
   - **Ne demander confirmation QUE pour une livraison de la conversation EN COURS** : pas encore montée, donc invisible au self-check jusqu'à la session d'après. Là seulement, demander confirmation.

````

## Bloc 3 : Sur mobile et en standby (standby aboli le 13/08/2026)

Déplacé le 07/12/2026, corps au commit bc7e8890, lignes 72 à 79.

````text
## Sur mobile et en standby

1. Ne pas tenter de stocker le SKILL.md entier en mémoire : une entrée mémoire est plafonnée (~500 caractères), un SKILL.md est bien plus lourd. Stocker à la place un **manifeste compact** (nom de la compétence, objet en une ligne, statut : à créer / à mettre à jour) plus les **deltas** (les seules paires ou modifications non encore installées), avec la **ligne opérante exacte** de chaque delta, jamais un renvoi flou (une régénération à partir d'un delta vague dérive en paraphrase).
2. **Régénérer le SKILL.md complet à la demande**, en fusionnant la dernière version installée (lue dans la session si la compétence est montée) avec les deltas en mémoire ; au besoin, compléter par la recherche des conversations passées pour retrouver le contexte d'origine.
3. **Plus aucun declencheur de recuperation (ordre du 13/08/2026).** Le standby ne se reclame plus : des qu'un delta existe, il part au canon, il est pousse sur `main`, et le plugin est republie dans le meme elan. Une competence qui attend une phrase de l'utilisateur pour etre livree est une competence NON LIVREE.

Règle de cohérence du manifeste : à chaque session où une compétence concernée est montée, sa version installée fait foi ; les deltas mémoire ne couvrent que le trou « modifié mais pas encore installé », pour ne jamais réinstaller dans le vide.

````


## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
