# Historique de regime-projet

Passages retirés du corps `SKILL.md`, mot pour mot, sans aucune retouche. Ce fichier ne porte aucune règle en vigueur : GESTE 0, organes, clôture, cinq règles et forme restent dans le corps. À ouvrir pour retracer l'histoire de la compétence, jamais pour l'appliquer.

Chaque bloc est cité entre deux clôtures pour rester hors de la lecture active ; son texte est celui du corps au commit d'origine, octet pour octet. À sa place, le corps porte une ligne de renvoi qui nomme le bloc.

## Bloc 1 : doublons de la phrase d'ouverture dans le paragraphe « Portée étendue à TOUTE surface »

Déplacé le 07/12/2026, corps au commit 56180149d, ligne 11. Fragments retirés (doublons de la ligne 8) :

````text
(ordre du 22/08/2026 : plus rien ne se colle, plus rien ne se maintient à la main dans les instructions ni dans la mémoire d'un espace)
````

````text
La substance du bloc AMORCE v3 vit ici, corrigée des défauts mesurés depuis sa rédaction ; sur Chat
````

## Bloc 2 : lignes d'origine avant le nommage officiel des applications (10/08/2026)

Retouchées le 07/12/2026, corps au commit 56180149d, lignes 11, 34, 35, 37 et 160 : « Chat claude.ai » devient « Claude Chat Claude.ai », « cloud-web » devient « Claude Code Claude.ai » (`CLAUDE.md` du dépôt, section « Nommage officiel des applications »). Lignes entières d'origine :

````text
**Portée étendue à TOUTE surface (ordre du 02/09/2026) :** Projet claude.ai, Chat hors projet, Claude Code app, Claude Code CLI, Claude Code desktop et cloud-web. Né pour le Projet claude.ai (ordre du 22/08/2026 : plus rien ne se colle, plus rien ne se maintient à la main dans les instructions ni dans la mémoire d'un espace), il porte depuis le 02/09/2026 la même exigence sur chaque surface, parce que l'humain l'a ordonné à la clôture de la session Chat 2026-09-01#4, verbatim : « Tout centraliser dans La Solution, aucune carence quelle que soit la surface ; seule modification acceptable : les blocs instructions et memoire, a mettre en coherence avec regime-projet » et, pour la conversation suivante, « basculer sur Claude Code (pas CLI, plus visuel) ». La substance du bloc AMORCE v3 vit ici, corrigée des défauts mesurés depuis sa rédaction ; sur Chat ce corps REMPLACE le bloc collé, sur Code il est SERVI par le CLAUDE.md du dépôt et par ~/.claude/CLAUDE.md, qui pointent vers lui et ne le recopient pas (section « Portée » ci-dessous). <!-- accents-ok : verbatim de l'humain, tapé sans accents -->
| Chat claude.ai, dans un Projet | description de ce corps (routage) + bloc AMORCE v4 collé dans les instructions de l'espace, source `state/amorce-projet-chat.md`, canari 6E4B (un espace resté en v3 récite 9C2D et sert le GESTE 0 complet à tous les niveaux jusqu'au recollage) | outil de compétences de la surface quand il existe (noms `la-solution-chat:<nom>`), sinon par fichier sur le PREMIER montage présent : `/mnt/skills/plugins/la-solution-chat:<nom>/SKILL.md`, puis `~/.claude/plugins/synced/<id>/la-solution-chat/skills/<nom>/SKILL.md` (canon `delivered/`) | aucun : preuve = claim au registre au tour 1 |
| Chat claude.ai, hors Projet | description de ce corps + mémoire de compte (notes) ; les organes y arrivent par la mémoire de compte, le GESTE 0 par ce corps | idem | aucun |
| Claude Code cloud-web (CC-web), CI (CC-ci) | `CLAUDE.md` du dépôt seul (pas de `~/.claude` persistant) | `skills/` du clone | `.claude/settings.json` du dépôt seul (completion_gate, fin_session_moisson) |
**Limite honnête, par surface : sur Code.** Sur Code, l'inverse est vrai et c'est une autre limite : les hooks existent (22 au Stop, 17 au SessionStart, 12 à l'UserPromptSubmit sur le profil de [noeud], mesure du 02/09/2026), mais ils sont enregistrés dans `~/.claude/settings.json`, donc SEULEMENT sur les nœuds où le bootstrap a été posé (`bootstrap-code/`), jamais sur un clone cloud-web ou en CI, où seul `.claude/settings.json` du dépôt mord. Et un hook enregistré n'est pas un hook qui tourne : `hooks_parite_gate.py --report` au SessionStart mesure l'écart disque contre dépôt ; un rapport rouge au SessionStart se lit AVANT le premier geste métier. Enfin le canari AMORCE-[noeud]-SOLUTION-V4-COMPLETE-CANARI-6E4B est le MÊME sur les trois porteurs (instructions d'un espace, CLAUDE.md du dépôt, ~/.claude/CLAUDE.md) : réciter le canari seul ne dit pas lequel a servi, d'où la règle « réciter EN NOMMANT le fichier porteur ».
````

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
