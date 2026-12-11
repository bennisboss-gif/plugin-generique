# hygiene-residus : historique

Lignes retirées ou réécrites du corps `SKILL.md`, gardées mot pour mot pour le retour arrière ; la règle en vigueur reste dans le corps.

## Lignes réécrites en place (07/12/2026, corrections des lots 3 et 4)

```text
2. **BALAYAGE planifie / automatise**. Un filet periodique (tache planifiee, une fois/jour minimum sous procuration permanente) ramasse ce qui a echappe au reflexe, sur CHAQUE noeud, sans presence.
## La methode (modele nettoyage-bureau [noeud], 7 temps NON-destructifs)
Tâche `[ecosysteme]-HygieneBureau`, hebdomadaire (voir plus haut), posée par le rail des gardes ; elle rejoue le balayeur en réserve datée, node-aware, silencieuse. Juger son passage sur l'artefact daté `[racine-locale]<date>.json`, jamais sur LastTaskResult. La tâche d'echafaudage EST elle-meme un résidu potentiel : la DÉSARMER quand le chantier qui l'a créée est clos (cf. purge à la source des chemins morts).
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```

## Passe d'accents (08/12/2026, ouvrier signaux-canon-vocal)

Restitution des accents seule (aucun mot changé, ajouté ni retiré ; preuve : texte sans diacritiques identique ligne à ligne). 29 lignes réécrites (4, 7, 9, 11, 15, 18, 20, 21, 25, 27, 28, 29, 30, 31, 32, 33, 37, 38, 44, 45, 71, 81, 83, 84, 87, 89, 91, 92, 93) ; forme d'origine ci-dessous, mot pour mot, une ligne d'origine par ligne, dans l'ordre.

```text
description: "Hygiene des residus que JE cree (fichiers/scripts jetables, raccourcis, scratch, taches d'echafaudage) : MON job en autonomie, jamais laisse a l'humain. Deux temps indissociables : nettoyage NATUREL en fin de chantier (reflexe close-the-loop per-turn) + BALAYAGE planifie par noeud. Methode = modele nettoyage-bureau [noeud] (lf-classement-un proche), ZERO suppression : inventaire, classer, deplacer SELECTIVEMENT mes temporaires, reversibilite (manifeste + annulation), silencieux, quarantaine retrouvable. PROFIL/NODE-aware, variante Avast-safe (pur-python/PowerShell + CREATE_NO_WINDOW, jamais -ExecutionPolicy Bypass ni re-spawn). Livraison doctrine (explorer /select + open-helper + phrase claire, jamais un chemin brut). S'AUTO-DECLENCHE en fin de chantier et sur demande de nettoyage. DECLENCHEURS EXPLICITES : 'nettoie les residus', 'hygiene des residus', 'fais le menage', 'balaye le scratch'. Jamais noye dans un copier-coller. Compose avec [competence-privee], huissier-de-livraison, registre-de-chantier."
# hygiene-residus : l'hygiene de ce que JE cree, en autonomie
Quand je travaille, je genere des **residus** : scripts de test jetables, `.ps1`/`.py` d'echafaudage, raccourcis de travail, dossiers de scratch, fichiers intermediaires, taches planifiees d'echafaudage jamais desarmees. **Les nettoyer est MON job**, en autonomie -- jamais une corvee qu'on laisse a l'humain, jamais un dechet qu'on laisse trainer en comptant sur "plus tard".
**Regle souveraine (CRV applique a soi).** La valeur est dans la MACHINERIE (l'arbitrage de ce qui est un residu MIEN vs un livrable, le classement reversible, le sweep node-aware), JAMAIS dans un grand nettoyage spectaculaire. On ne detruit rien : on DEPLACE en quarantaine reversible. L'asymetrie sure = au moindre doute sur "residu ou pas", on NE TOUCHE PAS.
1. **Nettoyage NATUREL en fin de chantier** (reflexe close-the-loop per-turn). Quand je clos un chantier ou une passe, je balaie ce que J'AI cree pour le faire et je le range/retire proprement AVANT de clore -- au meme titre que la cloture de parite apres une modif. Le residu se solde A [noeud] SOURCE, dans le tour qui l'a cree.
## Ce qui est un residu MIEN (perimetre) vs ce qu'on ne touche JAMAIS
- **Residu MIEN (candidat)** : fichier/script/dossier que J'AI cree comme temporaire (scratch, `*-test.*`, `*.tmp`, echafaudage, raccourci de travail), sous un emplacement de travail, plus utilise.
- **JAMAIS** : un livrable, un artefact versionne (git), un fichier utilisateur, un secret, un dossier deja organise, quoi que ce soit hors de mon write-scope ou dont l'origine est incertaine. Effet destructif = garde (Karpathy #3, hors-perimetre interdit).
Calquee sur `work/maintenance/lf-classement-un proche.ps1` (classement du Bureau de un proche), transposee aux residus que je genere :
1. **Inventaire** : enumerer les residus REELS (emplacement + pattern + age), jamais deviner.
2. **Classer** : par type/origine (scratch / scripts jetables / raccourcis / taches d'echafaudage).
3. **Deplacer selectivement** : uniquement mes temporaires ; anti-collision par suffixe `(2), (3)...`.
4. **Reversibilite** : manifeste CSV `Source,Destination` + script d'ANNULATION auto-genere qui remet chaque item a sa source exacte.
5. **Executer silencieux** : aucune fenetre, aucune elevation, per-user.
6. **Rendre retrouvable** : quarantaine + raccourci/lien ; livre au 1er plan (`explorer /select` + open-helper + phrase claire), jamais un chemin brut face a l'humain.
7. **ZERO suppression** : purge dure seulement après RETENTION (90 j en réserve datée depuis le 07/10/2026) + confirmation ; la quarantaine est réversible à tout instant.
- **Node-aware** : cibles de scratch et emplacement de quarantaine resolus par noeud ([noeud]/[noeud]/[noeud]/[noeud]) ; le sweep tourne la ou le residu vit, jamais en aveugle depuis une session cloud (router vers une session a acces direct si besoin).
- **Profil-aware** : sur un poste d'un utilisateur non-technique (un proche/un proche), le rendu-retrouvable prime (raccourcis clairs, zero jargon) ; sur l'humain, topo technique + chemins exacts dans le handoff, phrase en clair devant.
- **JAMAIS** `powershell.exe -ExecutionPolicy Bypass -File`, jamais un re-spawn de `powershell.exe` depuis Bash, jamais `Start-Process -Verb RunAs` avec Bypass (Avast IDP.Generic). Faire l'equivalent sans Bypass.
- Idempotent, per-user, aucune elevation.
Purge : réserves datées (hygiene ET bureau) de plus de 90 j, seulement sur `--purger` explicite, après les deux conditions des pleins pouvoirs. Les manifestes sont relus et seules les destinations qu'ils listent sous la réserve sont supprimées ; un élément non listé est rapporté et la réserve gardée. Un seul sous-processus (`schtasks`, CREATE_NO_WINDOW) ; priorité BELOW_NORMAL.
## Composition (orchestrateur mince, ne reimplemente rien)
- **[competence-privee]** : la retrouvabilite (raccourci/lien vers la quarantaine).
- **huissier-de-livraison** : livrer la quarantaine + le manifeste au 1er plan, relancer jusqu'a CONFIRME.
- Ne DOUBLE pas : memoire-gouvernance (range la memoire, pas les fichiers), bascule-reprise (persiste les porteurs), coffre-a-pieces (garde les PJ a vie).
## Garde-fous (non negociables)
- ZERO suppression dans le geste courant ; purge dure seulement apres retention + confirmation.
- Jamais hors write-scope ; au moindre doute sur "residu ou livrable", NE PAS TOUCHER.
- Reversibilite TOUJOURS (manifeste + annulation) avant tout deplacement.
```
