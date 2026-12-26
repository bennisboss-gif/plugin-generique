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

## Fusion du 18/12/2026 : find-skills absorbée (Mode C)

Ordre du 18/12/2026, 17:51. Le corps entier de `skills/find-skills/SKILL.md` vit désormais dans « Mode C : chercher dehors (ex find-skills) ». Retour arrière : le commit de retrait, `git log --diff-filter=D -- skills/find-skills/SKILL.md`.

Descriptions d'origine, mot pour mot (find-skills, puis skill-check avant fusion) :

```text
Chercheur de compétences dans l'annuaire PUBLIC skills.sh, adapté de vercel-labs/skills (MIT). Quand une capacité manque ou qu'on demande s'il existe une compétence pour X, il interroge l'annuaire, filtre par installs, étoiles et licence, LIT ses trois audits de sécurité et son corps, puis présente au plus 3 options. Il n'installe JAMAIS lui-même : toute adoption passe par skill-check (installer, greffer ou écarter) puis skill-forge (canon et plugin La Solution) ; npx skills add est interdit sur la flotte. S'AUTO-DÉCLENCHE quand une tâche exige une capacité absente de l'arsenal, ou quand on partage une vidéo ou une liste de skills à installer. DÉCLENCHEURS : 'find skills', 'faïne skills', 'trouve une compétence pour', 'il existe un skill pour', 'cherche un skill', 'skills.sh', 'skills point sh'. Jamais noyé dans un copier-coller. DISTINCT de search_skills (catalogue de l'organisation) et de skill-check (audit de l'intérieur).
sk bro, grave ca : Audit des compétences disponibles face au projet en cours, puis recommandation : affûter et réutiliser une existante, en combiner plusieurs, ou en concevoir une nouvelle sur manque réel. Gain net, élaguer sans rétrécir, cohérence globale, arbitrage des pièces jointes : au CORPS. S'AUTO-DÉCLENCHE sur tout ajout structurel à l'arsenal. DÉCLENCHEURS EXPLICITES, uniquement ceux-ci, en phrase courte dédiée : 'skill check this', 'skill check', 'sk bro', 'escabro', 'skill tchèque', 'met le feu au projet', 'put fire on this', et le VERBE graver, jamais l'adjectif : 'grave ca', 'grave ceci', 'grave cette lecon', 'grave definitivement', 'grave-le', 'a graver' (INERTE sur c'est grave, pas grave, rien de grave, gravement). Jamais si le terme est noyé dans un copier-coller : rester inerte. COMPOSE, ne double pas : skill-forge livre et tient le standby, memoire-gouvernance range la mémoire, bascule-reprise porte la bascule.
```

Lignes de find-skills et de skill-check réécrites par la fusion :

```text
# find-skills : chercher dehors, décider dedans
| find-skills | cherche DEHORS (annuaire public skills.sh) et rend des candidats vérifiés |
| skill-check | audite l'arsenal INSTALLÉ et tranche : installer, greffer, écarter |
7. **Adoption demandée : passer la main à skill-check**, qui rend un verdict par candidat (installer tel quel, greffer dans une compétence existante, écarter avec un critère de réexamen nommé), puis à skill-forge pour la livraison.
3. Les compétences en quarantaine sont des candidats : gestes 2 à 7 ci-dessus, puis skill-check.
## Cas d'école : le short du 16/09/2026
`find-skills` cherche dans l'annuaire public skills.sh et rend au plus 3 candidats vérifiés ; skill-check tranche (installer, greffer, écarter) ; skill-forge livre. `ui-ux-pro-max` est la première installation passée par cette chaîne, avec sa base et ses scripts : la voie plugin porte les annexes.
```

### Historique propre à find-skills (déplacé tel quel)

Lignes retirées ou réécrites du corps `skills/find-skills/SKILL.md` (retiré le 18/12/2026), gardées mot pour mot pour le retour arrière. À ouvrir pour retrouver une formulation d'origine ; la règle en vigueur reste dans le corps.

### Lignes réécrites en place (07/12/2026, corrections du lot 2 et relecture adverse)

Texte d'origine mot pour mot de chaque ligne que les corrections ont réécrite sans la garder dans le corps (accents remis, nom ou chiffre corrigé, renvoi réparé, jeton posé sur une ligne reformulée). Le commit nommé avant chaque bloc est celui qui a réécrit la ligne ; « relecture » = commit de la relecture adverse du 07/12/2026.

Commit `f06cab5bd` :

```text
1. **Le besoin est-il déjà couvert ?** Sonde sur le Chat : `ls /mnt/skills/plugins ~/.claude/plugins/synced/*/la-solution-chat/skills 2>/dev/null | grep -i <mot>`, puis lecture de la description trouvée. Sonde sur un nœud : `Get-ChildItem [racine-locale]`. Une compétence couvre le besoin : s'arrêter et la nommer. Aucune : geste 2.
2. **Le candidat a-t-il déjà été évalué ?** Sonde : `grep -ril <nom-du-candidat> /mnt/skills/plugins/la-solution-chat:*/SKILL.md ~/.claude/plugins/synced/*/la-solution-chat/skills/*/SKILL.md 2>/dev/null` (les sections Provenance et Greffe listent les candidats repris ET écartés). Déjà écarté, sans fait nouveau écrit : s'arrêter et citer la décision.
## Interdit grav? le 17/09/2026 : l'installeur d'un vendeur qui pose des comp?tences
2e occurrence sur [noeud] de comp?tences hors canon pos?es dans les dossiers d'agents (28/07/2026 : 72 comp?tences personnelles ; 17/09/2026 : 28 comp?tences Firecrawl). Vecteur du 17/09 : la page d'accueil de Firecrawl affiche `npx -y firecrawl-cli@latest init --all -k <cl?>`. Lanc?e par l'humain, elle a pos? 28 comp?tences dans `~/.agents/skills`, les a reli?es par liens dans `~/.claude/skills`, `~/.codex/skills`, `~/.copilot/skills` et `~/.cursor/skills`, et a copi? la cl? dans la configuration du CLI.
1. Avant de relayer une commande d'installation d'un vendeur, lire son aide : une option qui pose des comp?tences (`--all`, `skills`) se remplace par sa variante sans comp?tences (`--skip-skills` chez Firecrawl), sinon la commande ne se relaie pas.
2. Commande d?j? lanc?e : inventorier les dossiers `skills` des profils par date de cr?ation, d?placer en quarantaine r?versible (manifeste et script d'annulation), jamais supprimer. D?placer les ORIGINAUX puis les LIENS : un lien dont la cible est partie ne contient plus de `SKILL.md` et ?chappe ? un tri fait sur ce fichier (mesur? le 17/09 : 28 d?plac?s au premier passage au lieu de 140).
3. Les comp?tences en quarantaine sont des candidats : gestes 2 ? 7 ci-dessus, puis skill-check.
Cas : `[racine-locale]` sur [noeud]. Le?on : `lessons/2026-09-17-un-installeur-de-vendeur-pose-des-competences-hors-canon.md`.
- **Déclencheurs oraux.** « find skills » se transcrit « faïne skills », « fine skills », « find skilles » ; « skills.sh » arrive en « skills point esse hache », « skill sh », « skills point sh » ; « trouve une compétence pour », « il existe un skill pour » passent tels quels.
```

### Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
