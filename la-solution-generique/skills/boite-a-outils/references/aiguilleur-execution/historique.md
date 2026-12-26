# Historique d'aiguilleur-execution

Lignes retirées du corps `SKILL.md`, mot pour mot, sans aucune retouche. Ce fichier ne porte aucune règle en vigueur : règles, cas d'école, déclencheurs et gardes restent dans le corps. À ouvrir pour retracer l'histoire de la compétence, jamais pour l'appliquer.

Chaque bloc est cité entre deux clôtures pour rester hors de la lecture active ; son texte est celui du corps au commit d'origine, octet pour octet. À sa place, le corps porte la ligne corrigée.

## Bloc 1 : noms d'application réécrits (07/12/2026)

Déplacé le 07/12/2026, corps au commit 8c49ac416, lignes 224, 369, 397, 411, 437 et 557 (une ligne citée par numéro). Raison : ces lignes, écrites après le 10/08/2026, nommaient l'application « claude.ai chat », « Chat claude.ai », « Chat » ou « le Chat mobile » ; le nom officiel est « Claude Chat Claude.ai » (CLAUDE.md du dépôt, section « Nommage officiel des applications », ordre du 10/08/2026 ; constat A de l'audit du lot 2). Seul le nom a changé, plus l'accent des mots des lignes touchées (garde des accents).

````text
l. 224 : | chat               | claude.ai chat        |
l. 369 : - **Indeterminable** (Chat sans pont, conteneur cloud ephemere hostname `vm`) -> **INDETERMINE**, jamais
l. 397 :   moins de 0,3 s ; `--json` pour un autre organe). Sur Chat claude.ai, sans hook : la meme sonde par le pont
l. 411 :   `[MARGE-ASSUMEE: <raison mesuree>]` dans le prompt de l'outil. Sur Chat : cette section seule.
l. 437 :   dialogue natif, fenetre) a faire sur un noeud de la flotte alors que le Chat n'a pas la main (ni Claude in
l. 557 : - cas: depuis le Chat mobile sans Claude in Chrome ni computer-use, il faut cliquer Enregistrer dans le Brave de l'humain sur [noeud] ; route ?
````

## Lignes réécrites en place (07/12/2026, corrections du lot 2 et relecture adverse)

Texte d'origine mot pour mot de chaque ligne que les corrections ont réécrite sans la garder dans le corps (accents remis, nom ou chiffre corrigé, renvoi réparé, jeton posé sur une ligne reformulée). Le commit nommé avant chaque bloc est celui qui a réécrit la ligne ; « relecture » = commit de la relecture adverse du 07/12/2026.

Commit `32b5abcde` :

```text
## Frontiere ferme (anti scope-creep) : il decide la SURFACE, point
**Ce qui MORD au runtime.** La description de cette competence est au plafond dur (1024 caracteres) et ne
     re-invente (couture M1) : (1) `git pull` (recuperer la verite du repo) ; (2) charger les MAXIMES
   - **delta <= 1.0** (quasi equivalent) -> DEMANDER, ou le plus souvent RESTER (le cout du switch mange
4. **Consommer la table-des-intentions** (`state/intentions.md`) : lire qui est deja actif sur la
| web                | Claude in Chrome      |
Maintenir un marqueur de fraicheur du catalogue : l'offre Claude bouge (produits ajoutes / retires).
Memoire : `surface-avec-apercu-pour-livrable-visuel`.
  enjeu archi -> remontee (coherent avec "propose, ne cable pas").
PROPOSE, ne cable rien tout seul (route la conversion vers l'orchestrateur + l'utilisateur). Le comptage
  'on passe sur quoi', 'quelle surface'. Garde anti-copier-coller : inerte si noye dans un paste.
### Regles (les 4 conditions sorties du 10e homme, +1 le 19/09/2026)
4. **Livre avec son jumeau.** Le pointeur "mouvements en deux ou trois temps" vit sur la meme couture :
poste precis). Hors de ces cas : noeud courant, sans ceremonie. (iv) la tache lance 2 agents ou plus et la CHARGE du noeud courant, MESUREE, ne les porte pas (section suivante).
- **Consomme** `state/intentions.md` (table-des-intentions) : lit qui est actif ou, declare le mouvement.
- **F2 contrat I/O** : entree {workunit, contexte} -> sortie {surface_cible, spec_routage, flag_workflow?}.
## Moisson du 15/08/2026
Memoires : `heredoc-vers-python-mange-les-accents-du-motif`, `un-chemin-qui-traverse-deux-mondes-doit-etre-ecrit-pour-les-deux`.
```

Commit `relecture` :

```text
     ré-inventé (couture M1) : (1) `git pull` (récupérer la vérité du repo) [SUPERSÉDÉ le 07/12/2026 pour « (1) `git pull` » et « (3) lire `state/photo-centrale.md`, prime sur tout vieux handoff » : ne plus faire de pull dans le dépôt partagé ni lire photo-centrale en tête de reprise ; reste en vigueur : charger les maximes (2) et lire `handoffs/<C>/_LATEST.json` (4), le handoff par chantier prime ; règle en vigueur : CLAUDE.md du dépôt, section GESTE 0, REPRISE EXPRESS (`bash "doctrine/reprise.sh" <C>`, détail `doctrine/reprise-express.md`, reproche l'humain du 27/06/2026) et WORKTREE (lire la vérité par `git show origin/main:<path>`, pas de pull dans le dépôt partagé ; photo-centrale seulement si un fait précis l'exige)] ; (2) charger les MAXIMES
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```

## 22/12/2026 (ouvrier fusion-un proche)

Ajout sans ligne retirée : table « Claude ou ChatGPT : qui fait quoi mieux ».
