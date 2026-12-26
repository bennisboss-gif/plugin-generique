# Historique de huissier-de-livraison

Journal daté retiré du corps `SKILL.md`, mot pour mot, sans aucune retouche. Ce fichier ne porte aucune règle en vigueur : règles, cas d'école, déclencheurs et gardes restent dans le corps. À ouvrir pour retracer l'histoire de la compétence, jamais pour l'appliquer.

Chaque bloc est cité entre deux clôtures pour rester hors de la lecture active ; son texte est celui du corps au commit d'origine, octet pour octet. À sa place, le corps porte une ligne de renvoi qui nomme le bloc.

## Bloc 1 : relevés datés du prochain numéro libre, 16/09/2026 et 23/09/2026

Déplacé le 05/12/2026, corps au commit 163c21e0, lignes 520 à 523.

````text
**PROCHAIN NUMERO LIBRE AU 2026-09-16 : G22.** (G19 attribuee le 12/08 a la Garde du TRANSIT ; G20 attribuée le 12/09 à la Garde du TEXTE À COLLER ; G21 attribuee le 16/09 a la Garde de PRIORISATION ; un numero ne change JAMAIS de garde, ceux-ci sont desormais CONSOMMES.)

**PROCHAIN NUMÉRO LIBRE AU 23/09/2026 : G24.** (G23 attribuée le 23/09 à la Garde du NÉGATIF DÉRIVÉ.) **Ancienne mention, dépassée : G23.** (G22 attribuée le 23/09 à la Garde du CHOIX DÉGUISÉ EN ITEM, forgée le 02/09 sous le numéro G20 déjà consommé depuis ; cette ligne dépasse la précédente, laissée en place par la règle d'insertion seule des greffes.)

````

## Bloc 2 : statut d'origine, pré-production

Déplacé le 05/12/2026, corps au commit 163c21e0, lignes 530 à 535.

````text
## Statut
Pre-prod : declenchement always-on a valider au banc-de-declenchement (positifs : reprise de session, prompt quelconque
avec un item A_LIVRER en file ; negatifs : file vide, profil simple ; collisions a tester contre M1, vigie, registre-de-chantier).
Ledger seed = `state/livraisons-en-attente.md`. A installer cote disque (~/.claude/skills/) ET cote mont claude.ai
(cette install est elle-meme le 1er item de la file que l'huissier doit harceler -> dogfood).

````


## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```

## 22/12/2026 (ouvrier fusion-un proche)

Ajout sans ligne retirée : G20 élargie au lecteur « autre IA ».
