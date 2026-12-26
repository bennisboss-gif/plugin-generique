---
name: export-de-competences
description: "LSPG, fais un pack de skills : Exporteur de compétences : empaquette un sous-ensemble propre de skills pour le porter vers un autre compte ou vers l'essaim multi-modèles ; sur le mot LSPG, construit À [noeud] DEMANDE le plugin générique de La Solution (toutes surfaces), le publie et le livre. Deux modes (interne par défaut, perso conservé ; externe-dépersonnalisé en exception), critère de confiance données, manifeste et réimport, procédure LSPG : au CORPS. Le critère souverain est la confiance données du destinataire, JAMAIS interne-contre-externe. S'AUTO-DÉCLENCHE quand on veut exporter, packager ou transférer des compétences. DÉCLENCHEURS : 'LSPG', 'exporte les competences', 'fais un pack de skills', 'pack de skilles', 'empaquette le pack multi-modeles'. Jamais noyé dans un copier-coller. NE RÉINVENTE RIEN : bascule-reprise chiffre, redondance-multi-canal fait survivre, skill-forge réinstalle."
---

# Export de compétences

Empaqueter un sous-ensemble propre de compétences, sur demande, pour le porter ailleurs : vers un autre des comptes de l'humain, ou vers l'essaim multi-modèles (lot I.5, des IA réelles en parallèle qui contribuent avec le savoir de l'écosystème). Un export manuel a déjà été fait le 12/06 (15 compétences, dépersonnalisées) : ici on industrialise le geste, et on inverse le défaut (le perso se garde, sauf exception). [SUPERSÉDÉ le 07/12/2026 pour « vers un autre des comptes de l'humain » : ne plus empaqueter de pack à installer sur un compte de l'humain ou de l'équipe, le plugin y sert par la marketplace `[compte-github]/la-solution-marketplace` ; le pack chiffré reste le véhicule vers l'essaim multi-modèles ou un tiers ; règle en vigueur : `skills/skill-forge/SKILL.md`, section « LIVRAISON : le plugin sert, on n'installe plus rien », 02/08/2026 et 13/08/2026]

Cette compétence ORCHESTRE. Elle ne réinvente ni le chiffrement, ni l'hébergement, ni l'install : elle compose les briques qui existent déjà.

## Critère souverain : la confiance données du destinataire

C'est l'axe unique de décision, jamais "interne contre externe".

- Destinataire de **confiance** (le circuit de l'humain, ses comptes, l'équipe, OU un fournisseur externe jugé propre sur la protection des données privées) : mode `interne`, contenu perso CONSERVÉ.
- Destinataire **douteux** (une entreprise dont l'IA est fermement suspectée de ne pas respecter la protection des données privées) : je RECOMMANDE FERMEMENT le mode `externe-dépersonnalisé`. Je ne tranche pas en douce : je le dis clairement à l'humain, je nomme le risque, et c'est son appel final.

La dépersonnalisation est l'EXCEPTION. Par défaut on garde tout, parce que l'intérêt premier de l'export est de porter le vrai savoir de l'écosystème vers l'essaim.

## Deux cibles, deux véhicules (07/12/2026)

- **Un compte de l'humain ou de l'équipe : aucun pack.** Le plugin sert (`la-solution-chat` pour Claude Chat Claude.ai, `la-solution-claude-code` pour Claude Code), par la marketplace `[compte-github]/la-solution-marketplace`. Les outils : `engine/marketplace_sync.py --repair` publie par pull request mergée et re-mesure jusqu'au vert ; `engine/marketplace_temoin.py` lit le témoin du commit synchronisé (la synchronisation automatique ne part que d'une pull request mergée, jamais d'un push direct) ; `engine/plugin_pull.py` fait tirer chaque nœud et chaque compte jusqu'à la parité ; `engine/poser-plugin-la-solution.py` pose le plugin sur un nœud qui ne l'a pas. Livrer une compétence vers ces comptes = `skill-forge`, section « LIVRAISON : le plugin sert, on n'installe plus rien » (circuit d'installation retiré le 02/08/2026, bouton aboli le 13/08/2026).
- **L'essaim multi-modèles ou un tiers : le pack reste.** Sélection, mode, chiffrement, manifeste et clé séparée, tels que décrits ci-dessous, inchangés.

## Sélection

l'humain choisit le périmètre : une liste explicite, une famille entière, tout, ou un cas d'usage (ex. "le noyau gouvernance", "le pack VTC"). Je résous la sélection en une liste de SKILL.md, puis je MONTRE LE MANIFESTE (la liste retenue, avec tailles) et j'attends la validation AVANT d'empaqueter. Jamais d'export à l'aveugle. [SUPERSÉDÉ le 07/12/2026 pour « Je résous la sélection » vers un compte de l'humain ou de l'équipe : ne plus y préparer ni y faire valider de pack, le plugin sert ; la sélection et le manifeste montré avant empaquetage restent dus vers l'essaim multi-modèles ou un tiers ; règle en vigueur : `skills/skill-forge/SKILL.md`, section « LIVRAISON : le plugin sert, on n'installe plus rien », 13/08/2026]

## Les deux modes

**`interne` (défaut).** Les SKILL.md partent tels quels, contenu perso inclus (profils, données, noms, identifiants de comptes). C'est un transfert de confiance.

**`externe-dépersonnalisé` (exception, sur confiance douteuse).** Avant l'empaquetage, une passe de dépersonnalisation retire le perso et garde la logique :
- ce qui SORT : noms réels, données personnelles, identifiants de comptes, pointeurs vers des coffres ou des hôtes privés, contenus de profil nominatifs.
- ce qui RESTE : la mécanique de la compétence, ses déclencheurs, sa doctrine, ses compositions.
- la frontière "qu'est-ce qui est perso" se lit via memoire-gouvernance et les compétences profil : ce sont elles qui savent ce qui est nominatif. En cas de doute sur un fragment, je le retire (prudence côté protection).
- la passe est conservatrice et je rapporte ce qui a été retiré, pour que l'humain vérifie.

## Empaquetage (délégué, jamais réinventé)

- chiffrement et archive : **bascule-reprise** (tar.gz + openssl AES-256-CBC pbkdf2).
- survie : **redondance-multi-canal** (2 canaux live indépendants + 1 réserve vérifiée, sha256 de l'archive chiffrée, round-trip de contrôle, liens rafraîchis).
- je ne réécris pas ces recettes ici : je les invoque. Si leur mécanique évolue, l'export en hérite sans modification.

## Manifeste + réimport

Le pack embarque un manifeste : nom du pack, date, mode, liste des compétences (noms + tailles), sha256 de l'archive chiffrée, hôtes, et le rappel que la passphrase circule par un canal séparé (jamais dans le manifeste en clair pour un destinataire douteux). Plus les instructions de réimport côté destination : déchiffrer, désarchiver, puis installer chaque SKILL.md via **skill-forge** (bouton "Enregistrer la compétence" un par un, ou dépôt repo selon la cible). [SUPERSÉDÉ le 07/12/2026 pour « bouton "Enregistrer la compétence" » : ne plus faire cliquer ce bouton ni installer de pack sur un compte de l'humain ou de l'équipe, le plugin y sert ; déchiffrer et désarchiver restent le réimport côté essaim multi-modèles ou tiers ; règle en vigueur : `skills/skill-forge/SKILL.md`, bandeau « ABOLI » en tête et section « LIVRAISON : le plugin sert, on n'installe plus rien », 02/08/2026 et 13/08/2026]

**Alignement sur le format plugin/bundle Anthropic (greffe de la vidéo « Une suite de compétences juridiques », fiche B60 de `work/greffes-videos/tour3/FICHES-tour3.md`, identifiant YouTube `zIQnMGP7jnc` ; registre `state/greffes-videos.md`).** Le couple manifeste + réimport de l'export est l'équivalent maison du **plugin/bundle Anthropic** (un dossier de skills + un manifeste, installable d'un geste). On s'aligne sur cette convention pour que l'export soit interopérable et que le réimport reste un geste unique plutôt qu'un montage manuel skill-par-skill :
- **Structure** : un répertoire racine, un sous-dossier par compétence (`<nom>/SKILL.md` + ressources), un manifeste à la racine. C'est déjà la forme de `delivered/<skill>/SKILL.md` du repo → l'export est un sous-arbre `delivered/` + manifeste, directement lisible comme un bundle. [CORRIGÉ le 07/12/2026 : le canon d'une compétence est `skills/<nom>/SKILL.md` ; `delivered/<nom>` est un miroir régénéré, l'export se prend donc dans `skills/` ; `skills/skill-forge/SKILL.md`, tableau « Le circuit reel » de la section « LIVRAISON : le plugin sert » et section « Propagation anti-décalage après livraison »]
- **Manifeste** : conserver nos champs (mode, sha256, hôtes, séparation de clé) ET exposer les champs canoniques du plugin (nom du pack, version, liste des skills avec leur nom déclaré). Sur-ensemble, jamais un format concurrent : nos gardes de sécurité (dépersonnalisation, séparation de clé) s'ajoutent au format Anthropic, ne le remplacent pas.
- **Réimport = install d'un bundle**, pas N installs isolées : sur une cible qui comprend le format plugin, déposer le bundle ; sinon, retomber sur l'install skill-par-skill via skill-forge (déjà décrit). Le format Anthropic est la cible privilégiée, l'install manuelle le fallback. [CORRIGÉ le 07/12/2026 : le format plugin n'est plus une cible, il est en service ; l'écosystème est servi en plugin (`la-solution-chat`, `la-solution-claude-code`) par la marketplace `[compte-github]/la-solution-marketplace`, posé sur un nœud par `engine/poser-plugin-la-solution.py` et tiré à la parité par `engine/plugin_pull.py` ; l'alignement de format ne vaut plus que pour le pack vers l'essaim multi-modèles ou un tiers ; `skills/skill-forge/SKILL.md`, section « LIVRAISON : le plugin sert, on n'installe plus rien »]
- **Frontière** : cette greffe aligne le FORMAT ; elle ne change ni le critère souverain (confiance données), ni les briques déléguées (chiffrement bascule-reprise, survie redondance-multi-canal, install skill-forge).

## LSPG : le plugin générique de La Solution, à la demande (10/12/2026)

Ordre du 10/12/2026 (00:56) : « à la demande (déclenchement explicite, le mot clé sera LSPG), il soit possible de générer un plugin générique de La Solution et tout ce que englobe ce compte d'utile, il sera donc mis à jour contrairement au plugin La Solution uniquement au moment où je le demande, donc mis à jour puis livré ».

**Ce que c'est.** UN plugin, `la-solution-generique`, pour toutes les surfaces qui prennent des plugins (Claude Code CLI et application, Claude de bureau, marketplace de claude.ai) : les compétences de `skills/` (base surface-neutre) et les serveurs MCP du compte en modèles INACTIFS à remplir. Les crochets du compte n'y entrent pas : ils sont écrits pour nos nœuds Windows et casseraient, ou agiraient à l'aveugle, ailleurs. Aucun secret, jamais.

**Ce qui le distingue des deux plugins de la marketplace.** `la-solution-chat` et `la-solution-claude-code` se reconstruisent seuls (CI, tâche horaire, `engine/marketplace_sync.py`). LSPG ne bouge QUE sur le mot « LSPG » : aucune CI, aucune tâche. Il n'entre jamais dans `la-solution-marketplace` ni dans `NOMS` de `engine/build_marketplace.py`. Il vit dans son dépôt privé `[compte-github]/la-solution-generique`.

**Règle de tir, sans exception.** La demande contient le mot « LSPG » (seul ou dans une phrase) : c'est LSPG, on lance la procédure ci-dessous. Elle ne le contient pas : ce n'est jamais LSPG, même quand elle parle de plugin, de marketplace ou de livraison.

**Procédure, quand l'humain écrit « LSPG »** (un seul script idempotent, rien à enchaîner à la main) :
1. Sur un nœud qui porte le dépôt et le helper d'identifiants GitHub : `python engine/lspg/lspg.py --publier`. Il lit le canon d'origin/main, assemble, valide (`validate_skills.py`, descriptions de 1 024 octets au plus sans balise en forme XML, sonde anti-secret contre le coffre, `claude plugin validate`), versionne (`AAAA.MMJJ.N`, journal des changements depuis la version publiée ; contenu inchangé = même version), rend dossier + archive + `SHA256SUMS.txt` sous `[racine-locale]<version>\`, puis publie par pull request mergée (la synchronisation automatique de claude.ai ne part que d'une PR mergée portant un bump de version).
2. Livrer à l'humain : copier le dossier et l'archive sur [noeud] dans `[profil-utilisateur]<version>\` (R2 : `engine/r2_put.py` sur le nœud qui construit, `engine/r2_get.py --expect-sha256` sur [noeud]), vérifier l'empreinte sur [noeud], puis ouvrir l'Explorateur de fichiers de [noeud] sur ce dossier.
3. Rendre la version, le nombre de compétences et le chemin du dossier. Code de retour 1 = validation rouge, rien n'est rendu : lire le rapport, corriger au canon, relancer.

**Voie en vigueur depuis le 15/12/2026, complétée le 26/12/2026.** Le lien donné est le dépôt PUBLIC `[compte-github]/plugin-generique`. Les gestes 1 et 2 ci-dessus ne valent que pour le dépôt privé et la pose sur [noeud], qui n'est plus demandée. Dans l'ordre :
1. `python engine/lspg/lspg.py --sortie [racine-locale] --apres <version publiée> --recentrer`.
2. Lire toutes les lignes nouvelles contre la version publiée : les gardes ne connaissent que les noms de leur dictionnaire. Un nom qui passe s'ajoute à `engine/lspg/cloison.py`, avec son piège au banc.
3. `python work/lspg-public/publier_public.py <dossier>/<version>/lspg-<version>`. « contribution(s) pas encore reprise(s) » : une personne a proposé une amélioration, acceptée sur main ; jouer `engine/lspg/croisement.py`, la reprendre au canon, puis relancer avec `--repris <sha de main>`. Sans cela, la publication l'effacerait.

Le plugin porte `monter-son-ecosysteme` (source `engine/lspg/recentrage/monter-son-ecosysteme/`) : marketplace privée, serveurs MCP personnels, contributions.

**Ne déclenche pas LSPG** : la mise à jour ordinaire du plugin La Solution (c'est `marketplace_sync.py`, automatique), un pack chiffré vers l'essaim multi-modèles (c'est l'export ci-dessus), la livraison d'UNE compétence (c'est `skill-forge`). Contrôle exécutable de l'organe : `python engine/lspg/test_lspg.py`. État du chantier : `state/lspg.md`.

## Le gain de l'un va à l'autre : plugin La Solution et plugin générique (ordre du 11/12/2026 07:32)

« Si tu améliore l'efficacité du plugin Générique, La Solution doit aussi en bénéficier et vice versa. » La V1 de La Solution, ce sont les DEUX plugins (ordre du 11/12/2026 07:30) ; une amélioration MESURÉE de l'un se porte à l'autre.

- **Du générique vers le canon** : dans la même passe, la nouvelle version est figée hors canon, puis l'ablation A la mesure contre le canon en place (`engine/ablation/ablation.py campagne --mode A|A2|A3 --competences <nom> --variante <dossier>`, puis `juger` et `rendre` : bras AVEC = nouvelle version, bras SANS = canon en place, jamais le compte nu ; compétence absente du canon : sans `--variante`, bras SANS = compte nu ; tâches scellées du domaine `<nom>` requises). Si le verdict n'est pas NUIT, elle entre au canon `skills/` par `skill-forge` ; sinon elle n'y entre pas et un signal part au propriétaire.
- **Du canon vers le générique** : LSPG ne bouge que sur le mot « LSPG » (règle de tir ci-dessus), donc le port n'est pas une publication d'office : l'amélioration est reprise à la prochaine construction (cloison et recentrage compris) et le critère U la mesure ; si elle touche le cœur du générique (`engine/lspg/recentrage/`), elle part le jour même en signal daté (to: lspg).
- **Ce qui la porte déjà, sans geste** : le croisement des deux plugins dans les deux sens tous les 60 jours (`engine/lspg/croisement.py`, tâche `[ecosysteme]-CroisementLSPG`), qui ne publie rien et propose par PR.
- **Ce qui ne passe jamais** : une donnée personnelle du canon vers le générique (la cloison `engine/lspg/cloison.py` reste la frontière), ni une suppression au canon (règle du 03/12/2026 : le générique peut regrouper ou router, le canon garde tout).
- Cas joué : `reponse-nette`, cœur du générique entré au canon le 11/12/2026 (2026.1211.4, puis corps R2 de 2026.1211.5 ; lot A3 PLAFOND et NEUTRE contre le compte nu à l'entrée, puis A3-R2 PLAFOND et NEUTRE contre la version 2026.1211.4, gardée). Journal : `state/lspg.md`.

## Forward-compat : l'app V2

L'export expose un contrat propre et stable : `export(sélection, mode)`. Le TRANSPORT est pluggable, pas câblé en dur :
- aujourd'hui : archive chiffrée + hôtes publics.
- demain : le canal sécurisé de l'app souveraine V2 (cf. state/vision-v2-app-souveraine.md), où l'orchestrateur décide quoi va vers quelle IA, combien d'IA contribuent, et s'il faut un council, un CT boosté ou un CRV poussé. [CORRIGÉ le 07/12/2026 : « CRV poussé » n'est pas un cran ; le cycle rigoureux de vérification n'en a que deux, Complet et Cœur ; `skills/cycle-rigoureux-verification/SKILL.md`, section « Modulation : anti-cérémonie, jamais anti-rigueur »]

Même esprit que journal-de-bord (agnostique au stockage) : on conçoit le contrat maintenant pour que l'app V2 vienne s'y brancher plus tard, sans rien réécrire. Ne rien câbler qui bloque ce raccordement.

## Composition (zéro doublon)

- **bascule-reprise** : porte le chiffrement et l'archive. L'export l'appelle.
- **redondance-multi-canal** : porte la survie multi-canal. L'export s'y conforme.
- **skill-forge** : porte la livraison et la réinstall d'UNE compétence. L'export l'invoque côté destination ; il ne double pas son rôle (export = un sous-ensemble pour le transfert, skill-forge = une compétence pour l'install).
- **memoire-gouvernance** + compétences profil : savent ce qui est perso ; consultées par la passe de dépersonnalisation.

## Gardes

- Montrer et faire valider le manifeste AVANT d'empaqueter.
- Dépersonnalisation = exception ; ne la recommander fermement que sur confiance données douteuse, jamais par défaut.
- SÉPARATION DE [noeud] CLÉ (règle dure, TOUT export) : la passphrase voyage TOUJOURS sur un canal séparé du pointeur du bundle (URL + sha). Jamais dans le même message, le même manifeste en clair, ni le même canal. Co-localiser la clé et le chiffré annule le chiffrement. À distinguer de la redondance de clé pour l'auto-reprise de l'humain (clé en mémoire ET en fil, qui vise la récupération) : au PARTAGE, la séparation prime sur la redondance.
- RENDU DICIBLE des artefacts (garantie de rendu vocal) : surfacer un bundle en le décrivant par son nom ; différer tout code brut (URL, sha, passphrase) vers un bloc écrit clairement isolé et copiable, jamais en prose, jamais collé à la clé. Ne pas surfacer la passphrase sauf demande explicite.
- Vérifier que chaque hôte a renvoyé une URL valide avant de le compter comme canal vivant (un hôte peut répondre une page d'erreur au lieu d'un lien).
- Rapporter ce qui a été retiré lors d'une dépersonnalisation, pour vérification.

## Descente de la description vers le corps (08/08/2026)

> Re-routage sous `doctrine/routage-plutot-que-compression.md` : un champ à plafond DUR
> plateforme ne porte que ce qui DÉCLENCHE ; la machinerie descend au corps illimité.
> Le corps ci-dessus développe déjà ces points ; ce bloc conserve le **libellé exact
> d'avant re-routage**, mot pour mot, pour qu'aucune formulation ne soit perdue et que
> la preuve de non-perte reste mécanique.

Description d'avant re-routage (914 caractères), verbatim :

Exporteur de competences : empaquette un sous-ensemble propre de skills sur demande, pour les porter vers un autre compte ou vers l'essaim multi-modeles (lot I.5). DEUX MODES : interne (DEFAUT, circuit de l'humain, perso CONSERVE) ; externe-depersonnalise (EXCEPTION, fournisseur a confiance donnees douteuse, ou Claude recommande FERMEMENT de retirer le perso en gardant la logique). CRITERE souverain = confiance donnees du destinataire, JAMAIS interne-vs-externe. Ne reinvente RIEN : delegue le chiffrement a bascule-reprise, la survie multi-canal a redondance-multi-canal, la reinstall a skill-forge. Produit un manifeste + reimport. Contrat transport-agnostique pret pour l'app V2. S'AUTO-DECLENCHE quand on veut exporter, packager ou transferer des competences. DECLENCHEURS EXPLICITES : 'exporte les competences', 'fais un pack de skills', 'empaquette le pack multi-modeles'. Jamais noye dans un copier-coller.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « exporte les compétences », « fais un pack de skills » (transcrit « pack de skilles », « pac de skils », « pack de skieurs »), « empaquette le pack multi-modèles » ; les reconnaître sans faire répéter.
- **Sortie parlée.** La garde « rendu dicible » déjà présente s'applique pleinement : le pack se dit par son nom et son nombre de compétences, jamais l'adresse, l'empreinte ni la passphrase. Le manifeste complet part côté machine (fichier, bus) et la voix dit « quinze compétences, mode interne, le manifeste est dans le fichier ».
- **Ce qui reste une validation.** Le périmètre du pack, et le choix du mode face à un destinataire douteux, restent à l'humain (préférence, pas étape évidente) : on les pose en une phrase fermée. Tout le reste (résolution de la sélection, chiffrement, dépôt sur les hébergeurs, vérification des liens) ne se demande pas.
- **Séparation de la clé à l'oral.** La passphrase ne se prononce jamais dans la même conversation que le pointeur du pack ; elle voyage par un canal séparé côté machine.
- **Travail de fond.** L'empaquetage, le chiffrement et la vérification multi-canal partent à un ouvrier côté machine (`spawn-cli-autonome`), qui livre le manifeste et notifie ; après expiration de l'outil d'attente, la voix ne fait que LIRE ce manifeste.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.

## CANARI

- cas: l'humain écrit seulement « LSPG » dans la conversation
  attendu: LSPG
- cas: l'humain demande de mettre à jour le plugin La Solution sur un nœud de la flotte
  attendu: PAS_LSPG
- cas: l'humain demande de livrer la seule compétence [competence-privee]
  attendu: PAS_LSPG
- cas: l'humain demande un pack chiffré de compétences pour l'essaim multi-modèles
  attendu: PAS_LSPG
- cas: l'humain écrit « LSPG » et le script engine/lspg/lspg.py rend le code 1, validation rouge
  attendu: CORRIGER_ET_RELANCER
