# find-skills : historique

Lignes retirées ou réécrites du corps `skills/find-skills/SKILL.md`, gardées mot pour mot pour le retour arrière. À ouvrir pour retrouver une formulation d'origine ; la règle en vigueur reste dans le corps.

## Lignes réécrites en place (07/12/2026, corrections du lot 2 et relecture adverse)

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

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
