# essaim-multi-modeles : historique

Lignes retirées ou réécrites du corps `skills/essaim-multi-modeles/SKILL.md`, gardées mot pour mot pour le retour arrière. À ouvrir pour retrouver une formulation d'origine ; la règle en vigueur reste dans le corps.

## Noms d'application réécrits (07/12/2026, audit du lot 2, constat A)

« Chat claude.ai » et « Chat » remplacés par le nom officiel « Claude Chat Claude.ai » (CLAUDE.md du dépôt, section « Nommage officiel des applications », ordre du 10/08/2026). Lignes d'origine (commit `d8dc60a99`, lignes 69 et 178) :

```text
**GOUVERNANCE-ESSAIM (arretee par l'humain).** L'unite de l'eventail est le RUN COMPLET : 1 modele = 1 run complet (une reponse entiere, jamais un fragment), PUIS croisement des N runs (etape 2 de la boucle). C'est la granularite de la boucle ci-dessous, gravee ici comme decision de gouvernance nommee. (Rappel infra : un run essaim reel exige un shell atteignable vers une passerelle qui PROUVE ses sieges (session Code sur le noeud elu par engine/fleet/gateway-primary.py, ou pont-agir connecte depuis Chat, qui EST un shell) ; sans shell atteignable, N=0 ; cf. section Materiel + LOCAL-FIRST et engine/fleet/passerelle-litellm/TOPOLOGIE.md.)
- SIEGE PROUVE AVANT TOUT RUN (une sonde de liveliness ne prouve pas un siege : le 06/09/2026, /health/liveliness rendait 200 « I'm alive! » pendant que /v1/models rendait HTTP 500) : un siege essaim est compte seulement si engine/fleet/gateway-primary.py rend 0 (/v1/models 200 ET une completion HTTP 200 a contenu non vide sous 60 s par modele du manifeste) ET si l'identite du modele repondant est PROUVEE, par (i) une requete a repli desarme (fallbacks: [], num_retries: 0) ou (ii) l'en-tete x-litellm-model-id / x-litellm-model-api-base coincidant avec le modele demande. Sans l'une des deux, le siege s'ecrit MUET(identite non prouvee) ; un siege qui ne repond pas s'ecrit MUET(timeout <s>), jamais 0. Aucun siege prouve = ESSAIM_INDISPONIBLE, N=0 declare en tete du verdict, deliberation tenue en natif, de plein grade, jamais differee. N=0 sur toute surface sans shell atteignable ; sur Chat claude.ai, pont-agir connecte EST un shell et la meme regle par siege s'applique. Machinerie native = mode NOMINAL de plein grade ; essaim = amplificateur best-effort par siege prouve, jamais un prerequis ni un grade (canon : doctrine/moteur-de-rigueur.md).
```

## Lignes réécrites en place (07/12/2026, corrections du lot 2 et relecture adverse)

Texte d'origine mot pour mot de chaque ligne que les corrections ont réécrite sans la garder dans le corps (accents remis, nom ou chiffre corrigé, renvoi réparé, jeton posé sur une ligne reformulée). Le commit nommé avant chaque bloc est celui qui a réécrit la ligne ; « relecture » = commit de la relecture adverse du 07/12/2026.

Commit `906098672` :

```text
> mortes. Appel réel sur les 15 modèles : **0 sur 15 répondent** (13 x HTTP 401 authentification,
> `reka` et `gemini-flash` en 429 quota, `cohere` en 500). Ce n'est pas un instrument cassé : les
> codes et les latences diffèrent par fournisseur (0,5 s à 12,3 s), la passerelle a bien routé
> vers chacun. Un 429 dit d'ailleurs que la clé est VALIDE et seulement épuisée.
> l'unique acte que la procuration ne couvre pas (G10 : un secret ne transite jamais par un canal
> archivé ; il se pose dans le coffre local, sans jamais être affiché). Tant que le port 4000 reste
> muet, aucun siege n'est prouve : N=0 (ESSAIM_INDISPONIBLE) et la machinerie native (`llm-council`) tourne seule, de plein grade.
4. ESCALADE SUR DOUTE : modification de fond ou changement de trajectoire du projet ou de l'idee => PROPOSER a l'humain avec un plan d'action concret, ne pas trancher seul.
- ACCORD INTER-JUGES EXIGE : un classement ne vaut que s'il CONVERGE entre plusieurs presidents independants. Convergence = classement robuste, on livre. Divergence = auto-preference ou instabilite chopee -> escalade a l'humain avec plan d'action, on ne livre pas un gagnant fragile.
- LE RUNNER (preuve, pas une croyance) : `essaim_run_v4.py`, archive au depot sous `archives/pj/2026-06-25-essaim_run_v4.py` (stdlib pur, drop-in, ne touche pas `essaim_run.py`) genere les reponses UNE fois, anonymise le pool, le fait juger par plusieurs presidents -> verdict de convergence. MAXE = 8 candidats / 5 presidents. Regle codee AVANT le 03/08 : un president n'est jamais dans le pool qu'il note, sinon alerte. Regle codee DEPUIS : un president PEUT etre dans le pool qu'il note, et le runner pondere a 0,5 le vote qu'il porte sur sa propre entree, en le tracant dans la sortie. Le runner qui applique encore l'ancienne regle est PERIME et se signale comme tel.
- POURQUOI HETEROGENE PAR CONSTRUCTION : un Claude qui relit du Claude partage ses angles morts (memes biais d'entrainement, memes raccourcis). L'heterogeneite de FOURNISSEUR attrape ce qu'aucune instance Claude ne voit. C'est la meme logique que "presidents externes, non-Claude" (section au-dessus), poussee au role de relecteur : non pas juste un juge neutre, mais un contradicteur dont le fournisseur differe de l'auteur. Pour relire du Claude => relecteur non-Claude ; pour relire la sortie d'un autre fournisseur => relecteur d'un fournisseur encore different. La regle : auteur et relecteur rival ne partagent jamais le fournisseur.
- COMPOSE, ne double pas : le VOTE MINORE traite l'auto-jugement par la ponderation ; le relecteur rival ajoute l'ADVERSITE heterogene en plus de la neutralite. CRV reste la rigueur generale ; ici c'est un angle de relecture, pas un remplacement du CRV. Sur faille reelle trouvee => retour en boucle (recoupement/elevation), et si c'est un doute de trajectoire => escalade a l'humain avec plan d'action.
- GARDE RUN DIFFERE : tant que la passerelle BYOK n'expose pas un second fournisseur, le relecteur rival heterogene est IMPOSSIBLE a executer reellement ; l'annoncer (comme tout siege essaim absent : N=0 declare), ne pas simuler une adversite heterogene avec une seule famille.
> La gravure ci-dessus (commit e596ccc) a ete posee sous un jeu PARTIEL de maximes (M1/M6/M7/M8 + GARDES pas encore au repo). Ce bloc la RE-PASSE sous les maximes completes (doctrine/maximes.md consolide). ADD/affinage : tout ce qui precede TIENT, on ajoute ce que les principes manquants changent. Raisonnement verbatim = handoffs/essaim-rerun/.
- M7 (auto-incident & servir-d'abord) - le vrai apport. Une auto-preference detectee (un president qui se couronne, une instabilite inter-juges) n'est pas qu'une "alerte" : c'est une DERIVE qui ouvre un INCIDENT FORMEL (template registre-de-chantier) + CRV module -> resolution durable, la lecon STAGEE tout de suite (jamais "a fondre plus tard"). Le self-crowning du run 1, chope en aveugle multi-juge, EST l'archetype de l'auto-incident porte au niveau de l'essaim : president-jamais-candidat = le reflexe M7 (traquer son propre biais) applique au jury. ORDRE STRICT quand un run tape un incident : (1) servir le besoin de l'humain (livrer la reponse consolidee ou l'escalade-avec-plan), (2) PUIS traiter l'incident. NON-DETECTION = degradation loggable : juger sans le runner, sauter l'anonymisation, ou laisser un president dans son propre pool sans alerte = un trou DATE et signale, jamais un silence (meme logique que "la non-capture est loggable" cote archive-conversationnelle).
- M8 (arbitrage moral & methode) - l'escalade devient GRADUEE. (a) ETHIQUE D'ABORD : president-jamais-candidat est d'abord une regle d'INTEGRITE (garder le jury honnete ; un modele qui se prefere TRICHE). Ce coeur ethique prime sur la methode, ne se negocie pas, meme si s'auto-juger serait plus simple ou moins cher. (b) METHODE PONDEREE : l'escalade sur divergence n'est plus binaire. On applique la formule M8 (delta/10, ou un delta haut = cas clair pour agir seul) a la FORCE de convergence : convergence forte (unanime ou quasi) = livrer seul (delta >2.5, executer sans demander) ; convergence ROBUSTE-mais-non-unanime (type 4/5 du verdict, dissidence qui ne touche pas la trajectoire) = recommander + FLAG, on livre avec le flag (delta 1.0-2.5) ; split reel (~50/50) ou dissidence qui touche la trajectoire = demander/escalader a l'humain avec plan d'action (delta <=1.0). Ca RATIFIE le verdict du run (4/5 -> on a livre, a juste titre) au lieu d'escalader mecaniquement toute non-unanimite.
- GARDES - extension a volonte + fallback partout. (a) DEVERSEMENT (gap reel) : la ligne VERDICT LIVE est un RESUME ; le verdict INTEGRAL (classement par president, scores, carte d'anonymisation, transcript brut du run 20260625-112400) est DEVERSE AU DEPOT depuis le 03/08 : `archives/pj/2026-06-25-essaim-run1-transcript-et-analyse.md`, a cote du runner. Extension a volonte = "aucune info comprimee/rognee par MA decision ; deverser l'integral + pointeur" -- DETTE SOLDEE, la ligne VERDICT LIVE ci-dessus est donc bien un index dont l'integral est atteignable SANS sortir du repo. (b) FALLBACK JURY : tous les juges externes >75% budget ou injoignables -> degrader a moins de presidents + FLAG explicite, jamais laisser Claude se juger en silence ; zero externe dispo -> on ne livre pas un verdict auto-juge, on differe/escalade (jamais simuler une heterogeneite, coherent avec RUN DIFFERE).
- SCORING /100 TRANCHE AU VERDICT : a l'ELEVATION (etape 3) et au gate qualite, le president ne rend pas qu'un classement ordinal ; il pose un SCORE /100 tranche sur la sortie consolidee (justesse, profondeur, verifiabilite, deja le bareme court - ici chiffre, pas seulement ordonne). Un chiffre tranche force la decision et rend les A/B lisibles entre versions. GARDE : le score reste un SIGNAL d'orientation, jamais une verite de grade prod (meme discipline que le banc-de-declenchement) ; et il obeit au VOTE MINORE - un modele PEUT scorer une sortie dont il est l'auteur, et ce score compte alors pour une demi-voix dans l'agregat, en etant trace comme tel. Un score eleve ne court-circuite NI le CRV ni l'escalade sur doute de trajectoire.
Passerelle BYOK (LiteLLM ou OpenRouter) = la colonne, l'enabler numero 1 : un proxy qui route des appels d'API cloud, tourne sur le MSI 2016 (proxy, pas un modele, ni GPU ni grosse RAM). Ordre : verrouiller le design, monter la passerelle + cabler 2 ou 3 modeles cloud, faire tourner la boucle sur du cloud reel, puis la couche d'integration, puis le LOCAL (les [noeud] = vrais moteurs ; le MSI = un petit modele leger ; le fixe du grand frere en option). Local APRES cloud.
- RELECTEUR RIVAL HETEROGENE : auteur et relecteur rival ne partagent jamais le fournisseur (un Claude ne relit pas du Claude en adversaire) ; le score /100 d'un president ne porte jamais sur sa propre sortie. Run differe : pas d'adversite heterogene simulee avec une seule famille.
# [EXTENSION 30/06 - moteur de selection + calibration (Phase 1 cloud)]
Sortie de S1 = un niveau d'enjeu {trivial, courant, important, critique} + flags (confiance, freshness). Spec complete = doctrine du classifieur d'enjeu (classifieur-enjeu).
Chaque stage du pipeline de rigueur porte son couple. Effort minimal par stage (la garde asymetrique peut arrondir au-dessus, jamais en dessous). **C'est la SEULE table d'effort canonique de l'essaim** ; tout autre artefact (dont le runner et son mapping `EFFORT` cote deploy) POINTE ICI et traduit ces niveaux en parametres, sans recopier une table divergente.
REGLE DES 5 MINUTES (REFLEXE, PAS une cible de latence). Des que la reflexion / le traitement d'un prompt va depasser ~5 min, le reflexe est : (1) l'ENVOYER SOUS WORKFLOW (orchestration en arriere-plan, ne pas bloquer l'utilisateur en synchrone) ; (2) EXPLIQUER a l'utilisateur ce qui a ete lance, avec le langage et le niveau adaptes a lui ; (3) donner une ESTIMATION de duree (basee, Chat comme Code, sur la calibration de la jauge auto-apprenante : estime vs reel -> apprentissage continu). On ne REDUIT JAMAIS la reflexion necessaire a la qualite : conformite d'abord ; un resultat non conforme rendu vite est le gaspillage maximal (il force un 2e prompt). Le gate reste EXTERNE aux modeles ; aucun siege ne shortcut une etape qualite pour tenir un chrono. La regle des 5 minutes route VERS le workflow, elle ne raccourcit PAS son contenu. Reflexe inscrit au chantier essaim-cloud-phase1.
Section produite en coherence additive avec `[profil-utilisateur]        Claude skills\l\delivered\essaim-multi-modeles\SKILL.md` : la boucle 5 etapes (eventail -> recoupement -> elevation -> escalade -> reponse) est preservee telle quelle, et la garde anti-auto-preference y prend sa forme corrigee du VOTE MINORE ; le moteur de selection s'insere strictement en amont de l'etape 1, et la map d'effort / le gate-attache-workflow etendent le "Gate qualite uniforme" et le pipeline du moteur de rigueur sans les dupliquer. La table d'effort ci-dessus est la source unique : le mapping `EFFORT`/`effort_for` du deploy-spec la traduit sans la dedoubler.
Par defaut, tout traitement LLM DELEGABLE (worker/essaim, scoring, transcription, resume/extraction de
qwen3:30b-a3b) = cout token 0 ; escalade cloud = exception JUSTIFIEE en un mot (palier de materialite).
## Composition du banc : la QUALITÃ‰ d'abord, et l'arbitrage avec le local-first
_Greffe du 14/08/2026, nÃ©e d'une correction directe de l'humain : Â« ne prends pas QUE des
modÃ¨les locaux comme la derniÃ¨re fois, les perfs et la qualitÃ© des IA sont la prioritÃ© dans
la sÃ©lection Â»._
### La frontiÃ¨re avec `[competence-privee]`
Les deux rÃ¨gles semblaient se contredire, elles ne se contredisent pas. La ligne de partage
tient en une question fermÃ©e :
> **Est-ce que la QUALITÃ‰ DU JUGEMENT est le livrable, ou est-ce que le livrable est un
> travail mÃ©canique dont on vÃ©rifie le rÃ©sultat autrement ?**
- **Travail mÃ©canique dÃ©lÃ©gable** (classification de masse, extraction, transcription, scoring
  sur grille, brouillon vÃ©rifiable) : le local-first s'applique en plein. C'est le domaine de
- **DÃ©libÃ©ration dont le jugement EST le livrable** (essaim sur une copie client, council,
  arbitrage Ã©ditorial, architecture, dÃ©cision stratÃ©gique) : le local-first NE S'APPLIQUE PAS.
  On prend les meilleurs modÃ¨les disponibles, point. Un banc local sur une question de goÃ»t
  rend un consensus de modÃ¨les moyens, ce qui est pire qu'un seul bon modÃ¨le.
Le coÃ»t n'entre pas dans cet arbitrage. Une brochure client mal Ã©crite coÃ»te plus qu'un banc
de dix modÃ¨les de tÃªte.
### La diversitÃ© de FOURNISSEURS n'est pas la diversitÃ© de modÃ¨les
Dix modÃ¨les d'une mÃªme maison partagent leurs angles morts. Le banc se compose donc par
**fournisseur distinct**, un siÃ¨ge par maison, et on prend le modÃ¨le de TÃŠTE de chaque maison.
Mistral mÃ©rite un mot : sur une copie en franÃ§ais de registre haut, une maison franÃ§aise tient
### Le roster se RÃ‰SOUT en live, il ne se grave jamais
Les identifiants de modÃ¨les bougent de semaine en semaine. Graver `openai/gpt-5.6-sol-pro`
dans une compÃ©tence, c'est graver une panne diffÃ©rÃ©e. La rÃ¨gle est de **lister le catalogue au
moment du run** (`GET /api/v1/models`), de trier par date de crÃ©ation dÃ©croissante, et de
### Un siÃ¨ge qui pend n'attend pas, il se remplace
MesurÃ© le 14/08/2026 : deux siÃ¨ges sur dix ont pendu sans jamais rÃ©pondre ni lever d'erreur,
pendant que les huit autres rendaient en moins de deux minutes. Ce n'est pas un problÃ¨me de
prompt, c'est un fournisseur qui ne rÃ©pond pas ce jour-lÃ .
Conduite : **chaque siÃ¨ge porte une liste de substitution**, d'abord un autre modÃ¨le de la mÃªme
maison, puis une maison de secours. Le timeout d'appel se cale sur trois Ã  quatre fois le
temps du plus lent qui a rÃ©ussi, jamais sur une valeur gÃ©nÃ©reuse. Un `timeout=900` fait
attendre un quart d'heure sur un siÃ¨ge mort et bloque la phase entiÃ¨re.
Et surtout : **l'index de phase se reconstruit depuis les FICHIERS RÃ‰ELLEMENT Ã‰CRITS**, jamais
depuis le dictionnaire en mÃ©moire du harnais. Un harnais tuÃ© en cours de route laisse ses
### Le pont a un plafond, la chaÃ®ne se lance dÃ©tachÃ©e
Un essaim ne tourne jamais DANS le tuyau du pont : il se lance en processus dÃ©tachÃ© avec ses
sorties redirigÃ©es, et on le SONDE. Mieux encore, on chaÃ®ne les phases DANS le script dÃ©tachÃ©
(`subprocess.run` d'une phase Ã  la suivante) pour ne pas avoir Ã  rÃ©veiller le pont entre deux.
Chaque rÃ©veil est une occasion de mourir sur un plafond de deux minutes.
```

Commit `relecture` :

```text
## Materiel et sequencement (cloud d'abord)
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
