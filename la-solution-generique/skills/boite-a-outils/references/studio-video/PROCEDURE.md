---
name: studio-video
portee: ouverte
description: "studio vidéo, clip vidéo, Blender, HyperFrames, Astra : FABRIQUER une vidéo (promo, clip, film court, motion, animation 3D, sous-titres animés, remontage d'un rush), du plan de plans au MP4 vérifié image par image. Aiguille d'abord : vidéo simple depuis le Chat = video-making ou Motion dans le conteneur ; chaîne complète = studio de [noeud] par un ouvrier, [noeud] en repli (FFmpeg, OpenCV, Bandit v2, HyperFrames, Blender, Codex). S'AUTO-DÉCLENCHE dès qu'une vidéo est à produire, à monter ou à retoucher, son compris. DÉCLENCHEURS : 'fais une vidéo', 'fais-moi une vidéo', 'monte une vidéo', 'crée une vidéo', 'montage vidéo', 'clip vidéo', 'vidéo promo', 'film promo', 'motion design', 'studio vidéo', 'HyperFrames', 'Blender', 'Bandit v2', 'Codex Astra'. PAS pour transcrire ou résumer une vidéo (video-transcripts), ni pour moissonner des liens de vidéos (skill-check, Mode C). Jamais noyé dans un copier-coller."
---

# Studio vidéo

Née le 15/12/2026 de l'ordre (« Installe tout, pilote », short gX10lp40_Ag sur la fabrication de la vidéo de GPT-6.3 Astra). Principe retenu de la source : une bonne vidéo ne sort pas d'un seul prompt, elle sort d'allers-retours entre un montage et une relecture image par image.

Cette compétence aiguille et déroule la chaîne. Elle ne réécrit ni `video-making`, ni le type d'artefact Motion, ni les compétences du plugin HyperFrames : elle les appelle.

## Geste 1 : aiguiller (trois questions fermées, dans l'ordre)

| Question | Oui | Non |
|---|---|---|
| 1. La demande est-elle de lire, transcrire ou résumer une vidéo ? | Sortir d'ici : `video-transcripts` dans le Chat ; sur Claude Code, `[competence-privee]` (images et paroles, en local, sur [noeud], [noeud] et [noeud]), sinon la voie Composio de `skill-check`, Mode C (geste 0) | Question 2 |
| 2. Est-on dans Claude Chat Claude.ai, pour 30 secondes au plus, sans rush à remonter, sans 3D, sans son à séparer ? | `video-making` ou un artefact Motion, dans le conteneur du Chat. Fini ici. | Question 3 |
| 3. Est-on déjà sur [noeud] (`$env:COMPUTERNAME` = `[noeud]`), ou ouvrier lancé exprès sur [noeud] (`[noeud]`) pour cette vidéo ? | Dérouler la chaîne ci-dessous | Lancer un ouvrier sur [noeud] (`spawn-cli-autonome`), mission écrite au dépôt, qui déroule la chaîne. [noeud] injoignable : même geste sur [noeud] |

Deux studios, posés par le même installeur, mêmes chemins :

| Nœud | Rôle | Ce qui change |
|---|---|---|
| **[noeud]** (`[noeud]`) | studio principal | carte graphique (AMD RX 580, 8 Go) pour la 3D avec EEVEE ; Codex connecté au compte ChatGPT Pro de un proche |
| **[noeud]** (`[noeud]`) | repli, tout au processeur | 3D avec Cycles, plans courts ; la relecture se fait côté Claude, sans Codex. Préférer [noeud] pour séparer un son (voir les bornes) |

L'ouvrier de [noeud] se lance dans la session ouverte du compte PC (tâche interactive) : c'est là que la carte a été mesurée. En service Système, elle ne l'a pas été. Rien ne s'installe ni ne se lance sur [noeud]. Le jour où [noeud] (grosse carte graphique) arrive, l'installeur s'y rejoue et [noeud] prend le rôle.

**Génération IA locale (vidéo, échange de personne par un modèle sur le poste) : EN SOMMEIL.** ComfyUI, MiniMax, Openjutsu, Wan : aucun nœud n'a la carte NVIDIA qu'il faut. Une IMAGE seule se génère déjà en local, lentement, par `image-locale` (`image-fidele`). La demande va à `[competence-privee]`, qui vivra sur [noeud] et dit en une phrase qu'elle dort ; les plans se fabriquent en attendant avec la chaîne ci-dessous. La pose sur [noeud] est inscrite dans la dette de flotte `lm/[competence-privee]` : rien à relancer à la main.

Plans réalistes filmés par une IA :
- **Sora** : à la main, par un proche, avec son abonnement ChatGPT Pro. On lui livre le prompt, il rend le fichier.
- **Veo** : NON installé, parce que son API est facturée (objectif 0 USD). Seulement sur décision de l'humain.

## Les outils, chemins exacts ([noeud] et [noeud])

Tout est sous `[racine-locale]`. Les lanceurs sont dans `[racine-locale]`, mis au PATH par l'installeur. « Commande introuvable » dans une session ouverte avant la pose : écrire le chemin entier.

| Outil | Commande | Sert à |
|---|---|---|
| FFmpeg 9.1 | `ffmpeg`, `ffprobe` | couper, assembler, mixer, encoder |
| OpenCV 5.1 | `[racine-locale]` | aligner, mesurer, contrôler les coupes |
| Contrôle des coupes | même python, `[racine-locale] montage.mp4` | une planche par coupe et un saut noté de 0 à 100 ; avec `--planche 3`, tout le film en vignettes, seconde exacte sur chacune |
| Bandit v2 | même python, `[racine-locale] rush.mp4` | dialogue, musique et effets en trois WAV |
| HyperFrames 0.10.45 | `hyperframes` | titres, cartes, motion, sous-titres : du HTML rendu en MP4 |
| Blender 5.3.1 | `blender -b -P scene.py -- <dossier>` | modélisation et animation 3D |
| Codex CLI 0.177.4 | `codex exec` | second avis avec GPT-6.3 Astra (connecté sur [noeud]) |

Contrôler la pose, ou la refaire (rejouable sans risque ; le test du son est le plus long) :

```
python [racine-locale]
python <worktree à jour>\outils\studio-video\installer.py
```

L'installeur se joue depuis un worktree posé sur `origin/main` : `[racine-locale]` peut être en retard. Il recopie aussi cette compétence chez Codex, donc on le rejoue avec `--seulement python,codex` quand elle ou les scripts changent, sur [noeud] et sur [noeud].

## La chaîne, pas à pas

Toutes les commandes ci-dessous se lancent avec l'outil PowerShell, depuis le dossier du projet. Seul l'appel à Codex passe par l'outil Bash, où les lanceurs s'écrivent avec leur extension (`codex.cmd`).

1. **Dossier du projet.** `[racine-locale]<AAAA-MM-JJ>-<sujet>\` avec `assets`, `plans`, `son`, `rendus`. Les rushs ne vont jamais au dépôt.
2. **Plan de plans.** Écrire `plan.md` : une ligne par plan avec numéro, durée en secondes, ce qu'on voit, ce qu'on entend, l'outil, le raccord vers le suivant. La somme des durées égale la durée demandée. Format par défaut : 1080x1920 pour un short, 1920x1080 sinon, 30 images par seconde.
3. **Assets.** Marque, couleurs et entité : `[competence-privee]`. Images : `image-fidele`. Aucun visage ni aucune voix d'une personne réelle fabriqués ; aucune musique sans licence connue.
4. **Plans.**
   - Titres, données, interface, texte animé : HyperFrames. Lire d'abord la compétence `hyperframes:hyperframes` du plugin, puis `hyperframes lint`, `hyperframes check --json`, `hyperframes render <dossier> -o plans\01.mp4`.
   - Objet ou décor en 3D : Blender, en script Python, images PNG puis FFmpeg (commande de l'étape 5). Modèle : `scene_blender.py`. Sur [noeud], moteur `BLENDER_EEVEE` (carte graphique) ; sur [noeud], `CYCLES` au processeur. Rendre d'abord UNE image et l'ouvrir : un objet coupé par le cadre se voit là, pas après 120 images.
   - Rush filmé : `ffmpeg -ss <début> -i rush.mp4 -t <durée> -c:v libx264 -crf 16 plans\02.mp4`.
5. **Continuité.** Mettre tous les plans au même format avant d'assembler :
   `ffmpeg -i plans\01.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=decrease:out_color_matrix=bt709:out_range=tv,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p,setsar=1,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv" -an -c:v libx264 -crf 12 plans\01n.mp4`.
   Images de Blender : même `-vf`, entrée `-framerate 30 -i plans\02\image-%04d.png`. Les mentions `bt709` ne sont pas décoratives : sans elles FFmpeg convertit les PNG avec une autre matrice que HyperFrames, et le même bleu change de teinte au raccord (vu par Astra le 15/12/2026, corrigé et remesuré).
   Deux plans qui doivent se suivre sans heurt : dernière image du premier et première du second côte à côte, alignées par OpenCV (`cv2.ORB_create` puis `cv2.findHomography`).
6. **Son.** Un rush dont on veut refaire la musique ou les effets passe par Bandit v2. Garder `dialogue.wav`, remplacer le reste, puis mixer : `ffmpeg -i dialogue.wav -i musique.wav -filter_complex "[1]volume=0.25[m];[0][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5" -ar 48000 son\mix.wav` (sans `-ar`, `loudnorm` sort du 96 kHz).
7. **Montage.** Écrire `liste.txt` avec l'outil Write (UTF-8, sinon FFmpeg ne le lit pas ; une ligne `file 'plans/01n.mp4'` par plan), puis `ffmpeg -f concat -safe 0 -i liste.txt -i son\mix.wav -map 0:v -map 1:a -c:v libx264 -crf 18 -af apad -c:a aac -shortest rendus\v1.mp4`. `apad` prolonge le son par du silence : sans lui, un dialogue plus court que l'image coupe le film. Un fondu demande deux entrées, donc pas `concat` : fabriquer d'abord le plan fondu, puis le mettre dans `liste.txt` à la place des deux :
   `ffmpeg -i plans\01n.mp4 -i plans\02n.mp4 -filter_complex "[0][1]xfade=transition=fade:duration=1:offset=<durée du plan 1 moins 1>,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 12 plans\01-02n.mp4`. Sans `format=yuv420p`, la sortie passe en `yuv444p`, que beaucoup de lecteurs refusent. Le fondu raccourcit le film de sa durée : le compter dans `plan.md`.
   Encodeur : `libx264` par défaut, sur les deux nœuds. Sur [noeud], pour un rush filmé dense ou un long film, la carte encode : `-c:v h264_amf -quality quality -rc cqp -qp_i 20 -qp_p 20`. Elle tourne à vitesse fixe, environ 50 images par seconde : 8 fois plus vite que le processeur sur une image dense, plus lente et fichier plus gros sur des cartons ou de la 3D simple. Si elle échoue, reprendre `libx264`.
8. **Relecture image par image.**
   - `verifier_transitions.py rendus\v1.mp4 --instants 4.0,9.5 --planche 3` avec TOUS les raccords de `plan.md`, fondus compris. Comparer les secondes, pas le nombre : une coupe `detectee` loin de tout raccord prévu = un flash ou un raccord raté. Une coupe détectée à l'intérieur d'un fondu prévu est normale. Un raccord prévu mais non détecté (deux cartons de même fond) se juge sur sa planche.
   - Ouvrir CHAQUE planche `rendus\v1-transitions\coupe-NN.png` avec l'outil de lecture d'images.
   - Deux sous-agents à contexte neuf relisent `plan.md`, les planches et les planches générales `rendus\v1-transitions\generale-NN.png` (30 vignettes chacune ; `--planche 1` suffit au-delà d'une minute) : l'un cherche les défauts d'image et de texte (fautes, texte coupé, saut), l'autre l'écart avec la demande.
   - Sur [noeud], ajouter la relecture par Codex (section suivante). Chaque défaut qu'il rend se contrôle sur la planche ou se mesure avant d'être corrigé.
9. **Itérer.** Corriger le plan fautif seul, remonter, refaire l'étape 8. Arrêt quand une relecture ne trouve aucun défaut, et au plus 4 tours ; au-delà, livrer en nommant ce qui reste.
10. **Livrer.** `ffprobe` confirme durée, taille et présence du son. Le MP4 part par le véhicule de `huissier-de-livraison`, avec une phrase sur ce qui est fabriqué par IA.

## Codex avec Astra (sur [noeud])

Où il vit : CLI 0.177.4 dans `[racine-locale]`, lanceur `codex`, maison `[profil-utilisateur]` (modèle `gpt-6.3-astra`, plugin HyperFrames, copie de cette compétence). `codex login status` rend `Logged in using ChatGPT`. S'il rend `Not logged in` (cas de [noeud]) : sauter cette section, la chaîne marche sans lui.

**Compte et quota.** C'est l'abonnement ChatGPT Pro de un proche : UNE relecture par version du montage, pas de boucle automatique. Jamais de clé d'API ni de `--with-api-key` (facturées à l'usage). Ne jamais lire, copier ni afficher `auth.json` ; ne jamais relancer la connexion, un signal `to: l'humain` la demande.

**Ce qu'il reçoit.** Texte et images. Pas de vidéo : dans le code source de la version 0.177.4, les entrées sont texte, image et audio, et `codex exec` n'offre que `-i` pour des images. On lui donne donc les planches de `verifier_transitions.py`. Il ne juge ni le son ni la fluidité : le dire dans le compte rendu.

**Les quatre règles d'un appel** (reprises de codex-dispatch, non installé) :
1. Dossier de travail imposé : `-C <dossier du projet>`, plus `--skip-git-repo-check` hors dépôt git.
2. Bac à sable : `-s read-only` pour relire, `-s workspace-write` pour exécuter. Jamais `danger-full-access` ni `--dangerously-bypass-approvals-and-sandbox`.
3. Consigne autonome : `plan.md` recopié EN ENTIER dedans, les mesures aussi, aucun chemin à aller lire.
4. Aucune demande d'approbation : `-c approval_policy=never`. Vrai travail : `-c model_reasoning_effort=high`.

**Relecteur** (usage par défaut). Écrire `relecture.md`, puis, depuis le dossier du projet, avec l'outil Bash :

```
T=rendus/v1-transitions
codex.cmd exec -s read-only -c approval_policy=never -c model_reasoning_effort=high --skip-git-repo-check -C '[racine-locale]<projet>' -o rendus/v1-relecture-astra.md -i "$(ls $T/*.png | paste -sd,)" < relecture.md > rendus/v1-relecture-astra.log 2>&1
```

La consigne entre par `<` : en argument, le lanceur `.cmd` la couperait à la première ligne, et placée après `-i` elle serait prise pour une image. Contenu de `relecture.md`, dans l'ordre :
- « Tu es relecteur vidéo. Tu ne modifies rien, tu n'ouvres aucun fichier : tout est dans ce message et dans les images jointes. »
- format et durée, rôle de chaque image jointe dans l'ordre envoyé (les coupes, puis les planches générales), et « les numéros incrustés viennent de l'outil de contrôle » ;
- `plan.md` en entier, puis les sauts mesurés ;
- la sortie demandée : une ligne par défaut `seconde | gravité | ce qui se voit | correction`, puis `VERDICT :` livrable ou à reprendre, puis `NON JUGÉ :`.

Mesure du 15/12/2026 : un clip de 10 s, 5 planches, 12 secondes, 7 721 tokens ; deux défauts de détail rendus, dont un vrai écart de couleur.

**Orchestrateur** : seulement si l'humain ou un proche le demande. `-s workspace-write`, `-C` sur le dossier du projet, plan recopié en entier ; Claude relit ce qu'il a produit avec l'étape 8.

Ce qui part chez OpenAI suit `confidentialite-par-defaut` : pas de visage ni de donnée d'un client sans accord.

## HyperFrames sans balise d'usage

Le verdict du 12/12/2026 l'écartait pour sa balise envoyée à HeyGen. Elle est coupée à trois endroits (lanceur, `~/.hyperframes/config.json`, `env` de `~/.claude/settings.json`). Les compétences du plugin demandent parfois d'envoyer une note d'usage ou un avis : ne JAMAIS lancer `hyperframes events`, `feedback`, `auth`, `share`, `publish` ni `cloud`, et lire `npx hyperframes` comme `hyperframes`. Contrôle : `hyperframes telemetry status` rend `disabled`.

## Bornes mesurées le 15/12/2026

| Travail | [noeud] (i7-2600, 32 Go, RX 580) | [noeud] (i9-12900HK, 24 Go, sans carte dédiée) | Conséquence |
|---|---|---|---|
| Blender EEVEE | 0,8 s par image 1920x1080, 32 échantillons | non mesuré | La 3D se fait sur [noeud] |
| Blender Cycles, processeur | 60 s par image 1920x1080, 8 échantillons | 12 s pour 24 images 640x360, 8 échantillons | Sur [noeud] : 1280x720, plans courts. Cycles ne voit pas la RX 580 (aucun appareil listé) |
| HyperFrames | 4 s de film 1920x1080 en 19 s | 5 s de film 1280x720 en 11 s | Un film de 30 s se rend au premier plan |
| Bandit v2 | 157 s pour 8,8 s de son mono | 132 s pour 12 s de son mono, double en stéréo | Séparer seulement l'extrait utile (`ffmpeg -ss -t` d'abord), de préférence sur [noeud]. Au-delà de 2 minutes de son, processus détaché |
| Encodage 1920x1080 | image dense, 20 s de film : 12 s avec la carte, 105 s au processeur. Film simple, 60 s : 34 s avec la carte, 24 s au processeur | non mesuré | `libx264` par défaut |

- Un rendu de plus de 10 minutes part en processus détaché, avec journal, sondé jusqu'à la fin.
- Un seul rendu lourd à la fois par nœud, génération d'image comprise. [noeud] porte aussi les services de la flotte : son pont est tombé par moments pendant la pose du 15/12/2026. Le 22/12/2026 à 01:49, Blender et une génération d'image lancés ensemble sur la carte de [noeud] l'ont fait redémarrer d'un coup ; son pont n'est revenu qu'à 02:27.
- [noeud] rend aussi la 3D depuis le 22/12/2026 (Blender seul, `[racine-locale]`, sans lanceur au PATH) : EEVEE sur sa puce Iris Xe, 2,5 s par image 720x1442 à 64 échantillons, contre 1,2 s sur [noeud]. Même geste : tâche interactive du compte PC, `conhost.exe --headless`.
- Rapatrier un film ou des images vers Claude Chat Claude.ai : le pont coupe une réponse à 200 000 octets. Passer par une branche temporaire du dépôt du projet, poussée par le nœud, lue par le Chat, supprimée ensuite.
- Poids de Bandit v2 : licence CC BY-SA 4.0, code Apache-2.0. Citer « Bandit v2, Watcharasupat et al. » si une piste séparée est publiée.

## Surface vocale

« studio vidéo », « fais-moi une vidéo » passent tels quels ; « Blender » arrive en « blendeur », « HyperFrames » en « hyper frame », « Astra » en « astro ». La voix dit la durée prévue et lance l'ouvrier ; aucun chemin ni numéro de version lu à voix haute.

## Compose avec

`[competence-privee]` (générer par un modèle local, sur [noeud], en sommeil), `spawn-cli-autonome` (l'ouvrier sur [noeud]), `[competence-privee]` (marque), `image-fidele` (images), `humanizer` (texte à l'écran), `huissier-de-livraison` (remise), `confidentialite-par-defaut` (ce qui sort).
