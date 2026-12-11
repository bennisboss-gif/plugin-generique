# Historique de llm-council

Lignes retirées du corps `SKILL.md`, mot pour mot, sans aucune retouche. Ce fichier ne porte aucune règle en vigueur : règles, cas d'école, déclencheurs et gardes restent dans le corps. À ouvrir pour retracer l'histoire de la compétence, jamais pour l'appliquer.

Chaque bloc est cité entre deux clôtures pour rester hors de la lecture active ; son texte est celui du corps au commit d'origine, octet pour octet. À sa place, le corps porte la ligne corrigée.

## Bloc 1 : noms d'application réécrits (07/12/2026)

Déplacé le 07/12/2026, corps au commit acb4e7045, ligne 78 (section « Machinerie native, et l'essaim en renfort », paragraphe « Chantier retrouvé »). Raison : cette ligne, écrite le 06/09/2026, après le 10/08/2026, nommait l'application « Chat claude.ai » ; le nom officiel est « Claude Chat Claude.ai » (CLAUDE.md du dépôt, section « Nommage officiel des applications », ordre du 10/08/2026 ; constat A de l'audit du lot 2, llm-council l. 76 au commit 9d64fa3). Seul le nom a changé.

````text
l. 78 : **Chantier retrouvé (archive relue le 06/09/2026, confiance haute).** Council #1 « sur la persona du council », Chat claude.ai « l'humain reprend le chef d'orchestre », clé `[cle-archive]` : verdict du président le 16/06/2026 à 23:30Z, « la machinerie est le vrai gisement de valeur et la version disque a régressé : à restaurer partout, quelle que soit la persona » ; ordre à 23:55Z, « oui restaurer la machinerie partout et au passage l'améliorer là où tu l'estimes nécessaire, go hein pilote ça ». Nommé « retour à l'ancienne machinerie » par l'humain le 17/06/2026 (eed590bc) ; rappel du 25/06/2026 (69b79d5e) : « L'essaim ne doit jamais diluer ou sous-évaluer la nécessité d'un council, CT boosté et CRV » ; gravé le 26/06/2026 (ef053593) en tête du CRV et dans la section CT boosté ci-dessus. L'ancienne machinerie = les 4 temps + le 10ème homme, joués à l'intérieur de Claude ; l'essaim n'existait pas encore (né le 24/06/2026).
````

## Lignes réécrites en place (07/12/2026, corrections du lot 2 et relecture adverse)

Texte d'origine mot pour mot de chaque ligne que les corrections ont réécrite sans la garder dans le corps (accents remis, nom ou chiffre corrigé, renvoi réparé, jeton posé sur une ligne reformulée). Le commit nommé avant chaque bloc est celui qui a réécrit la ligne ; « relecture » = commit de la relecture adverse du 07/12/2026.

Commit `31a144226` :

```text
> Détail sorti de la description le 07/12/2026 pour faire place aux déclencheurs (méthode skill-forge, chantier audit-ecosysteme-competences), recopié mot pour mot : Banc fixe de 5 archétypes de pensée (Outsider toujours présent)
> Déplacé de la description le 03/12/2026 (déclencheurs en tête de description, plafond de 1024 octets UTF-8, sonde `python engine/sonde_description_octets.py --seulement llm-council`) : « `(anonymisé)` »
Machinerie native = mode NOMINAL de plein grade ; essaim = amplificateur best-effort par siege prouve, jamais un prerequis ni un grade (canon : doctrine/moteur-de-rigueur.md). La machinerie ci-dessus est NATIVE : Claude joue lui-même les sièges, la relecture en aveugle, le président et le 10ème homme, sur toute surface. Véhicule par surface : Code = un siège par sous-agent ou tâche Workflow (contextes séparés, indépendance A) ; Chat = un seul contexte (indépendance B). Sans siège essaim prouvé, N=0 est un état déclaré en tête et le council natif tranche, sans dette « à rejouer » : un council natif est COMPLET et de plein grade sur la surface où il a tourné ; l'essaim (`essaim-multi-modeles`, critère de preuve d'un siège dans ses Gardes) n'ajoute que des sièges, jamais un grade.
**Rendu.** L'artefact canonique d'une délibération est écrit par `l'assembleur des deliberations (a creer, dette datee du 07/09/2026, voir doctrine/moteur-de-rigueur.md)` (squelette ci-dessus, Verdict en tête) ; le rendu est une VUE tenue hors de cette compétence.
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
