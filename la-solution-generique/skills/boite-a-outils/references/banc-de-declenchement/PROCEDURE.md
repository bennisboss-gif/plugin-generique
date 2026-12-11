---
name: banc-de-declenchement
portee: ouverte
description: "Banc de mesure du DÉCLENCHEMENT d'une compétence : batterie de requêtes étiquetées (doit déclencher / ne doit pas), rejouée en plusieurs passes, taux au seuil 0.5, vrais déclenchements distingués des collisions entre sœurs. Recette, juges, variantes d'exécution et garde souveraine : au CORPS. Le banc donne un SIGNAL pré-prod, jamais une vérité ; seules des instances fraîches sont de grade prod. S'AUTO-DÉCLENCHE quand skill-check ou skill-forge doivent mesurer un déclenchement avant livraison structurelle. DÉCLENCHEURS : 'banc de déclenchement', 'teste le déclenchement', 'passe la batterie'. Jamais si noyé dans un copier-coller. COMPOSE : skill-check décide, skill-forge livre, canari-haiku mesure l'EXÉCUTION."
---

# Banc de déclenchement

Banc de mesure du déclenchement, récolté du moteur empirique de skill-creator (`run_eval`). Il mesure si la **description** d'une compétence la fait bien déclencher sur les bons signaux et rester inerte sur les autres. C'est un outil de la famille gouvernance, appelé par **skill-check** (réflexe de conception/affûtage) et **skill-forge** (garde avant livraison structurelle). Il ne décide pas (skill-check), ne livre pas (skill-forge), ne remplace pas la rigueur générale (CRV) : il fournit la MESURE de déclenchement, là où le reste la jugeait à l'œil.

## Ce qu'il fait, en une phrase

Au lieu d'estimer « ça devrait déclencher », on MESURE : une batterie de requêtes étiquetées, rejouée plusieurs fois, un taux, un verdict.

## La batterie

Format : liste de cas `{requête, doit_déclencher: oui/non}`. Trois familles à couvrir pour chaque compétence jaugée :

1. **POSITIFS** : les déclencheurs explicites, plus des phrasings naturels variés qui devraient l'activer (les vraies formulations de l'utilisateur, pas juste les mots-clés).
2. **NÉGATIFS distracteurs** : sujets adjacents qui ne doivent PAS l'activer, plus le cas « noyé dans un copier-coller » (un déclencheur au milieu d'un bloc collé reste inerte). C'est la garde anti-faux-positif de tout l'écosystème : elle se mesure ici.
3. **COLLISIONS** : phrasings qui pourraient tirer une compétence SŒUR à tort (ex. un « skill check » qui réveillerait skill-forge ; `[competence-privee]` qui tirerait sur du darija ; un signal d'identité qui chargerait le mauvais profil). On vérifie que SEULE la bonne tire.

Une batterie vit avec sa compétence (régénérable), pas en archive figée : elle se complète au fil des ratés de déclenchement réels.

## Classe OBLIGATOIRE : les collisions de la LANGUE (greffe 01/08/26)

Les négatifs d'une batterie testent presque toujours le **SENS** : le cas voisin, le distracteur,
le « noyé dans un copier-coller ». Il manque une classe, et son absence a coûté un faux positif en
production moins d'une heure après un déploiement : un détecteur lexical ne lit pas du sens, il lit
des **caractères**, et le français est plein de suites de caractères qui portent deux fonctions.

Cas fondateur, mesuré : un motif de permission écrit `\bpuis[-\s]je\b` a lu la conjonction « puis
je déploie » (= *ensuite je*) comme l'interrogatif inversé « puis-je » (= *ai-je le droit de*). Six
classes de négatifs de sens étaient présentes, aucune ne pouvait l'attraper. Et la parade existait
déjà ailleurs dans l'arsenal, sous forme de garde particulière contre l'homographe « grave » (verbe
contre adjectif) : une garde écrite pour UN mot ne protège pas le mot suivant.

**Pour chaque motif déclencheur, avant de livrer, chercher :**

- son **homographe** (`grave` verbe / adjectif, `sonde` nom / verbe, `mesure` nom / verbe) ;
- sa forme **conjuguée ou fléchie** qui change de fonction (`suis` être / suivre) ;
- son emploi comme **conjonction, adverbe ou préposition** (`puis`, `car`, `or`, `point`) ;
- l'**élision et le trait d'union** : un interrogatif inversé français est TOUJOURS trait d'union
  (`dois-je`, `puis-je`, `veux-tu`, `est-ce`). Tolérer l'espace dans un motif qui vise l'inversion
  est un faux positif garanti ; exiger le trait est gratuit et sans faux négatif.

Deux gardes qui vont avec :

- **Le corpus de contrôle doit être de la même NATURE que la surface visée.** Un zéro faux positif
  obtenu sur des libellés courts ne dit rien d'un détecteur qui lira de la prose. Le zéro sur la
  mauvaise population rassure exactement autant qu'un vrai.
- **Le banc doit ROUGIR sur la version d'avant**, et sur ces cas-là précisément : si les nouveaux
  cas passent aussi avec l'ancien motif, ils ne testent pas le correctif.

Détail et mesures : `lessons/2026-08-01-un-banc-lexical-doit-porter-les-collisions-de-la-langue.md`.

## Le protocole de jugement, deux modes

### Mode recette (Claude exécute, zéro clé), défaut maintenant

Claude joue la couche de routage face à la liste COMPLÈTE des compétences exposées dans la session, requête par requête : pour chaque cas, déciderait-il d'activer cette compétence, et elle seule ? Rejouer en N passes (3 par défaut) pour capter la variance. Tourne en claude.ai, aucune infra.

- **Fenêtre du listing.** Le listing ne montre pas la description entière : il la coupe (fenêtre relevée le 07/12/2026 dans Claude Chat Claude.ai avec 8 plugins, plancher de garde `FENETRE = 30` dans `engine/tetes_descriptions.py` ; `state/audit-ecosysteme-competences.md`, section 20.1), et le Claude Code CLI liste des compétences par leur nom seul (`~/.claude/CLAUDE.md`, puce « Un skill listé nom-seul »). En recette, juger donc AUSSI sur la tête visible dans la fenêtre et sur le nom, pas seulement sur la description entière : sinon le banc surestime le déclenchement réel.

### Mode programmatique (régénérable-sur-demande), pour un environnement d'exécution

Le script d'origine, à RÉGÉNÉRER d'ici le jour où il y a un runtime (Claude Code, ou la passerelle BYOK de la flotte). [CORRIGÉ le 07/12/2026 : le runtime existe, Claude Code CLI tourne sur [noeud], [noeud] et [noeud] (`doctrine/carte-machines-surfaces.md`, codes `CCLI-*`) et la passerelle LiteLLM `:4000` sur [noeud] et [noeud] (`doctrine/local-first.md` ; `engine/jauge/jauge-calibration.md`, G11 LOCAL-FIRST LLM) ; un banc de grade prod a déjà tourné par `claude -p` (`work/factures-societe-societe/banc_declenchement_prod.py`, commit 260e65ece du 23/09/2026) ; la recette reste la source du script générique] Recette de régénération, gravée pour ne pas reperdre le savoir-faire récolté :

- Pour chaque requête, écrire un fichier de commande temporaire dans `.claude/commands/<nom>.md` portant la description (en bloc YAML, pour ne pas casser sur les guillemets), afin que la compétence apparaisse dans la liste exposée d'une instance FRAÎCHE.
- Lancer `claude -p "<requête>" --output-format stream-json --verbose --include-partial-messages` (avec `--model` pour fixer le juge).
- Détecter le déclenchement en lisant le flux : un `content_block_start` de type `tool_use` nommé `Skill` ou `Read` dont l'entrée accumulée contient le nom de la compétence = déclenché ; un autre outil en premier = non déclenché.
- N passes par requête en parallèle (`ProcessPoolExecutor`), retirer le fichier de commande à la fin de chaque passe (jamais de résidu dans `.claude/commands`).
- **Organe chef d'orchestre.** Une instance lancée DANS le dépôt passe par le hook UserPromptSubmit `engine/chef_orchestre_guard.py` (`.claude/settings.json`, temps « amont »), qui nomme les compétences dont les déclencheurs déclarés collent à la demande : la mesure porte alors sur la description PLUS l'organe. Le dire dans le résultat ; pour isoler la description, lancer hors du dépôt (le banc de `work/factures-societe-societe/banc_declenchement_prod.py` tourne dans un dossier temporaire) ou jouer les deux variantes, avec et sans organe.
- **Squelette existant.** `mcp-server-agir/tests/mesure-froid-claude.py` lance déjà `claude -p` en stream-json et horodate chaque ligne du flux (premier jeton, premier appel d'outil) : base de la latence ci-dessous, à reprendre plutôt qu'à réécrire.

Le programmatique est la mesure de grade prod (instances fraîches), pas un doublon de la recette : c'est l'autre versant du même banc.

## Doctrine de score

- **Taux** = passes déclenchées / passes totales.
- Cas POSITIF : réussi si taux ≥ 0.5. Cas NÉGATIF : réussi si taux < 0.5.
- **Variance** : rapporter moyenne et dispersion sur les N passes. Un cas à 50/50 est INSTABLE : le signaler, jamais le trancher en silence.
- **Comparaison avec / sans** la compétence quand c'est sa VALEUR qu'on jauge (le delta de déclenchement qu'elle apporte). Pour le déclenchement pur, le couple décisif est : la compétence seule (positifs) face à ses collisions (négatifs sœurs).
- **Sortie** : une ligne par cas `{requête, attendu, taux, verdict, coût-tokens, latence, erreur?}` (les trois dernières colonnes seulement en mode programmatique), un résumé `passé/total` + les agrégats coût / latence / taux d'erreur, et la liste des cas instables à traiter en priorité. En A/B : un bloc DELTA v(N) vs v(N-1) par axe (voir plus bas).

## Métriques objectives : le juge avant la batterie (greffe)

Le taux de déclenchement dit SI la description tire au bon moment ; il ne dit pas ce qu'elle COÛTE ni si elle est FIABLE. Pour servir de juge objectif avant la batterie de tests (et arbitrer chaque greffe par A/B, ci-dessous), le banc mesure trois métriques de plus, à côté du taux.

**Honnêteté de mode (garde dure).** Coût-tokens et latence n'ont de sens qu'en mode PROGRAMMATIQUE : instances fraîches, `claude -p`, flux stream-json qui porte l'`usage` et l'horloge. En mode recette, le juge est couplé au système jugé et tout vit dans une seule conversation : un coût ou une latence par cas n'y est pas mesurable proprement. Ne jamais en fabriquer un chiffre en recette.

- **Coût-tokens** (programmatique). Par cas et par variante : les tokens consommés pour ATTEINDRE la décision de routage (input description + system + requête ; output jusqu'au premier `tool_use`), lus dans le champ `usage` du flux stream-json. Pourquoi ça compte : une description est rechargée à CHAQUE invocation ; chaque token y pèse en permanence, pas une fois. Le coût-tokens d'une description est donc un levier objectif (compose avec `save-tokens` et le noyau Budget d'attention : un réflexe ne mérite l'always-on que net-neutre ou plus petit). Rapporter le coût MOYEN par cas et le total batterie.
- **Latence** (programmatique). Horloge murale jusqu'à la première décision d'outil (time-to-first-tool) et durée totale du cas. Une description plus lourde ralentit le routage. Rapporter la MÉDIANE + la dispersion, jamais la seule moyenne : la latence a des queues qui mentent à la moyenne.
- **Taux d'erreur** (les DEUX modes). Un cas peut ÉCHOUER sans être un « non-déclenchement » : run qui crashe, timeout, flux illisible ou tronqué, juge incapable de trancher. C'est une ERREUR, pas un négatif. Règle dure : un cas erroné est EXCLU du taux de déclenchement (numérateur ET dénominateur) et compté à part = passes erronées / passes totales. Conflater erreur et non-déclenchement empoisonne le taux ; cette séparation est une correction de JUSTESSE, pas un ornement. Si toutes les passes d'un cas errent, son taux est INDÉFINI (pas 0) : le signaler, ne pas le lire comme un échec de déclenchement. Un taux d'erreur non négligeable INVALIDE la passe : on la rejoue, on ne lit jamais un taux assis sur des runs cassés.

## A/B version N vs N-1 : arbitrer chaque greffe objectivement (greffe)

Le couple « avec / sans la compétence » mesure la VALEUR d'une compétence. Le couple « v(N) vs v(N-1) » mesure l'EFFET d'un CHANGEMENT de sa description : c'est le juge objectif d'une convergence ou d'un affûtage, où chaque greffe sur un corps se valide contre sa version d'AVANT la greffe. (Pour une compétence NEUVE, il n'y a pas de N-1 : le couple pertinent reste « avec / sans ».)

Protocole (programmatique, instances fraîches ; en recette ce n'est qu'un signal d'orientation) :
- Geler la MÊME batterie (mêmes cas positifs / négatifs / collisions) pour les deux versions. Un A/B n'est honnête que si SEULE la description change ; la batterie, le juge (`--model`) et le nombre de passes sont identiques des deux côtés.
- v(N-1) = la description AVANT la greffe ; v(N) = après. Jouer la batterie sur les deux, collecter pour chacune : taux par cas, taux global passé/total, coût-tokens, latence, taux d'erreur.
- Sortir un DELTA par axe : Δtaux (positifs ET négatifs ET collisions SÉPARÉS, jamais agrégés en un seul chiffre qui masque une régression sur les sœurs), Δcoût, Δlatence, Δerreur.

**Règle de décision (garde de non-régression).** Une greffe n'est RETENUE que si v(N) ne régresse AUCUN des taux (positifs gardés ; négatifs et collisions pas dégradés) ET que le surcoût tokens / latence est assumé au regard du gain. Une amélioration de déclenchement payée par une nouvelle collision sœur = REJET ou re-travail, jamais un merge silencieux (cohérent avec la garde anti-faux-positif de l'écosystème). Sur instances recette, le delta est un SIGNAL pré-prod d'orientation, pas un verdict : l'étiqueter comme tel.

## Garde souveraine : signal pré-prod, jamais vérité (cycle rigoureux de vérification, CRV, appliqué à soi)

En mode recette, le juge (Claude) est COUPLÉ au système jugé (le routeur, Claude). La recette donne donc un SIGNAL pré-prod fort, PAS une vérité indépendante. La seule mesure de grade prod, ce sont des instances FRAÎCHES (le programmatique). Conséquences fermes :

- Étiqueter TOUT résultat : « signal pré-prod (recette) » ou « mesuré-prod (instances fraîches) ».
- Ne JAMAIS présenter un signal recette comme « vérifié ». C'est la garde même du cycle rigoureux de vérification (CRV) (« ne pas faire passer pour vérifié ce qui exige la prod »), appliquée au banc lui-même.
- Les métriques greffées suivent la MÊME discipline : coût-tokens et latence sont programmatiques par nature (jamais un chiffre en recette) ; le taux d'erreur vaut dans les deux modes ; tout delta A/B porte l'étiquette de grade de la mesure dont il est tiré.

## Le juge = famille Claude

- **Maintenant** : Sonnet, zéro clé (Claude exécute la recette en conversation). [CORRIGÉ le 07/12/2026 : en recette, le juge est le modèle de la session (mode recette ci-dessus), aujourd'hui Opus 5.5 ou Fable 5.2 ; Sonnet se fixe en programmatique par `--model` ; barreaux courants : `doctrine/contraires-supersedes.json`, entrée `routeur-generation-courante-2026-12-07`]
- **Cran au-dessus** : Opus, plus aligné sur le routeur de prod, quand l'enjeu le mérite.
- **Horizon lointain** : juges multi-modèles via la passerelle BYOK de la flotte (LiteLLM/OpenRouter), pour une mesure vraiment indépendante du modèle. [CORRIGÉ le 07/12/2026 : la passerelle existe, LiteLLM `:4000` sur [noeud] et [noeud] (`doctrine/local-first.md` ; `engine/jauge/jauge-calibration.md`, G11 LOCAL-FIRST LLM) ; ce qui reste à faire, c'est le banc multi-modèles lui-même, aucun script ne le porte à ce jour]

## Comment les deux points d'insertion l'appellent

- **skill-check (réflexe)** : à l'affûtage ou à la conception d'une compétence, après la lecture des corps (cohérence globale) et avant livraison, MESURER le déclenchement de la description retenue au lieu de l'estimer. Itérer la description jusqu'à ce que positifs et négatifs passent.
- **skill-forge (garde avant livraison structurelle)** : au chokepoint de livraison, pour toute touche STRUCTURELLE (création / refonte / renommage / périmètre), exiger qu'un signal de banc existe (réutiliser celui que le réflexe vient de produire, ou le lancer là), étiqueté pré-prod. Dicos exemptés, même carve-out que le routage de description et la cohérence globale.
- **Garde haiku-capable, en amont.** `state/haiku-capable-gate.md` (section « LE GATE ») place le garde haiku-capable AVANT le banc : une compétence qui ne le passe pas ne part pas au banc ; le câblage dans banc-de-declenchement y figure au reste à faire (point 2).

## Régénérabilité

Cette recette EST la source. Le script programmatique se régénère d'ici, comme `Invoke-W11RefImage.ps1` se régénère du `dossier-parc`. Rien à persister tant qu'il n'y a pas de runtime : la machinerie tient dans ce fichier. [CORRIGÉ le 07/12/2026 : le runtime existe (Claude Code CLI sur [noeud], [noeud] et [noeud] ; passerelle LiteLLM, `doctrine/local-first.md`) ; aucun script générique n'est persisté, la recette ci-dessus reste la source, un banc dédié vit dans `work/factures-societe-societe/banc_declenchement_prod.py`]

## Garde anti-faux-positif et non-double

Ne se déclenche pas sur ses propres termes noyés dans un bloc collé. N'est pas un auditeur de compétences (skill-check), ni un livreur (skill-forge), ni la rigueur générale pré-prod (CRV) : il porte la seule MESURE de déclenchement que ces trois utilisent.

## Descente de la description vers le corps (08/08/2026)

> Re-routage sous `doctrine/routage-plutot-que-compression.md` : un champ a plafond DUR
> plateforme ne porte que ce qui DECLENCHE ; la machinerie descend au corps illimite.
> Le corps ci-dessus developpe deja ces points ; ce bloc conserve le **libelle exact
> d'avant re-routage**, mot pour mot, pour qu'aucune formulation ne soit perdue et que
> la preuve de non-perte reste mecanique.

Description d'avant re-routage (966 caracteres), verbatim :

Banc de mesure du déclenchement des compétences, récolté du moteur de skill-creator. Sur une compétence à jauger : batterie de requêtes étiquetées (doit déclencher / ne doit pas), rejouée en plusieurs passes, taux au seuil 0.5, vrais déclenchements distingués des collisions entre compétences sœurs. Juge = famille Claude : recette exécutée par Claude en conversation (zéro clé, défaut), script claude -p régénérable pour un runtime, Opus au-dessus, multi-modèles BYOK à l'horizon. GARDE SOUVERAINE (CRV appliqué à soi) : la recette donne un SIGNAL pré-prod, jamais une vérité ; seules des instances fraîches sont de grade prod. S'AUTO-DÉCLENCHE quand skill-check (réflexe) ou skill-forge (garde avant livraison structurelle) doivent mesurer un déclenchement. DÉCLENCHEURS EXPLICITES : 'banc de déclenchement', 'teste le déclenchement', 'passe la batterie'. Jamais si noyé dans un copier-coller. COMPOSE : skill-check décide, skill-forge livre, CRV porte la rigueur.

## Un faux tir se mesure par le code de l'organe (08/12/2026)

Avant de corriger un déclencheur pour faux tirs, rejouer les demandes réelles par le code de l'organe lui-même : importer `engine/chef_orchestre_guard.py` et appeler `_segments` puis `_mord`, ou lancer `python engine/chef_orchestre_guard.py --mesure <transcripts>`, jamais une découpe réécrite. Le compte sur le texte entier dit combien de demandes contiennent le motif, pas combien de fois il tire. Mesure du 08/12/2026 sur [noeud] : 'où est' paraît 132 fois sur 7 464 demandes, et tire 4 fois sur 4 635 demandes humaines, 4 faux, 0 juste. Chaque tir réel se classe à la main (juste ou faux) ; un déclencheur se corrige sur ce classement, PERDUES 0 au contrat (`engine/chef_orchestre_contrat_skills.py --garde <ref>`). Leçon : `lessons/2026-12-08-un-faux-tir-se-mesure-par-le-code-de-l-organe.md`.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Classe de batterie propre à la voix : les TRANSCRIPTIONS PHONÉTIQUES.** Une compétence atteignable en vocal reçoit ses déclencheurs déformés par la transcription (« SK bro », « escabro », « skill tchèque » pour skill-check ; « donne-moi la solution » sans la casse de LA Solution). Pour elle, la batterie ajoute deux familles : des POSITIFS phonétiques (le déclencheur tel qu'une transcription le rend) et des COLLISIONS phonétiques (deux sigles qui sonnent pareil, comme « a bé gé » et « a bé ji » pour les deux pancartes d'accueil). Même garde que les collisions de la langue : le banc doit rougir sur une description qui ignore ces formes.
- **Déclencheurs oraux.** « banc de déclenchement », « teste le déclenchement », « passe la batterie » se disent tels quels ; « banc » peut sortir « ban » ou « bon » à la transcription, le reconnaître au contexte (une compétence nommée).
- **Sortie.** Le tableau par cas, les taux et les agrégats ne se lisent jamais : ils partent côté machine (fichier de résultat, pavé). La voix dit le verdict en une phrase (« dix-huit cas sur vingt passent, deux instables sur les collisions ») et précise toujours l'étiquette de grade en mots (« signal de pré-production, pas une mesure de production »).
- **Zéro autorisation.** Lancer la batterie demandée ne se confirme pas.
- **Travail de fond.** Une batterie en N passes, et a fortiori le mode programmatique sur instances fraîches, part à un ouvrier côté machine (`spawn-cli-autonome`) qui écrit le résultat et notifie ; jamais « j'attends la fin des passes puis j'écris le rapport » (après expiration de l'outil d'attente, lecture seule).

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
