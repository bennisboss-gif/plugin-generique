# skill-check : historique

Lignes retirées ou réécrites du corps `skills/skill-check/SKILL.md`, gardées mot pour mot pour le retour arrière. À ouvrir pour retrouver une formulation d'origine ; la règle en vigueur reste dans le corps.

## Lignes réécrites en place (07/12/2026, corrections du lot 2 et relecture adverse)

Texte d'origine mot pour mot de chaque ligne que les corrections ont réécrite sans la garder dans le corps (accents remis, nom ou chiffre corrigé, renvoi réparé, jeton posé sur une ligne reformulée). Le commit nommé avant chaque bloc est celui qui a réécrit la ligne ; « relecture » = commit de la relecture adverse du 07/12/2026.

Commit `52e00bdbe` :

```text
- **Mode A : Audit, affûtage & réutilisation** : inventorier les compétences disponibles, les confronter à l'objectif ; au lieu de réutiliser passivement une compétence existante, demander confirmation puis la passer au council pour l'affûter, en l'enrichissant d'une nuance qui élargit sa couverture plutôt qu'en la rétrécissant.
`skill check this` · `skill check` · `sk bro` · `met le feu au projet` · `put fire on this`
- **Par défaut : corroborer, et DEMANDER si c'est flou** plutôt que présumer. Le coût d'une question d'une ligne est négligeable face au coût d'une affirmation fausse présentée avec aplomb.
- **Centre de gravité** : un vrai contrôle technique (compatibilité EDR avant un majeur Windows, par ex.) reste un contrôle, ça n'en fait pas le pilier de toute réponse (cf. `save-tokens`, garde n8n).
2. **Inventorier.** Énumérer les compétences réellement disponibles dans la session (la liste des compétences exposées au moment de l'exécution). Ne pas se fier à la mémoire ; lire ce qui est présent. **Pour statuer sur l'EXISTENCE ou l'INSTALLATION d'une compétence, la vérité est sur disque (lister les compétences installées + `grep`), jamais la liste exposée ni la mémoire** (raté réel 15/06 : deux compétences crues présentes étaient des références jamais installées).
4. **Ne pas réutiliser passivement.** Lorsqu'une compétence pertinente existe, ne pas la reprendre telle quelle ni la cloner sans réflexion. Demander confirmation à l'utilisateur, puis la **soumettre au council** (méthodologie llm-council : 5 conseillers, analyse indépendante, relecture en aveugle, synthèse) avec une question précise : *peut-on l'affûter ou la rendre plus pertinente pour cet usage ?* Le coût de tokens est assumé ici, car atteindre le rendu exact d'emblée économise sur la durée.
   **Doctrine des nuances (corrigée 12/06/26, fait testé à l'appui).** Une nuance est une **section à l'intérieur du même SKILL.md** (modèle : tronc généraliste + nuances, comme niche-research-disambiguator ou humanizer). JAMAIS un fichier annexe par nuance : une annexe n'est lue que si le corps la nomme, donc une nuance rangée en annexe ne mord pas d'elle-même. Le motif de juin 2026 (« les annexes meurent à l'installation ») valait pour le téléversement manuel ; il est MESURÉ FAUX pour la voie plugin le 16/09/2026 : le montage du Chat porte `[competence-privee]/engine/`, `web-artifacts/scripts/` et les 7 fichiers de `[competence-privee]` (sonde : `ls -d /mnt/skills/plugins/la-solution-chat:web-artifacts ~/.claude/plugins/synced/*/la-solution-chat/skills/web-artifacts 2>/dev/null` ; le montage dépend du harnais, mesure du 03/12/2026 : `/mnt/skills/plugins/` sur le Chat classique, `~/.claude/plugins/synced/` sur l'application Claude à harnais agent, où ni `/mnt/skills/user` ni `/mnt/skills/plugins` n'existent). Si l'accumulation de nuances rend une compétence trop lourde, le débordement s'extrait en **compétence sœur à déclenchement étroit**, jamais en fichiers de détail.
Si le council valide : ne pas créer dans le vide. Ouvrir un **dialogue de conception** avec l'utilisateur (intention, déclenchement, format de sortie), puis rédiger la compétence. S'appuyer sur **skill-creator** s'il est disponible (sans le réécrire : s'y brancher) ; s'il est absent de l'environnement, rédiger directement le `SKILL.md` selon les conventions (frontmatter `name` + `description`, corps structuré), sans bloquer sur son absence. La livraison passe ensuite par **skill-forge**.
- **Orthogonal à l'hygiène runtime.** Ceci gouverne l'effort au moment de CONSTRUIRE les compétences (build-time), distinct de l'optimisation « always-on maigre » de memoire-gouvernance, qui gouverne ce qui se CHARGE en fonctionnement normal (runtime). Aucune contradiction : on lit tout pour construire juste, on charge maigre pour tourner précis. La jauge de dégradation (couche always-on) est elle aussi du runtime : elle évalue en début de tour si la session se dégrade, sans rien retirer à l'investissement maximal du build-time ni au « no token throttle » du travail sur compétences. Cohérent aussi avec `save-tokens` (un audit explicitement demandé l'emporte toujours, jamais rétrogradé).
**Le pendant SYSTÉMATIQUE de cette consolidation a été extrait (21/06/26).** La consolidation ci-dessus est OPPORTUNISTE (sur invocation) ; sa version SYSTÉMATIQUE après council (déclencheur systématique, conclusion sélective, les trois branches graver / étudier / balayer jugées par la racine générale) vit désormais dans sa propre compétence-sœur `moisson-de-council`, troisième capteur du trio de moisson (council-sourcé, aux côtés d'auto-incident pour l'erreur et de bilan-de-raisonnement pour le raisonnement). skill-check reste l'**auditeur que la moisson appelle** pour décider d'un changement de compétence ; il ne porte plus le réflexe automatique. Motif de l'extraction (10e homme) : un réflexe automatique greffé sur un outil d'audit à la demande dénature l'outil, le mode d'échec même que le cycle de vérification existe pour empêcher.
À l'ouverture d'une session, à toute reprise, et dès qu'un fichier est évoqué : **INVENTORIER les fichiers réellement rattachés** (lister `/mnt/user-data/uploads`), jamais présumer.
**Mesure du 27/08/2026, en OCTETS, dette ouverte.** 93 compétences mesurées sur 93, zéro
été ramenée à **977 octets** par déplacement vers le corps, et la place gagnée a servi à
4. sa fonction est déjà tenue : capture par moteur-d-apprentissage-continu, moisson par moisson-de-council et auto-incident, remontée de fin de session par bilan-de-livraison, file d'attente par la « File des candidats skill-check » plus haut.
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
