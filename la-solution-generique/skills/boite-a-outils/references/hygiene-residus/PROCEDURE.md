---
name: hygiene-residus
portee: ouverte
description: "Hygiène des résidus que JE crée (fichiers/scripts jetables, raccourcis, scratch, tâches d'échafaudage) : MON job en autonomie, jamais laissé à l'humain. Deux temps indissociables : nettoyage NATUREL en fin de chantier (réflexe close-the-loop per-turn) + BALAYAGE planifié par noeud. Méthode = modèle nettoyage-bureau [noeud] (lf-classement-un proche), ZÉRO suppression : inventaire, classer, déplacer SÉLECTIVEMENT mes temporaires, réversibilité (manifeste + annulation), silencieux, quarantaine retrouvable. PROFIL/NODE-aware, variante Avast-safe. Livraison doctrine (explorer /select + open-helper + phrase claire, jamais un chemin brut). S'AUTO-DÉCLENCHE en fin de chantier et sur demande de nettoyage. DÉCLENCHEURS EXPLICITES : 'nettoie les residus', 'hygiene des residus', 'fais le menage', 'balaye le scratch'. Jamais noyé dans un copier-coller. Compose avec [competence-privee], huissier-de-livraison, registre-de-chantier."
---

# hygiene-residus : l'hygiène de ce que JE crée, en autonomie

Quand je travaille, je génère des **résidus** : scripts de test jetables, `.ps1`/`.py` d'échafaudage, raccourcis de travail, dossiers de scratch, fichiers intermédiaires, tâches planifiées d'échafaudage jamais désarmées. **Les nettoyer est MON job**, en autonomie -- jamais une corvée qu'on laisse à l'humain, jamais un déchet qu'on laisse traîner en comptant sur "plus tard".

**Règle souveraine (CRV appliqué à soi).** La valeur est dans la MACHINERIE (l'arbitrage de ce qui est un résidu MIEN vs un livrable, le classement réversible, le sweep node-aware), JAMAIS dans un grand nettoyage spectaculaire. On ne détruit rien : on DÉPLACE en quarantaine réversible. L'asymétrie sûre = au moindre doute sur "résidu ou pas", on NE TOUCHE PAS.

## Les deux temps (indissociables)

1. **Nettoyage NATUREL en fin de chantier** (réflexe close-the-loop per-turn). Quand je clos un chantier ou une passe, je balaie ce que J'AI créé pour le faire et je le range/retire proprement AVANT de clore -- au même titre que la clôture de parité après une modif. Le résidu se solde À [noeud] SOURCE, dans le tour qui l'a créé.
2. **BALAYAGE planifié / automatisé**. Un filet périodique (tâche planifiée, une fois/jour minimum sous procuration permanente) ramasse ce qui a échappé au réflexe, sur CHAQUE noeud, sans présence. [CORRIGÉ le 07/12/2026 : la tâche réelle `[ecosysteme]-HygieneBureau` tourne une fois par SEMAINE, le dimanche à 13:00 (ordre du 07/10/2026, exigence 7) ; la procuration permanente sur les tâches planifiées (CLAUDE.md du dépôt, puce PROCURATION PILOTE) reste en vigueur ; source : `doctrine/fleet-invariants.json`, invariant `tache/[ecosysteme]-HygieneBureau`, et `engine/onboard-noeud.ps1`, étape 8d]

## Ce qui est un résidu MIEN (périmètre) vs ce qu'on ne touche JAMAIS

- **Résidu MIEN (candidat)** : fichier/script/dossier que J'AI créé comme temporaire (scratch, `*-test.*`, `*.tmp`, échafaudage, raccourci de travail), sous un emplacement de travail, plus utilisé.
- **JAMAIS** : un livrable, un artefact versionné (git), un fichier utilisateur, un secret, un dossier déjà organisé, quoi que ce soit hors de mon write-scope ou dont l'origine est incertaine. Effet destructif = garde (Karpathy #3, hors-périmètre interdit).

## La méthode (modèle nettoyage-bureau [noeud], 7 temps NON-destructifs ; le 7e est une garde, pas un geste d'exécution)

Calquée sur `work/maintenance/lf-classement-un proche.ps1` (classement du Bureau de un proche), transposée aux résidus que je génère :

1. **Inventaire** : énumérer les résidus RÉELS (emplacement + pattern + âge), jamais deviner.
2. **Classer** : par type/origine (scratch / scripts jetables / raccourcis / tâches d'échafaudage).
3. **Déplacer sélectivement** : uniquement mes temporaires ; anti-collision par suffixe `(2), (3)...`.
4. **Réversibilité** : manifeste CSV `Source,Destination` + script d'ANNULATION auto-généré qui remet chaque item à sa source exacte.
5. **Exécuter silencieux** : aucune fenêtre, aucune élévation, per-user.
6. **Rendre retrouvable** : quarantaine + raccourci/lien ; livré au 1er plan (`explorer /select` + open-helper + phrase claire), jamais un chemin brut face à l'humain.
7. **ZÉRO suppression** : purge dure seulement après RÉTENTION (90 j en réserve datée depuis le 07/10/2026) + confirmation ; la quarantaine est réversible à tout instant.

## PROFIL / NODE-aware

- **Node-aware** : cibles de scratch et emplacement de quarantaine résolus par noeud ([noeud]/[noeud]/[noeud]/[noeud]) ; le sweep tourne là où le résidu vit, jamais en aveugle depuis une session cloud (router vers une session à accès direct si besoin).
- **Profil-aware** : sur un poste d'un utilisateur non-technique (un proche/un proche), le rendu-retrouvable prime (raccourcis clairs, zéro jargon) ; sur l'humain, topo technique + chemins exacts dans le handoff, phrase en clair devant.

## Variante Avast-safe ([noeud] / postes sous Avast)

- **Pur PowerShell natif** (pas de `.pyw`/`.vbs` qu'Avast flague) OU **pur python**.
- Tout subprocess console python : `creationflags=0x08000000` (CREATE_NO_WINDOW).
- **JAMAIS** `powershell.exe -ExecutionPolicy Bypass -File`, jamais un re-spawn de `powershell.exe` depuis Bash, jamais `Start-Process -Verb RunAs` avec Bypass (Avast IDP.Generic). Faire l'équivalent sans Bypass.
- Idempotent, per-user, aucune élévation.

## Le balayeur VERSIONNÉ : hygiene-residus.py (07/10/2026)

La recette « générée à l'exécution » n'a jamais tourné nulle part (sonde du 07/10 : aucune tâche, aucun script, sur aucun noeud). Elle est remplacée par un organe versionné, dans ce dossier :

```
python hygiene-residus.py                    # A BLANC (defaut) : rapport JSON, ne touche rien
python hygiene-residus.py --appliquer        # deplace en reserve datee + rapport [racine-locale]<date>.json
python hygiene-residus.py --appliquer --purger   # + purge des reserves > 90 j (geste du pilote, jamais la tache)
python hygiene-residus.py --annuler <manifeste.jsonl>
python hygiene-residus.py --selftest
```

| Famille | Cible | Seuil |
|---|---|---|
| scratchpad-claude | `%TEMP%\claude\<projet>\<session>` | rien de modifié depuis 14 j |
| temp-claude | tout autre élément de `%TEMP%\claude` | 30 j |
| spawn | `[racine-locale]` | 30 j |
| logs-cmd-orphelin | `[racine-locale]` + ses `.out/.err/.journal`, cité par AUCUNE tâche planifiée | 30 j |
| logs-rotation | tout autre fichier sous `[racine-locale]`, **hors dossiers de réserve** | 60 j |

**Réserves de logs, jamais rotées** (07/10/2026) : un dossier de `logs\` dont le nom dit réserve n'est pas un log. `taches-retirees` (export XML des tâches désinscrites, seule voie pour les réinscrire) est exclu par son nom ; tout dossier dont le nom contient retir, réserve, sauvegard, backup, archiv ou quarantain l'est par motif, à toute profondeur (ex. `sauvegarde-cache-index-*`). Le doute garde : un faux positif ne coûte qu'un vieux log qui reste. Banc : `--selftest`, cas « réserves de logs jamais rotées ».

Réserve : `[racine-locale]<AAAA-MM-JJ>\<famille>\<chemin relatif>` + `manifeste.jsonl`. L'âge d'un dossier est celui de son fichier le plus RÉCENT : une session vivante n'est jamais prise. **Protégé par une tâche** : les `spawn-*.cmd` de `logs\` et les fichiers de `spawn\` sont les lanceurs des tâches `[ecosysteme]-*` (mesure [noeud] du 07/10/2026 : 13 tâches Ready). Tout chemin cité par l'action d'une tâche (`schtasks /query /xml ONE`), ou par le texte d'un fichier ainsi cité (un niveau), reste en place avec son groupe. Si les tâches sont illisibles, `spawn\` et `logs\` ne sont pas balayés du tout.

Purge : réserves datées (hygiène ET bureau) de plus de 90 j, seulement sur `--purger` explicite, après les deux conditions des pleins pouvoirs. Les manifestes sont relus et seules les destinations qu'ils listent sous la réserve sont supprimées ; un élément non listé est rapporté et la réserve gardée. Un seul sous-processus (`schtasks`, CREATE_NO_WINDOW) ; priorité BELOW_NORMAL.

Le Bureau, lui, reste à `[competence-privee]` : la tâche hebdomadaire `[ecosysteme]-HygieneBureau` (dimanche 13:00, utilisateur PC, Limited, `conhost --headless`, StartWhenAvailable) enchaîne les deux organes.

**Une livraison sur le Bureau est un fichier ouvert puis rangé** : on dépose dans `Desktop\Livraisons\<AAAA-MM-JJ>\`, jamais à la racine ; le tri hebdomadaire range tout le reste.

## Balayage planifié (le filet)

Tâche `[ecosysteme]-HygieneBureau`, hebdomadaire (voir plus haut), posée par le rail des gardes ; elle rejoue le balayeur en réserve datée, node-aware, silencieuse. [CORRIGÉ le 07/12/2026 : la tâche est posée par `engine/onboard-noeud.ps1`, étape 8d, et par le baker `mcp-server-agir/per-node/fleet-parity-ensure.ps1` (`Poser-HygieneBureau`), pas par le rail des gardes (`engine/fleet/armer-gardes-noeud.py` ne la porte pas) ; source : `doctrine/fleet-invariants.json`, invariant `tache/[ecosysteme]-HygieneBureau`] Juger son passage sur l'artefact daté `[racine-locale]<date>.json`, jamais sur LastTaskResult. La tâche d'échafaudage EST elle-même un résidu potentiel : la DÉSARMER quand le chantier qui l'a créée est clos (cf. purge à la source des chemins morts).

## Composition (orchestrateur mince, ne réimplémente rien)

- **[competence-privee]** : la retrouvabilité (raccourci/lien vers la quarantaine).
- **huissier-de-livraison** : livrer la quarantaine + le manifeste au 1er plan, relancer jusqu'à CONFIRMÉ.
- **registre-de-chantier** : le nettoyage de fin de chantier = un temps du solde du chantier.
- **open-helper** : lien cliquable 1-clic vers le dossier de quarantaine (secours = chemin en clair).
- Ne DOUBLE pas : memoire-gouvernance (range la mémoire, pas les fichiers), bascule-reprise (persiste les porteurs), coffre-a-pieces (garde les PJ à vie).

## Garde-fous (non négociables)

- ZÉRO suppression dans le geste courant ; purge dure seulement après rétention + confirmation.
- Jamais hors write-scope ; au moindre doute sur "résidu ou livrable", NE PAS TOUCHER.
- Réversibilité TOUJOURS (manifeste + annulation) avant tout déplacement.
- Silencieux + Avast-safe + per-user + idempotent.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « nettoie les résidus » (transcrit « nettoie les résidu », « les résidents »), « fais le ménage », « balaye le scratch » (transcrit « balaye le scrache », « le scratche »), « hygiène des résidus ».
- **Sortie à l'oral.** Le manifeste, l'inventaire et les chemins déplacés ne se lisent pas. Ils restent côté machine (manifeste de quarantaine, fichier de synthèse) ; la voix dit le compte et la réversibilité en une phrase (« douze fichiers jetables rangés en quarantaine, annulable ; détail dans le topo »). La livraison par l'explorateur et le lien d'ouverture en un clic ne se dit pas à la voix : elle se pose dans le topo pour plus tard.
- **Pas d'autorisation.** Ranger MES résidus en quarantaine réversible ne se demande jamais, en vocal moins encore. Seule la purge dure après rétention garde sa confirmation (garde-fou non négociable).
- **Travail de fond.** Le balayage `hygiene-residus.py` et le déplacement sélectif partent à un ouvrier côté machine (compétence `spawn-cli-autonome` ou pont AGIR), qui écrit le manifeste et notifie.
- **Limite de l'outil d'attente.** Jamais « j'attends l'inventaire puis je déplace » : après expiration, lecture seule. L'ouvrier inventorie et déplace d'un seul geste ; la voix lit le manifeste ensuite.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
