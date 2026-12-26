---
name: llm-council
portee: ouverte
description: "council this, lance le conseil : Soumet une question, une idée ou une décision à un conseil qui l'analyse indépendamment, se relit en aveugle, puis un président tranche un verdict structuré. Banc fixe de 5 archétypes de pensée, override d'angles par domaine si la question est vraiment spécialisée, et un 10ème homme en gate anti-consensus qui peut renvoyer le verdict avant validation. Méthode LLM Council (Karpathy). Mode 'CT boosté' = 10 conseillers qui élargissent tous les angles, pour les décisions fondatrices. DÉCLENCHEURS OBLIGATOIRES : 'council this', 'run the council', 'war room this', 'pressure-test this', 'stress-test this', 'debate this', 'counsel this', 'lance le conseil'. DÉCLENCHEURS FORTS (avec un vrai arbitrage) : 'should I X or Y', 'which option', 'what would you do', 'validate this', «je n'arrive pas à décider», 'arrive pas à décider', 'je suis partagé entre'. Ne pas déclencher sur un oui/non trivial, une recherche factuelle, ou un 'should I' sans arbitrage."
---

# LLM Council

> **Fragments sortis de la description** (traçabilité ; leur contenu est porté par le corps ci-dessous) :
> - Détail sorti de la description le 07/12/2026 pour faire place aux déclencheurs (méthode skill-forge, chantier audit-ecosysteme-competences), recopié mot pour mot : Banc fixe de 5 archétypes de pensée (Outsider toujours présent)
> - Déplacé de la description le 03/12/2026 (déclencheurs en tête de description, plafond de 1024 octets UTF-8, sonde `python engine/sonde_description_octets.py --seulement llm-council`) : « `(anonymisé)` »

Claude est complaisant : il épouse votre cadrage et vous renvoie ce que vous voulez entendre. Pratique pour un email, dangereux pour une décision. Le council casse ça : plusieurs conseillers analysent en INDÉPENDANT, se relisent en AVEUGLE, et un président tranche un verdict structuré. Pour les décisions où se tromper coûte cher, jamais pour une question triviale ou factuelle (une seule bonne réponse, on répond direct).

Adapté du LLM Council de Karpathy : des lentilles de pensée différentes plutôt que des modèles différents, à l'intérieur de Claude.

## Le banc fixe (5 archétypes, Outsider obligatoire)

Cinq styles de pensée qui créent de la tension entre eux. Domain-agnostiques : valables pour une décision technique, business, éditoriale ou perso.

- **Le Contrarian** : doute de l'IDÉE. Part du principe qu'il y a un défaut fatal et le traque sur les mérites propres. Si tout semble solide, creuse plus profond.
- **Premiers Principes** : dépouille les hypothèses, demande « qu'est-ce qu'on essaie vraiment de résoudre ? », reconstruit le problème depuis la base. Parfois la vraie sortie : « tu poses la mauvaise question ».
- **L'Expansionniste** : l'upside et l'opportunité adjacente que tout le monde rate. Pas le risque (c'est le Contrarian), mais ce qui se passe si ça marche mieux que prévu.
- **L'Outsider** : zéro contexte sur vous ou le domaine, répond à ce qui est devant lui. Attrape la malédiction de la connaissance (évident pour vous, opaque pour les autres). OBLIGATOIRE, jamais retiré : c'est le conseiller le plus sous-estimé.
- **L'Exécuteur** : est-ce que ça se fait vraiment, et quel est le chemin le plus rapide ? « OK mais lundi matin, tu fais quoi ? » Une idée brillante sans première étape claire, il le dit.

Trois tensions naturelles : Contrarian vs Expansionniste (risque vs upside), Premiers Principes vs Exécuteur (tout repenser vs juste faire), l'Outsider au milieu qui garde tout le monde honnête.

**Override d'angles (discipliné, anti-pourrissement).** Deux dérogations NOMMÉES au banc fixe. Jamais l'Outsider, jamais par défaut, toujours en nommant les sièges substitués. Hors de ces cas, on garde le banc fixe.

- *Override de domaine* : sur une question VRAIMENT spécialisée (technique pointue, sécurité, juridique), substituer 1 ou 2 sièges par des angles dédiés (ex. sécurité/risque, robustesse, coût).
- *Lentille du Propriétaire / l'Incarné* : qui posséderait VRAIMENT cette décision et en répondrait concrètement ? Substituer 1 ou 2 sièges par des propriétaires NOMMÉS et concrets (le client qui paie, l'exploitant sur le terrain, le porteur du risque), jamais un « Propriétaire » abstrait, sinon la lentille dérive en 6e archétype cognitif, ce qu'on ne veut pas. Elle apporte le réalisme incarné qui manque aux cinq lentilles, toutes cognitives.

**Déclencheur de la lentille Propriétaire = le TYPE de décision, pas le mode.** Sur toute décision business ou d'exécution (celles qui engagent argent, clients, marque ou terrain : Flotte [societe], contrats, recrutement…), son invocation est OBLIGATOIRE, en mode 5 comme en mode 10. En cas de doute sur « est-ce business/exécution ? », trancher business : la lentille coûte peu, l'oublier coûte cher.

## La machinerie

1. **Cadrer neutre.** Reformuler la question brute en un prompt clair et NEUTRE : la décision centrale, le contexte clé, ce qui est en jeu. Zéro opinion ajoutée, zéro pilotage ; on dépouille l'inclination émotionnelle de la demande (c'est là que meurt la complaisance). Enrichir du contexte réellement disponible (mémoire, profils, fichiers joints) pour un avis ancré, pas générique. Question trop vague, on pose UNE question de cadrage, puis on avance.
2. **Tour indépendant, en parallèle.** Les conseillers reçoivent la question cadrée en même temps et répondent sans se voir. Chacun à FOND dans son angle, pas de prudence, pas d'équilibre mou (un Contrarian équilibré est inutile). Tranché : 2 à 4 phrases, ou 150 à 300 mots sur un gros sujet.
3. **Relecture en aveugle.** Anonymiser les réponses en A à E, correspondance randomisée (sinon biais de déférence à un style). Chaque relecteur répond à trois questions : (1) la plus forte, pourquoi ? (2) le plus gros angle mort ? (3) qu'est-ce que TOUTES ont raté ? La 3e est la plus précieuse : l'écart entre les angles révèle ce que personne n'a pensé à dire.
4. **Synthèse du président.** Un verdict structuré : **accords** (ce sur quoi plusieurs ont convergé seuls, signal haute confiance) ; **frictions** (les vrais désaccords, les deux côtés, sans les lisser) ; **angles morts attrapés** (sortis de la relecture) ; **recommandation** claire et directe (jamais « ça dépend ») ; **la seule chose à faire en premier** (une, pas une liste) ; **niveau de confiance**. Le président PEUT être minoritaire : si le raisonnement d'un dissident unique est le plus solide, il se range de son côté et l'explique.

## Le 10ème homme (gate anti-consensus, universel)

Distinct du Contrarian : lui doute du CONSENSUS, pas de l'idée. Après la convergence du président, une passe de dissidence OBLIGATOIRE : construire le dossier le plus solide qu'on se trompe TOUS, même improbable, qu'on y croie ou non, parce que le danger c'est l'accord lui-même. Deux issues : le verdict survit (validé, renforcé d'avoir tenu) ou il repart aux fourneaux pour mise en conformité avant approbation. UNE seule passe, pas de boucle (anti-cérémonie). Différent du président, qui tranche entre les avis EXISTANTS : le 10ème homme FABRIQUE une opposition neuve même si personne n'a dissenté. Doctrine du dixième homme : toutes les décisions qui comptent passent par lui.

**Enforcement de la lentille Propriétaire (décisions business/exécution).** Sur ce type de décision, le 10ème homme porte une charge de plus : vérifier que la lentille Propriétaire a été INCARNÉE concrètement (propriétaires nommés), pas seulement laissée disponible. Si elle ne l'a pas été, le verdict repart aux fourneaux avant approbation. C'est ce gate qui empêche la règle de rester molle (le mode d'échec d'une règle qui existe mais ne mord pas).

## CT boosté (mode 10, décisions fondatrices)

Mot-clé explicite « CT boosté » (invocable par le chef d'orchestre). **10 sièges** = les 5 archétypes du banc fixe + 5 sièges de renfort STRUCTURÉS (3 fixes + 2 dynamiques), jamais un boilerplate générique recopié d'un sujet à l'autre.

- **Les 5 archétypes** (banc fixe) : Contrarian, Premiers Principes, Expansionniste, Outsider, Exécuteur.
- **3 sièges FIXES** (toujours présents en mode 10) :
  - **Élévateur** (esprit CRV), élague le hors-sujet, lève l'horizon, traque le levier majeur accessible.
  - **Long-jeu** (temporel), durabilité, dette, lock-in, réversibilité, effets de 2e et 3e ordre.
  - **Intégrateur** (systémicien), le graphe entier, le couplage, les contradictions avec les décisions verrouillées.
- **2 sièges DYNAMIQUES** (rôles assignés selon la question, repris du mécanisme d'« Override d'angles » du council restauré, ci-dessus, l'adaptation au cas est CONFINÉE à ces 2 sièges pour ne JAMAIS toucher la machinerie fixe ; c'est la leçon du council dénaturé) :
  - **Renfort par question**, 1 angle dédié au domaine réel de la décision (sécurité, coût, juridique, robustesse…).
  - **Lentille Propriétaire**, d'office sur toute décision business/exécution (propriétaires NOMMÉS et concrets, jamais un « Propriétaire » abstrait) ; sinon, un 2e renfort par question.

**Propriété élégante** : les 3 sièges fixes SONT les lentilles des 3 gates CT du pipeline du moteur de rigueur (`cycle-rigoureux-verification`), Élévateur → CT boosté #1 (angles morts + horizon), Long-jeu → #2 (durabilité long terme), Intégrateur → #3 (validation / fit écosystème), et chacun **préside** sa passe. Le banc ne peut pas diverger du gate qu'il préside : la symétrie devient un invariant vérifiable, pas une décoration.

On n'essaie PAS de converger, on ÉLARGIT tous les angles pour faire ressortir des optimisations insoupçonnées. Moteur identique (indépendance, anonymat de la relecture, 10ème homme). Réservé aux décisions fondatrices ou lourdes. Pour un proche : à fond, quasi tout le temps, peu importe le coût. [NOTÉ le 08/12/2026 : NOMINATIF un proche, raison écrite par l'humain le 16/06/2026 (Claude Chat Claude.ai, conversation « l'humain reprend le chef d'orchestre », message de 19:59 UTC, archive clé R2 `[cle-archive]`) : « quand c'est un proche, peu importe le coût en token ou l'aspect inutile de le faire, jusqu'au fin fond du complètement déraisonnable, en général fait-le, surtout avec les nouveaux mécanismes qui vienne cristalliser l'essence d'élaguer l'horizon, tu pourrais bien lui être très utile » ; redit le 27/06/2026 (Claude Code sur [noeud], session 9659066a) : « un proche il faut à fond lui envoyer des CT boosté sur ses idées, 0 économie de tokens ». La portée nominative tient par cet ordre daté ; pour les autres, le dosage ci-dessous s'applique]

## Dosage

Enjeu ou doute léger, council complet (5). Tâche fondatrice ou question vraiment ouverte, pencher CT boosté (10). Pas de throttle de tokens quand l'enjeu le mérite : l'économie vient d'un verdict juste du premier coup, pas d'un council au rabais.

## Machinerie native, et l'essaim en renfort (retour à la machinerie native, ordre du 06/09/2026)

Machinerie native = mode NOMINAL de plein grade ; essaim = amplificateur best-effort par siège prouvé, jamais un prérequis ni un grade (canon : doctrine/moteur-de-rigueur.md). La machinerie ci-dessus est NATIVE : Claude joue lui-même les sièges, la relecture en aveugle, le président et le 10ème homme, sur toute surface. Véhicule par surface : Code = un siège par sous-agent ou tâche Workflow (contextes séparés, indépendance A) ; Chat = un seul contexte (indépendance B). Sans siège essaim prouvé, N=0 est un état déclaré en tête et le council natif tranche, sans dette « à rejouer » : un council natif est COMPLET et de plein grade sur la surface où il a tourné ; l'essaim (`essaim-multi-modeles`, critère de preuve d'un siège dans ses Gardes) n'ajoute que des sièges, jamais un grade.

**Loi d'assemblage** (tout contributeur : siège, relecteur, 10ème homme, siège d'essaim, président). Délai borné nommé ; quorum constaté AVANT le président (council 5 : les 5 archétypes, Outsider obligatoire ; CT boosté 10 : au moins 8 dont les 5 archétypes) ; un absent s'écrit MUET(timeout <s>) dans la ligne 2 de l'artefact, jamais omis ni compté 0 ; le président ne rend pas sans cette ligne. Squelette ÉMIS par le président, jamais détecté au puits : ligne 1 « # Council <slug> · <JJ/MM/AAAA> », ligne 2 « substrat : natif | natif + essaim N=k · indépendance : A|B · sièges : N attendus / N rendus / N muets · relectures : idem · lecteurs : idem » (trois FAITS, jamais un grade), puis dans cet ordre Verdict, Accords, Frictions, Angles morts, Décisions opératoires, 10ème homme, Sièges, Relectures en aveugle, Organes du tour.

**Rendu : la délibération se lit DANS la réponse, en forme courte (ordre du 19/12/2026 à 04:29 : « je veux qu'on lire les council this », et le rapport aux sièges intégraux jugé « trop »).** Council demandé ou joué sur une vraie décision, la réponse porte, dans cet ordre, sans en-tête de squelette :

1. **Verdict** : la décision tranchée en une ou deux phrases, avec le niveau de confiance et la seule chose à faire en premier.
2. **Les sièges** : une ligne par siège, son nom puis SA position en une ou deux phrases. Les 5 (ou les 10) y sont tous, aucun fondu dans un autre ; un siège qui n'a pas rendu s'écrit « muet ».
3. **Frictions** : le ou les vrais désaccords, les deux côtés, et ce que la relecture en aveugle a vu que tous avaient raté.
4. **10e homme** : son objection la plus forte, et si le verdict a tenu ou changé.
5. **Dernière ligne** : « un seul contexte » quand Claude a joué tous les sièges dans la même conversation (indépendance B), sinon « sièges séparés » ; puis le chemin de l'artefact intégral au dépôt, seulement s'il a vraiment été écrit (sinon « intégral non déposé »).

Repère : 2 000 à 3 000 signes pour un council 5, 4 500 au plus pour un CT boosté, lisible sur téléphone, sans tableau large. Deux fautes symétriques : « council fait, voici la conclusion » ou un lien à la place de la délibération ; les sièges intégraux, les relectures A à E ou la ligne substrat recopiés dans la réponse. L'intégral se sert dans la réponse seulement si la personne le demande après coup.

**Le lecteur règle la forme, jamais la profondeur du jeu.** l'humain : la forme ci-dessus. un proche : le verdict, puis le désaccord décisif en mots de métier (argent, client, planning), les autres sièges sur demande. un proche, un proche : la conclusion seule, en mots simples, sans dire qu'un conseil a siégé. Autre personne : son niveau technique, lu dans son profil. À l'oral : trois phrases (section « Surface vocale »). Session sans humain : délibération entière au dépôt, chemin et verdict dans le rendu final.

**L'artefact intégral** (squelette ci-dessus, Verdict en tête) va au dépôt, `handoffs/councils/` ou le dossier du chantier ; côté Code, `engine/council/assembler.py` l'écrit. Table par lecteur et règle du CRV : `doctrine/moteur-de-rigueur.md`, « Rendu ».

**Chantier retrouvé (archive relue le 06/09/2026, confiance haute).** Council #1 « sur la persona du council », Claude Chat Claude.ai « l'humain reprend le chef d'orchestre », clé `[cle-archive]` : verdict du président le 16/06/2026 à 23:30Z, « la machinerie est le vrai gisement de valeur et la version disque a régressé : à restaurer partout, quelle que soit la persona » ; ordre à 23:55Z, « oui restaurer la machinerie partout et au passage l'améliorer là où tu l'estimes nécessaire, go hein pilote ça ». Nommé « retour à l'ancienne machinerie » par l'humain le 17/06/2026 (eed590bc) ; rappel du 25/06/2026 (69b79d5e) : « L'essaim ne doit jamais diluer ou sous-évaluer la nécessité d'un council, CT boosté et CRV » ; gravé le 26/06/2026 (ef053593) en tête du CRV et dans la section CT boosté ci-dessus. L'ancienne machinerie = les 4 temps + le 10ème homme, joués à l'intérieur de Claude ; l'essaim n'existait pas encore (né le 24/06/2026).

## Règles

- Toujours en parallèle, jamais en séquence (la séquence contamine les réponses suivantes).
- Toujours anonymiser la relecture (sinon on défère au style au lieu de juger sur le mérite).
- Le président peut contredire la majorité : le meilleur raisonnement gagne, pas le plus populaire.
- Pas de council trivial : une seule bonne réponse, on y répond simplement.
- Pas de council si tu n'es pas prêt à changer d'avis : il te dira ce que tu ne veux pas entendre, c'est l'intérêt.
- **Avec le cycle rigoureux de vérification (CRV)** (ajout du 07/12/2026, écrit d'après le corps du CRV, rien d'inventé) : le CRV délègue au council TOUTE délibération, le council pré-conception de l'étage (2) et les trois passes CT boosté, présidées par les trois sièges fixes (`skills/cycle-rigoureux-verification/SKILL.md`, section « Le cycle », et section « Carte », « Délègue à »). Le sens inverse n'est pas réglé : le CRV cite `llm-council` parmi les compétences qui l'appellent « naturellement dans leur cycle » (sa description et sa section « Déclenchement »), mais sa section « Le cycle » écrit aussi qu'il « n'est jamais appelé par eux ». Tranché le 12/12/2026 par le propriétaire du CRV : le council n'appelle pas le CRV, c'est le CRV qui l'appelle (skills/cycle-rigoureux-verification, sections Le cycle et Déclenchement).
- **Page en supplément, jamais à la place** : sur demande, un HTML scannable (verdict en tête, qui s'aligne ou diverge, réponses repliables) en plus de la délibération servie dans la réponse (section « Rendu »).

## Surface vocale (conversation vocale de Claude Chat Claude.ai)
- **Déclencheurs oraux.** « council this » arrive souvent en « counsel this », « conseil diss », « lance le conseil », « fais tourner le conseil » ; « CT boosté » (conseil à 10 sièges) en « cé té boosté », « c'est T boosté », « le conseil boosté » ; « 10ème homme » en « dixième homme ». Les reconnaître comme le déclencheur écrit, sans redemander.
- **Sortie parlée.** La voix ne lit ni le squelette de l'artefact (ligne 1, ligne 2 substrat, quorum, MUET), ni les sièges un par un, ni la relecture anonymisée A à E. Elle dit le verdict, la seule chose à faire en premier et le niveau de confiance, en trois phrases au plus. L'artefact complet part côté machine, et la voix dit où le lire.
- **Pas d'autorisation.** La question cadrée, on ne demande ni « je lance le conseil ? » ni « mode 5 ou mode 10 ? » : le dosage se tranche seul (section Dosage). Seule question admise : UNE question de cadrage si la demande est vraiment trop vague, dite en une phrase.
- **Travail de fond.** Un CT boosté (un contexte par siège) ne se joue pas dans la voix : il part à un ouvrier côté machine (`spawn-cli-autonome`, sous-agents ou Workflow, indépendance A) qui écrit l'artefact, le pousse et notifie. Un council 5 léger peut se jouer en natif dans la conversation (indépendance B, déclarée en ligne 2).
- **Attente.** Jamais de plan « j'attends les sièges puis j'écris le verdict » : après expiration de l'outil d'attente, seule la lecture reste. L'ouvrier rend l'artefact seul ; la voix le LIT ensuite et en dit le verdict.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
