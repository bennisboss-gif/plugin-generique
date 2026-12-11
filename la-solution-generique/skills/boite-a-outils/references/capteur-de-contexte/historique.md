# capteur-de-contexte : historique

Lignes retirées ou réécrites du corps `skills/capteur-de-contexte/SKILL.md`, gardées mot pour mot pour le retour arrière. À ouvrir pour retrouver une formulation d'origine ; la règle en vigueur reste dans le corps.

## Lignes réécrites en place (07/12/2026, corrections du lot 2 et relecture adverse)

Texte d'origine mot pour mot de chaque ligne que les corrections ont réécrite sans la garder dans le corps (accents remis, nom ou chiffre corrigé, renvoi réparé, jeton posé sur une ligne reformulée). Le commit nommé avant chaque bloc est celui qui a réécrit la ligne ; « relecture » = commit de la relecture adverse du 07/12/2026.

Commit `f9d523f05` :

```text
**4. Router à la porte, puis déléguer le rangement et la livraison.** Le tri de couche se décide **maintenant, à l'entrée**, pas au nettoyage. **Filtre de masse d'abord (durcissement 25/06/26).** Si l'input est un **état de worker, un livrable, ou un bloc volumineux/verbatim**, il ne devient **jamais** une note : en extraire les **faits durables slim** (qui passent par le test ci-dessous), le **bloc complet** part à l'externe (`handoffs/`/`state/`) + pointeur court. La règle dure et son mécanisme vivent dans `memoire-gouvernance` § Routage (Filtre de masse) ; le capteur l'**applique à la porte**, il ne la redéclare pas. Appliquer le **test à resurfacer ou pas** (défini dans memoire-gouvernance, section Routage) : *ce fait doit-il être resurfacé sans qu'on le demande au prochain checkpoint ?*
- **G10 s'y ajoute** : un export peut porter un secret collé à la main. On ne réémet jamais une valeur lue là-dedans ; on rend le fait, jamais la ligne brute.
Le capteur n'agit que **dans le tour** où l'input arrive : il ne tourne pas en arrière-plan entre deux messages. La gravure passe par le seul canal immédiat (la note, via memoire-gouvernance) ou attend l'installation (pour une compétence, via skill-forge). Ce qu'il garantit, c'est qu'un afflux de contexte ne **repart plus dans le vide** : il est capté, trié, attribué, rangé, au fil de l'eau.
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
