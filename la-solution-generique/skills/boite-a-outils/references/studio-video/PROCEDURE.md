---
name: studio-video
portee: ouverte
description: "studio vidéo, clip vidéo, Blender, HyperFrames, Astra : FABRIQUER une vidéo (promo, clip, film court, motion, animation 3D, sous-titres animés, remontage d'un rush), du plan de plans au MP4 vérifié image par image. Aiguille d'abord : vidéo simple depuis le Chat = video-making ou Motion dans le conteneur ; chaîne complète = studio de [noeud] par un ouvrier (FFmpeg, OpenCV, Bandit v2, HyperFrames, Blender, Codex). S'AUTO-DÉCLENCHE dès qu'une vidéo est à produire, à monter ou à retoucher, son compris. DÉCLENCHEURS : 'fais une vidéo', 'fais-moi une vidéo', 'monte une vidéo', 'crée une vidéo', 'montage vidéo', 'clip vidéo', 'vidéo promo', 'film promo', 'motion design', 'studio vidéo', 'HyperFrames', 'Blender', 'Bandit v2', 'Codex Astra'. PAS pour transcrire ou résumer une vidéo (video-transcripts), ni pour moissonner des liens de vidéos (find-skills). Jamais noyé dans un copier-coller."
---

# Studio vidéo

Née le 15/12/2026 de l'ordre (« Installe tout, pilote », short gX10lp40_Ag sur la fabrication de la vidéo de GPT-6.3 Astra). Principe retenu de la source : une bonne vidéo ne sort pas d'un seul prompt, elle sort d'allers-retours entre un montage et une relecture image par image.

Cette compétence aiguille et déroule la chaîne. Elle ne réécrit ni `video-making`, ni le type d'artefact Motion, ni les compétences du plugin HyperFrames : elle les appelle.

## Geste 1 : aiguiller (trois questions fermées, dans l'ordre)

| Question | Oui | Non |
|---|---|---|
| 1. La demande est-elle de lire, transcrire ou résumer une vidéo ? | Sortir d'ici : `video-transcripts` dans le Chat ; sur Claude Code, la voie Composio de `find-skills` (geste 0) | Question 2 |
| 2. Est-on dans Claude Chat Claude.ai, pour 30 secondes au plus, sans rush à remonter, sans 3D, sans son à séparer ? | `video-making` ou un artefact Motion, dans le conteneur du Chat. Fini ici. | Question 3 |
| 3. Est-on déjà sur [noeud] (`$env:COMPUTERNAME` = `[noeud]`) ? | Dérouler la chaîne ci-dessous | Lancer un ouvrier sur [noeud] (`spawn-cli-autonome`), mission écrite au dépôt, qui déroule la chaîne |

Le studio n'existe que sur [noeud]. Rien ne s'installe ni ne se lance sur [noeud]. Le jour où [noeud] (grosse carte graphique) arrive, l'installeur s'y rejoue et [noeud] prend le rôle.

Plans réalistes filmés par une IA :
- **Sora** : à la main, par un proche, avec son abonnement ChatGPT Pro. On lui livre le prompt, il rend le fichier.
- **Veo** : NON installé, parce que son API est facturée (objectif 0 USD). Seulement sur décision de l'humain.

## Les outils, chemins exacts ([noeud])

Tout est sous `[racine-locale]`. Les lanceurs sont dans `[racine-locale]`, déjà dans le PATH.

| Outil | Commande | Sert à |
|---|---|---|
| FFmpeg 9.1 | `ffmpeg`, `ffprobe` | couper, assembler, mixer, encoder |
| OpenCV 5.1 | `[racine-locale]` | aligner, mesurer, contrôler les coupes |
| Contrôle des coupes | même python, `[racine-locale] montage.mp4` | une planche par coupe et un saut noté de 0 à 100 |
| Bandit v2 | même python, `[racine-locale] rush.mp4` | dialogue, musique et effets en trois WAV |
| HyperFrames 0.10.45 | `hyperframes` | titres, cartes, motion, sous-titres : du HTML rendu en MP4 |
| Blender 5.3.1 | `blender -b -P scene.py -- <dossier>` | modélisation et animation 3D |
| Codex CLI 0.177.4 | `codex exec` | second avis avec GPT-6.3 Astra, une fois un proche connecté |

Contrôler la pose, ou la refaire (rejouable sans risque, environ 5 minutes avec le test du son) :

```
python [racine-locale]
python <worktree à jour>\outils\studio-video\installer.py
```

L'installeur se joue depuis un worktree posé sur `origin/main` : `[racine-locale]` peut être en retard. Il recopie aussi cette compétence chez Codex, donc on le rejoue avec `--seulement codex` quand elle change.

## La chaîne, pas à pas

1. **Dossier du projet.** `[racine-locale]<AAAA-MM-JJ>-<sujet>\` avec `assets`, `plans`, `son`, `rendus`. Les rushs ne vont jamais au dépôt.
2. **Plan de plans.** Écrire `plan.md` : une ligne par plan avec numéro, durée en secondes, ce qu'on voit, ce qu'on entend, l'outil, le raccord vers le suivant. La somme des durées égale la durée demandée. Format par défaut : 1080x1920 pour un short, 1920x1080 sinon, 30 images par seconde.
3. **Assets.** Marque, couleurs et entité : `[competence-privee]`. Images : `image-fidele`. Aucun visage ni aucune voix d'une personne réelle fabriqués ; aucune musique sans licence connue.
4. **Plans.**
   - Titres, données, interface, texte animé : HyperFrames. Lire d'abord la compétence `hyperframes:hyperframes` du plugin, puis `hyperframes lint`, `hyperframes check --json`, `hyperframes render <dossier> -o plans\01.mp4`.
   - Objet ou décor en 3D : Blender, en script Python, images PNG puis FFmpeg. Modèle : `scene_blender.py`.
   - Rush filmé : `ffmpeg -ss <début> -i rush.mp4 -t <durée> -c:v libx264 -crf 16 plans\02.mp4`.
5. **Continuité.** Mettre tous les plans au même format avant d'assembler :
   `ffmpeg -i plans\01.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p,setsar=1" -an plans\01n.mp4`.
   Deux plans qui doivent se suivre sans heurt : dernière image du premier et première du second côte à côte, alignées par OpenCV (`cv2.ORB_create` puis `cv2.findHomography`).
6. **Son.** Un rush dont on veut refaire la musique ou les effets passe par Bandit v2. Garder `dialogue.wav`, remplacer le reste, puis mixer : `ffmpeg -i dialogue.wav -i musique.wav -filter_complex "[1]volume=0.25[m];[0][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5" -ar 48000 son\mix.wav` (sans `-ar`, `loudnorm` sort du 96 kHz).
7. **Montage.** Écrire `liste.txt` (une ligne `file 'plans/01n.mp4'` par plan), puis `ffmpeg -f concat -safe 0 -i liste.txt -i son\mix.wav -map 0:v -map 1:a -c:v libx264 -crf 18 -af apad -c:a aac -shortest rendus\v1.mp4`. `apad` prolonge le son par du silence : sans lui, un dialogue plus court que l'image coupe le film. Fondu entre deux plans : filtre `xfade`.
8. **Relecture image par image.**
   - `verifier_transitions.py rendus\v1.mp4 --instants 4.0,9.5` avec TOUS les raccords de `plan.md`, fondus compris. Comparer les secondes, pas le nombre : une coupe `detectee` loin de tout raccord prévu = un flash ou un raccord raté. Une coupe détectée à l'intérieur d'un fondu prévu est normale. Un raccord prévu mais non détecté (deux cartons de même fond) se juge sur sa planche.
   - Ouvrir CHAQUE planche `rendus\v1-transitions\coupe-NN.png` avec l'outil de lecture d'images.
   - Deux sous-agents à contexte neuf relisent `plan.md`, les planches et les planches générales, une image par seconde (`ffmpeg -i rendus\v1.mp4 -vf "fps=1,scale=320:-1,tile=6x5" rendus\planche-%02d.png`, une planche par tranche de 30 s) : l'un cherche les défauts d'image et de texte (fautes, texte coupé, saut), l'autre l'écart avec la demande.
9. **Itérer.** Corriger le plan fautif seul, remonter, refaire l'étape 8. Arrêt quand une relecture ne trouve aucun défaut, et au plus 4 tours ; au-delà, livrer en nommant ce qui reste.
10. **Livrer.** `ffprobe` confirme durée, taille et présence du son. Le MP4 part par le véhicule de `huissier-de-livraison`, avec une phrase sur ce qui est fabriqué par IA.

## Codex avec GPT-6.3 Astra

État : `codex login status`. Tant qu'il rend `Not logged in`, sauter cette section, la chaîne marche sans lui.

- **Connexion** : geste de un proche seul, avec son compte ChatGPT Pro. Sur [noeud], `codex login --device-auth` affiche une adresse et un code que un proche valide sur son propre téléphone. Jamais `--with-api-key` : une clé d'API est facturée à l'usage.
- **Relecteur** (usage par défaut, lecture seule) :
  `codex exec -s read-only --skip-git-repo-check -C <dossier du projet> "Relis ces raccords et plan.md. Liste les défauts avec leur seconde, rien d'autre." -i <dossier du projet>\rendus\v1-transitions\coupe-01.png,<…>\coupe-02.png`
  La consigne vient AVANT `-i` : placée après, elle est prise pour une image.
- **Vidéo entière** : le modèle lit la vidéo nativement, mais `codex exec` 0.177.4 n'a d'option d'entrée que pour les images (`-i`). Les planches sont donc la voie sûre ; l'envoi d'un MP4 se vérifie au premier usage connecté, il ne se promet pas.
- **Orchestrateur** : seulement si l'humain ou un proche le demande. Codex porte le plugin HyperFrames et cette compétence.
- Ce qui part chez OpenAI suit `confidentialite-par-defaut` : pas de visage ni de donnée d'un client sans accord.

## HyperFrames sans balise d'usage

Le verdict du 12/12/2026 l'écartait pour sa balise envoyée à HeyGen. Elle est coupée à trois endroits (lanceur, `~/.hyperframes/config.json`, `env` de `~/.claude/settings.json`). Les compétences du plugin demandent parfois d'envoyer une note d'usage ou un avis : ne JAMAIS lancer `hyperframes events`, `feedback`, `auth`, `share`, `publish` ni `cloud`, et lire `npx hyperframes` comme `hyperframes`. Contrôle : `hyperframes telemetry status` rend `disabled`.

## Bornes mesurées sur [noeud] (processeur i9-12900HK, 24 Go, pas de carte graphique dédiée)

| Travail | Mesure du 15/12/2026 | Conséquence |
|---|---|---|
| Bandit v2 | 132 s de calcul pour 12 s de son mono, double en stéréo (voix rendue 12,5 dB plus propre que dans le mixage) | Ne séparer que l'extrait utile (`ffmpeg -ss -t` d'abord). Au-delà de 2 minutes de son, processus détaché et journalisé |
| HyperFrames | 11 s pour 5 s de film en 1280x720, 30 images par seconde | Un film de 30 s se rend au premier plan |
| Blender Cycles | 12 s pour 24 images en 640x360, 8 échantillons | Rester en 1280x720, peu d'échantillons, ou plans courts. Un vrai film 3D attend [noeud] |

- Un rendu de plus de 10 minutes part en processus détaché, avec journal, sondé jusqu'à la fin.
- Un seul rendu lourd à la fois sur [noeud] : elle porte aussi les services de la flotte.
- Poids de Bandit v2 : licence CC BY-SA 4.0, code Apache-2.0. Citer « Bandit v2, Watcharasupat et al. » si une piste séparée est publiée.

## Surface vocale

« studio vidéo », « fais-moi une vidéo » passent tels quels ; « Blender » arrive en « blendeur », « HyperFrames » en « hyper frame », « Astra » en « astro ». La voix dit la durée prévue et lance l'ouvrier ; aucun chemin ni numéro de version lu à voix haute.

## Compose avec

`spawn-cli-autonome` (l'ouvrier sur [noeud]), `[competence-privee]` (marque), `image-fidele` (images), `humanizer` (texte à l'écran), `huissier-de-livraison` (remise), `confidentialite-par-defaut` (ce qui sort).
