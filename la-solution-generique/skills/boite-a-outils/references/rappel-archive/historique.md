# rappel-archive : historique

Lignes retirées ou réécrites du corps `SKILL.md`, gardées mot pour mot pour le retour arrière ; la règle en vigueur reste dans le corps.

## Lignes réécrites en place (07/12/2026, corrections des lots 3 et 4)

Origine : constats de `handoffs/audit-ecosysteme-competences/annexes/constats-lecture-lot3-2026-12-07.md`, section 3.5. Une double ligne vide (avant « Trou d'archive ») réduite à une seule.

```text
- une ERREUR ou un blocage : "a-t-on déjà rencontré ça ?" (appelle auto-incident),
- une décision où une délibération/gravure passée existe peut-être (appelle moisson, council),
`rappel` · `cherche dans l'archive` · `retrouve la conv` · `qu'est-ce que j'ai dit sur X` · `quand a-t-on parlé de` · `fouille mes conversations` · `qu'est-ce qui a changé` · `qu'a-t-on utilisé` · `quel canal/outil`
4. **Un timeout n'est pas un résultat** : relancer `python search.py "<requête>" --deep` en tâche de fond depuis `work/archive-conversationnelle/`, jamais convertir l'expiration en « rien trouvé ».
- `auto-incident` : sur une erreur, "déjà rencontrée ?".
## Le PERIMETRE de la sonde fabrique l'absence
_Elargit du CORPUS au PERIMETRE la garde qui portait deja « p3_exhaustif false n'est pas une absence »._
Une absence n'est etablie que si le **perimetre** de la sonde est prouve. Le nommer AVANT
de conclure, et se mefier **en priorite des filtres que j'ai ecrits moi-meme**.
Trois fausses absences dans une seule session, meme classe : sonde lancee sous le compte
du depot canonique ; filtre exigeant un mot dans le TITRE alors que la ressource existait.
Corollaire pour une recherche de LIVRABLE : le perimetre inclut les **dossiers de travail non
versionnes**, pas seulement le depot et le stockage objet. Un fichier qui ne vit ni dans l'un
_Greffe du 08/08/2026, lecon `2026-08-08-le-perimetre-de-la-sonde-fabrique-l-absence`._
  requête : le filet n'a PAS couvert le terme. Relancer `deep=true`. Un timeout ou une erreur d'outil
```

## Relecture adverse du 07/12/2026 (corrections des lots 3-4) : renvoi vers la leçon réelle, sur sa branche non fusionnée

Ligne remplacée, mot pour mot :

> _Greffe du 08/08/2026, leçon « le périmètre de la sonde fabrique l'absence » (moisson client, sans fichier sous `lessons/` ; cas voisin : `lessons/2026-08-07-sonde-en-profil-system-fabrique-une-fausse-absence.md`)._


## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```

## Description avant la greffe « Lire avant de bâtir » (16/12/2026)

Trois segments déplacés vers le corps, déclencheurs ajoutés, aucun retiré. Frontmatter d'origine, mot pour mot :

```text
name: rappel-archive
portee: ouverte
description: >-
  Rappel dans l'archive conversationnelle (R2, tout chat+code) ET dans les TRANSCRIPTS de sessions
  locaux (~/.claude/projects, horizon LIVE), a REBOURS des timestamps, en 3 passes : recence ->
  mots-cles idf -> filet plein-texte (exhaustif SEULEMENT si la passe 3 conclut : lire
  p3_exhaustif ; un timeout n'est pas un resultat). CRITERE = RECENCE ("la derniere version") :
  boucler jusqu'a ZERO nouveau resultat, chaque corpus a son horizon, clore sur un hash. Trier par
  RECENCE, JAMAIS par volume ; lire le CONTEXTE d'une mention.
  S'AUTO-DECLENCHE quand rappeler un echange passe servirait (sujet deja
  vu, "on en a deja parle", reprise, erreur deja vue) ET sur toute question d'ETAT COURANT (qui
  porte quel chantier, qui travaille sur quoi). DECLENCHEURS EXPLICITES : "rappel", "cherche dans
  l'archive", "quand a-t-on parle de", "qu'est-ce que j'ai dit sur X", "la derniere version de X",
  "quelle session porte X". Jamais noye dans un copier-coller. Garde dure : pur LIRE.
```

Passe 0, étape 1, d'origine :

```text
1. `[noeud]:sessions_view(all=true, hours=<large>)` : filtrer `focus` et `chantier` par un mot du sujet, trier par `last_seen` décroissant. C'est le à-rebours du Chat.
```
