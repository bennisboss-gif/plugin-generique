---
name: essaim-multi-modeles
description: "Essaim multi-modèles : AMPLIFICATEUR best-effort de la machinerie NATIVE (Claude joue lui-meme sieges, relecture aveugle, president, 10e homme = mode NOMINAL, de plein grade). N'ajoute que des sieges PROUVES (completion 200 + identite du modèle), sinon N=0 declare : jamais un prerequis ni un grade, jamais une raison de differer ou degrader une deliberation (canon : doctrine/moteur-de-rigueur.md). BOUCLE : N modèles reels en parallele, aveugles (3 a 10), recoupement, 2e passe des 2 meilleurs pour ELEVER, escalade sur doute de trajectoire, réponse consolidee. Selection par recherche reelle ; routage par budget (75% d'une limite = reserve l'humain/un proche). Auto-preference = VOTE MINORE (0,5) + 1 tour de reflexion, jamais une caste. Manifeste qualité fixe en amont par l'orchestrateur. RUN PROUVE 04/08 sur substrat LOCAL. Compose : llm-council (base), CRV, skill-check, export-de-competences. DECLENCHEURS EXPLICITES : 'essaim multi-modeles', «lance l'essaim», 'essaim'. Jamais noye dans un copier-coller."
---

# Essaim multi-modeles

Amplificateur best-effort de la machinerie de rigueur. Machinerie native = mode NOMINAL de plein grade ; essaim = amplificateur best-effort par siege prouve, jamais un prerequis ni un grade (canon : doctrine/moteur-de-rigueur.md). La machinerie NATIVE (Claude joue lui-meme les sieges, la relecture aveugle, le president et le 10e homme : llm-council, CT booste, CRV) tourne sur toute surface ; l'essaim y ajoute de vrais modeles differents comme sieges supplementaires, un siege ne comptant que s'il est PROUVE (critere d'election et preuve d'identite : section Gardes). Sans siege prouve, N=0 est un ETAT declare (ESSAIM_INDISPONIBLE) et la deliberation se tient en natif, de plein grade, sans dette, jamais differee. Retour a la machinerie native : ordre du 06/09/2026, rejouant la conclusion du chantier du 16/06/2026 (citee dans llm-council). La doctrine de la boucle vit ici.

> **ÉTAT MESURÉ LE 04/08/2026 vers 00h30, et il RENVERSE le blocage annoncé ci-dessous.**
> Le blocage écrit partout dans ce document était « la passerelle BYOK n'est pas montée, il
> reste à l'humain de poser une clé ». **Les deux moitiés de cette phrase sont fausses.**
> 1. **La passerelle est MONTÉE et VIVANTE** sur [noeud] (conteneur `litellm` up depuis 18 h, WSL,
>    `:4000`). Elle rend **HTTP 200 et sert 15 modèles** (`gemini-flash`, `mistral`, `deepseek`,
>    `deepseek-reasoner`, `openrouter-auto`, `gpt5`, `gpt5-codex`, `o3`, `glm-5.2`, `kimi-k2.6`,
>    `qwen3.7-max`, `groq-llama`, `reka`, `cohere`, `claude`). Le coffre porte **74 clés**.
> 2. **Ce qui bloquait vraiment était une DIVERGENCE DE MAGASIN**, pas une clé absente. La clé
>    maître du coffre de la maison (`[racine-locale]`, 59 caractères) n'est PAS celle
>    que lit le conteneur (`C:\LiteLLM\.env`, 76 caractères). Empreintes `c057bb07cf11` contre
>    `289e08b2fb1f`, mesurées sans jamais afficher une valeur. Avec la clé du coffre : 400. Avec
>    celle du conteneur : **200**. Le piège est que LiteLLM, sur un bearer qui ne correspond pas
>    au `master_key`, se rabat sur « c'est peut-être une clé virtuelle » et va la chercher en
>    base ; comme il n'y a pas de base, il rapporte l'échec de la SECONDE tentative :
>    **`No connected db.`**. Le message accuse donc une infrastructure absente alors que la
>    cause est une clé fausse. Six semaines de « RUN différé » tiennent à cet écart de message.
> **CE QUI RESTE VRAIMENT BLOQUÉ, et c'est autre chose** : les clés FOURNISSEURS en amont sont mortes. Appel réel sur les 15 modèles : **0 sur 15 répondent** (13 x HTTP 401 authentification, `reka` et `gemini-flash` en 429 quota, `cohere` en 500). Ce n'est pas un instrument cassé : les codes et les latences diffèrent par fournisseur (0,5 s à 12,3 s), la passerelle a bien routé vers chacun. Un 429 dit d'ailleurs que la clé est VALIDE et seulement épuisée. [CORRIGÉ le 07/12/2026 : mesure du 04/08/2026, pas un état courant ; le 14/08/2026 un banc de dix maisons a tourné (section « Composition du banc ») ; l'état d'un siège se prouve au moment du run (section Gardes, `engine/fleet/gateway-primary.py`), jamais par ce paragraphe ; source : greffe du 14/08/2026, section « Composition du banc »]
> **CONSÉQUENCE, et c'est un renversement de conception** : le substrat de l'essaim n'est plus le
> cloud avec un repli local, c'est **le LOCAL**, ce que G11 prescrivait depuis le début. La flotte
> porte 22 modèles locaux joignables de 6 laboratoires (Alibaba, Meta, Mistral, Google, Microsoft,
> DeepSeek). **RUN RÉEL EFFECTUÉ le 04/08** sur ce substrat, runner versionné
> `engine/fleet/essaim_run_local.py`, rendu `chantiers/2026-08-04-essaim-et-porteur-de-charge.md`.
> Réserve honnête à porter dans tout rendu : l'hétérogénéité de six laboratoires SELF-HOSTÉS est
> réelle (corpus et biais distincts) mais plus FAIBLE que six fournisseurs d'API. Le dire, ne
> jamais la présenter comme équivalente.
>
> **ÉTAT MESURÉ SUR [noeud] LE 26/07/2026 (sonde, pas une croyance).** l'humain a mis « activation BYOK » en
> pilote ; la sonde a montré que ce n'est pas une décision de priorité mais un **prérequis absent**.
> Sur [noeud] ([noeud], `[ecosysteme]_SURFACE=[noeud]`), qui est justement le nœud d'où ce document dit tout
> run réel possible : **aucun processus n'écoute sur le port 4000** (`Get-NetTCPConnection`, port
> muet), et **`C:\LiteLLM` n'existe pas**. Ollama `:11434` répond, lui, et sert déjà le local.
> **Corrigé le 03/08 : les artefacts, eux, ne sont PAS perdus.** Le runner et le transcript du run
> fondateur ont été archivés AU DÉPÔT depuis cette sonde : `archives/pj/2026-06-25-essaim_run_v4.py`
> et `archives/pj/2026-06-25-essaim-run1-transcript-et-analyse.md`. La phrase « ni le runner ni les
> transcripts » valait le 26/07 et ne vaut plus : c'est l'HÉBERGEMENT qui manquait, pas l'artefact.
> Nuance honnête, pour ne pas surcorriger : à 15h le même jour, `:4000` a répondu **401** (donc
> quelque chose écoutait et réclamait une clé). Je ne conclus donc PAS « jamais installé » ; je
> constate que **ce nœud ne porte pas la passerelle maintenant**. L'artefact peut vivre sur un autre
> nœud, ce que ce document laisse d'ailleurs ambigu (« la machine de l'humain » §Gardes contre « depuis
> [noeud] uniquement » §Gouvernance-essaim). Cette ambiguïté est à trancher avant tout run. [CORRIGÉ le 07/12/2026 : tranché ; le nœud de la passerelle est celui qu'élit `engine/fleet/gateway-primary.py` (section Gardes, 06/09/2026), et la passerelle tournait sur [noeud] le 04/08/2026 (encart en tête) ; source : section Gardes et encart d'état du 04/08/2026]
> **Ce qui reste à l'humain, et pourquoi ce n'est pas délégable** : poser la clé du fournisseur. C'est l'unique acte que la procuration ne couvre pas (G10 : un secret ne transite jamais par un canal archivé ; il se pose dans le coffre local, sans jamais être affiché). Tant que le port 4000 reste muet, aucun siège n'est prouvé : N=0 (ESSAIM_INDISPONIBLE) et la machinerie native (`llm-council`) tourne seule, de plein grade. [CORRIGÉ le 07/12/2026 : déclaré faux par l'encart du 04/08/2026 en tête (la passerelle était montée, la clé maître divergeait entre deux magasins, aucune clé n'était absente) ; un siège se prouve au moment du run (section Gardes), sinon N=0 déclaré ; source : encart d'état du 04/08/2026]
> **Incohérence v4/v5 : TRANCHÉE le 03/08.** `essaim_run_v4.py` est le seul runner qui EXISTE
> (archivé au dépôt, sondé). `essaim_run_v5` n'a jamais été matérialisé : aucun fichier, aucun
> commit ne le produit. Ce n'est donc pas une version plus récente qui aurait remplacé v4, c'est un
> nom PROSPECTIF pour la couche à hooks décrite au chapitre Gate qualité. Le document nomme
> désormais `essaim_run_v4.py` pour ce qui tourne, et « v5 (prévu) » pour ce qui est conçu : deux
> noms proches désignant l'un le réel et l'autre le projet sont exactement ce qui a coûté une
> session le 25/07. [CORRIGÉ le 07/12/2026 : « le seul runner qui EXISTE » valait le 03/08 ; depuis le 04/08/2026 le runner courant est `engine/fleet/essaim_run_local.py` (encart en tête), qui code la demi-voix ; `essaim_run_v4.py` reste une archive, et `essaim_run_local_0609.py` est retiré sous `archive/organes-retires/` ; source : `git ls-files` du 07/12/2026]

## Principe (non négociable)
Machinerie native = mode NOMINAL de plein grade ; essaim = amplificateur best-effort par siege prouve, jamais un prerequis ni un grade (canon : doctrine/moteur-de-rigueur.md). L'essaim n'est jamais une raison de differer ou de degrader une deliberation : elle a lieu dans tous les cas, en natif. Quand des sieges sont prouves, l'orchestrateur cale COMBIEN de sieges supplementaires et QUELLES competences qualite ; il ne decide ni la tenue d'une deliberation ni son grade. Sans siege prouve, N=0 est un etat declare. Variable unique = l'intensite, calee sur la complexite et l'enjeu. (Remplace la clause d'obligation gravee le 24/06/2026 ; ordre du 06/09/2026, rejouant le chantier du 16/06/2026.)

**GOUVERNANCE-ESSAIM (arrêtée par l'humain).** L'unité de l'éventail est le RUN COMPLET : 1 modèle = 1 run complet (une réponse entière, jamais un fragment), PUIS croisement des N runs (étape 2 de la boucle). C'est la granularité de la boucle ci-dessous, gravée ici comme décision de gouvernance nommée. (Rappel infra : un run essaim réel exige un shell atteignable vers une passerelle qui PROUVE ses sièges (session Code sur le nœud élu par engine/fleet/gateway-primary.py, ou pont-agir connecté depuis Claude Chat Claude.ai, qui EST un shell) ; sans shell atteignable, N=0 ; cf. section Matériel + LOCAL-FIRST et engine/fleet/passerelle-litellm/TOPOLOGIE.md.)

## La boucle (le coeur, toute requete)
1. EVENTAIL AVEUGLE : N modeles repondent en parallele, sans voir les reponses des autres. Le parallelisme borne la latence au modele le plus lent, pas a la somme.
2. RECOUPEMENT : garder les meilleures idees, ajuster ou supprimer les faibles. Sortie = une synthese de travail + un classement des raisonnements.
3. ELEVATION : les 2 modeles au meilleur raisonnement valident, verifient, et tentent d'ELEVER l'idee. Juge du meilleur raisonnement = l'orchestrateur, barème court (justesse, profondeur, verifiabilite). Quand des modeles se jugent entre eux, la regle du VOTE MINORE s'applique (section dediee ci-dessous) : un juge peut concourir, et son vote pour sa propre entree est pondere a 0,5 au lieu d'etre interdit.
4. ESCALADE SUR DOUTE : modification de fond ou changement de trajectoire du projet ou de l'idée => PROPOSER à l'humain avec un plan d'action concret, ne pas trancher seul. [SUPERSÉDÉ le 07/12/2026 pour « PROPOSER à l'humain [...], ne pas trancher seul » : ne plus remonter à l'humain un doute de fond ou de trajectoire qui ne touche pas le cœur de La Solution ; reste en vigueur : le plan d'action concret, et la remontée d'un vrai choix stratégique qui touche le cœur de La Solution ou d'un effet irréversible, le reste se tranche seul et se dit ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026 (double verrou), `lessons/2026-07-22-procuration-elargie-chef-absolu.md`]
5. REPONSE : une reponse unique, consolidee.

## Vote MINORE, pas de caste (anti-auto-preference) [ordre 2026-07-05, generalise 2026-08-03 ; REMPLACE "president jamais candidat" grave le 2026-06-25]
> CORRECTION DE DOCTRINE. La regle gravee le 25/06 decoupait le jury en CASTES etanches : qui juge ne
> concourt pas. l'humain l'a REJETEE le 05/07 (`handoff/fusion-2026-07-05/ESSAIM-CORRECTION-l'humain.md`,
> verbatim : « les IA PRESIDENTES ne sont PAS candidates. l'humain n'a JAMAIS voulu ca »), et l'a
> generalisee le 03/08 a TOUS les modeles, Claude compris. La caste est morte ; la mesure qui l'avait
> fait naitre reste vraie et sert desormais a CALIBRER la minoration, pas a exclure.

**TOUTE IA de l'essaim peut etre candidate ET presidente selon le besoin.** Se priver de l'expertise
d'un modele parce qu'il siege au jury est une perte seche : on exploite chaque modele le plus
intelligemment possible, sans caste fermee et sans siege reserve.

**Le biais d'auto-preference est ASSUME et TRAITE, jamais evite.** Quand un juge, meme en aveugle,
couronne la reponse produite par son propre modele, son avis est MINORE et COMPTE : jamais annule,
jamais exclu, jamais silencieusement ignore. Un avis biaise reste un avis informe.

DEUX GESTES, et deux seulement, quand l'auto-preference est detectee :
1. **Ponderation reduite** de l'avis concerne. Coefficient par defaut **0,5** (demi-voix) : l'avis
   pese, mais ne peut pas emporter seul un verdict contre deux voix pleines. Le coefficient est un
   PARAMETRE, pas un invariant : il se regle sur mesure si les runs montrent qu'il sur-corrige ou
   sous-corrige.
2. **Un tour de reflexion supplementaire**, ajoute HORS mode economique (en mode economique la boucle
   principale est deja minimisee, donc non concernee).

C'est TOUT. Aucun troisieme geste, aucune exclusion, aucun siege interdit.

DETECTION, mecanique et non declarative : le pool est anonymise avant notation, et le runner sait
quel modele a produit quelle entree. Un vote est marque « auto-preferent » quand le juge classe
premiere une entree que son propre modele a produite. La minoration s'applique alors a CE vote, pas
au juge en general : le meme juge garde une voix pleine sur les entrees des autres.
- CE QUI TIENT : anonymisation du pool avant notation, accord inter-juges exige, heterogeneite de
  fournisseur pour le relecteur rival, et signalement de toute exception (jamais silencieuse).
- ACCORD INTER-JUGES EXIGÉ : un classement ne vaut que s'il CONVERGE entre plusieurs présidents indépendants. Convergence = classement robuste, on livre. Divergence = auto-préférence ou instabilité chopée -> escalade à l'humain avec plan d'action, on ne livre pas un gagnant fragile. [SUPERSÉDÉ le 07/12/2026 pour « escalade à l'humain avec plan d'action, on ne livre pas un gagnant fragile » : ne plus escalader toute divergence ; reste en vigueur : l'accord inter-juges, et l'escalade GRADUÉE (convergence robuste non unanime livrée avec un flag ; split réel tranché seul avec un plan d'action, sauf vrai choix stratégique qui touche le cœur de La Solution ou effet irréversible) ; règle en vigueur : section « Re-run volontaire », point M8 (méthode pondérée), 25/06/2026, et CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026]
- LE RUNNER (preuve, pas une croyance) : `essaim_run_v4.py`, archivé au dépôt sous `archives/pj/2026-06-25-essaim_run_v4.py` (stdlib pur, drop-in, ne touche pas `essaim_run.py`) génère les réponses UNE fois, anonymise le pool, le fait juger par plusieurs présidents -> verdict de convergence. MAXE = 8 candidats / 5 présidents. Règle codée AVANT le 03/08 : un président n'est jamais dans le pool qu'il note, sinon alerte. Règle codée DEPUIS : un président PEUT être dans le pool qu'il note, et le runner pondère à 0,5 le vote qu'il porte sur sa propre entrée, en le traçant dans la sortie. Le runner qui applique encore l'ancienne règle est PÉRIMÉ et se signale comme tel. [CORRIGÉ le 07/12/2026 : la demi-voix est codée dans `engine/fleet/essaim_run_local.py` (ligne 307, « VOTE MINORE : demi-voix sur sa propre entree »), pas dans `essaim_run_v4.py`, qui garde l'ancienne règle disjointe (lignes 16-18 et 248) sans se signaler périmé ; `essaim_run.py` n'est pas au dépôt (`git ls-files`) ; source : les deux runners lus le 07/12/2026]
- VERDICT LIVE (donnee a l'appui, run essaim_run_20260625-112400) : 8 candidats anonymises A-H, 5 presidents. 4/5 couronnent le MEME gagnant externe (openrouter-auto), dont Claude EN AVEUGLE qui n'a PAS repris sa propre reponse ; 1 seul dissident (kimi). Au run 1 NON aveugle, Claude s'etait auto-couronne : ce self-crowning NE replique PAS en aveugle multi-juge -> c'etait un biais d'auto-preference, chope par la methode. Classement robuste (4/5) sans etre unanime. CE QUE CETTE MESURE ETABLIT, et rien de plus : l'anonymisation SUFFIT a casser le self-crowning, puisque Claude en aveugle n'a pas repris sa propre reponse. Elle justifie donc l'anonymisation et l'accord inter-juges ; elle n'a JAMAIS justifie la caste, qui en avait ete deduite a tort et que l'humain a rejetee le 05/07. Elle sert desormais a calibrer la minoration : un biais qui ne survit pas a l'aveugle merite une demi-voix, pas une exclusion.

## Relecteur RIVAL, heterogene par fournisseur (greffe) [src 8H_yizha7as, XFW06aDg_zM]
Distinct du croisement multi-modeles ordinaire (eventail aveugle + recoupement, ou tous cherchent la bonne reponse). Ici, un ROLE explicite : un modele d'un AUTRE fournisseur (ex. Codex/GPT) relit une sortie Claude en ADVERSAIRE, avec l'hypothese de depart "c'est bugge, trouve ou". Il ne cherche pas a etre d'accord, il cherche la faille.
- POURQUOI HÉTÉROGÈNE PAR CONSTRUCTION : un Claude qui relit du Claude partage ses angles morts (mêmes biais d'entraînement, mêmes raccourcis). L'hétérogénéité de FOURNISSEUR attrape ce qu'aucune instance Claude ne voit. C'est la même logique que "présidents externes, non-Claude" (section retirée : point PRÉSIDENTS TOURNANTS, NON-CLAUDE de la règle « Président jamais candidat » du 25/06/2026, remplacée le 05/07/2026 par la section « Vote MINORE, pas de caste » ; texte d'origine : `git show e596ccc:skills/essaim-multi-modeles/SKILL.md`), poussée au rôle de relecteur : non pas juste un juge neutre, mais un contradicteur dont le fournisseur diffère de l'auteur. Pour relire du Claude => relecteur non-Claude ; pour relire la sortie d'un autre fournisseur => relecteur d'un fournisseur encore différent. La règle : auteur et relecteur rival ne partagent jamais le fournisseur.
- QUAND : sur sortie a enjeu (livrable, decision d'archi, code) et a l'ELEVATION quand le gate qualite le demande. C'est un INTENSIFICATEUR de la boucle, pas un 6e etage systematique sur chaque requete triviale (l'orchestrateur le cale comme le reste, via le manifeste qualite).
- COMPOSE, ne double pas : le VOTE MINORÉ traite l'auto-jugement par la pondération ; le relecteur rival ajoute l'ADVERSITÉ hétérogène en plus de la neutralité. CRV reste la rigueur générale ; ici c'est un angle de relecture, pas un remplacement du CRV. Sur faille réelle trouvée => retour en boucle (recoupement/élévation), et si c'est un doute de trajectoire => escalade à l'humain avec plan d'action. [SUPERSÉDÉ le 07/12/2026 pour « escalade à l'humain avec plan d'action » : ne plus remonter à l'humain un doute de fond ou de trajectoire qui ne touche pas le cœur de La Solution ; reste en vigueur : le plan d'action concret, et la remontée d'un vrai choix stratégique qui touche le cœur de La Solution ou d'un effet irréversible, le reste se tranche seul et se dit ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026 (double verrou), `lessons/2026-07-22-procuration-elargie-chef-absolu.md`]
- GARDE RUN DIFFÉRÉ : tant que la passerelle BYOK n'expose pas un second fournisseur, le relecteur rival hétérogène est IMPOSSIBLE à exécuter réellement ; l'annoncer (comme tout siège essaim absent : N=0 déclaré), ne pas simuler une adversité hétérogène avec une seule famille. [CORRIGÉ le 07/12/2026 : la condition n'est pas un état courant ; la passerelle servait 15 modèles le 04/08/2026 (encart en tête) et un banc de dix maisons a tourné le 14/08/2026 (section « Composition du banc ») ; le relecteur rival s'exécute dès que deux fournisseurs ont chacun un siège prouvé (section Gardes), sinon N=0 déclaré, jamais d'adversité simulée ; source : encart du 04/08/2026 et greffe du 14/08/2026]

## Re-run volontaire sous maximes COMPLETES (2026-06-25) - ce que M7/M8/M1/GARDES ajoutent
> La gravure ci-dessus (commit e596ccc) a été posée sous un jeu PARTIEL de maximes (M1/M6/M7/M8 + GARDES pas encore au repo). Ce bloc la RE-PASSE sous les maximes complètes (doctrine/maximes.md consolidé). ADD/affinage : tout ce qui précède TIENT, on ajoute ce que les principes manquants changent. Raisonnement verbatim = `handoffs/essaim-rerun/2026-06-25T214528Z-delta-rerun.md`, resté sur la branche `chantier/essaim-rerun-maximes` (PR #6 fermée après consolidation par `d3be505bc`, jamais fusionné sur main) : `git show 7ce60e441:handoffs/essaim-rerun/2026-06-25T214528Z-delta-rerun.md`.
- M7 (auto-incident & servir-d'abord) - le vrai apport. Une auto-préférence détectée (un président qui se couronne, une instabilité inter-juges) n'est pas qu'une "alerte" : c'est une DÉRIVE qui ouvre un INCIDENT FORMEL (template registre-de-chantier) + CRV module -> résolution durable, la leçon STAGÉE tout de suite (jamais "à fondre plus tard"). Le self-crowning du run 1, chopé en aveugle multi-juge, EST l'archétype de l'auto-incident porté au niveau de l'essaim : president-jamais-candidat = le réflexe M7 (traquer son propre biais) appliqué au jury. ORDRE STRICT quand un run tape un incident : (1) servir le besoin de l'humain (livrer la réponse consolidée ou l'escalade-avec-plan), (2) PUIS traiter l'incident. NON-DÉTECTION = dégradation loggable : juger sans le runner, sauter l'anonymisation, ou laisser un président dans son propre pool sans alerte = un trou DATÉ et signalé, jamais un silence (même logique que "la non-capture est loggable" côté archive-conversationnelle). [SUPERSÉDÉ le 07/12/2026 pour « president-jamais-candidat = le réflexe M7 » et « laisser un président dans son propre pool sans alerte » : ne plus lire le réflexe M7 comme une exclusion du jury ; un président PEUT siéger dans son pool, son vote sur sa propre entrée compte pour 0,5 et se trace ; reste en vigueur : auto-préférence = incident M7, servir d'abord puis traiter, non-détection = trou daté ; règle en vigueur : section « Vote MINORE, pas de caste », ordre du 05/07/2026 généralisé le 03/08/2026]
- M8 (arbitrage moral & méthode) - l'escalade devient GRADUÉE. (a) ÉTHIQUE D'ABORD : president-jamais-candidat est d'abord une règle d'INTÉGRITÉ (garder le jury honnête ; un modèle qui se préfère TRICHE). Ce cœur éthique prime sur la méthode, ne se négocie pas, même si s'auto-juger serait plus simple ou moins cher. (b) MÉTHODE PONDÉRÉE : l'escalade sur divergence n'est plus binaire. On applique la formule M8 (delta/10, où un delta haut = cas clair pour agir seul) à la FORCE de convergence : convergence forte (unanime ou quasi) = livrer seul (delta >2.5, exécuter sans demander) ; convergence ROBUSTE-mais-non-unanime (type 4/5 du verdict, dissidence qui ne touche pas la trajectoire) = recommander + FLAG, on livre avec le flag (delta 1.0-2.5) ; split réel (~50/50) ou dissidence qui touche la trajectoire = demander/escalader à l'humain avec plan d'action (delta <=1.0). Ça RATIFIE le verdict du run (4/5 -> on a livré, à juste titre) au lieu d'escalader mécaniquement toute non-unanimité. [SUPERSÉDÉ le 07/12/2026 pour « president-jamais-candidat est d'abord une règle d'INTÉGRITÉ » : ne plus tenir l'intégrité du jury par l'exclusion du candidat ; reste en vigueur : l'intégrité du jury, tenue par l'anonymisation, l'accord inter-juges et la demi-voix, et l'escalade graduée (b), dont la remontée à l'humain suit le double verrou de la procuration du 22/07/2026 ; règle en vigueur : section « Vote MINORE, pas de caste », ordre du 05/07/2026 généralisé le 03/08/2026]
- M1 (reprise) + M2 (source vivante) - le verdict se relit, ne se recite pas. A la reprise d'un run, le verdict se RECHARGE depuis l'artefact persiste (sortie du runner `archives/pj/2026-06-25-essaim_run_v4.py`, transcript `archives/pj/2026-06-25-essaim-run1-transcript-et-analyse.md`), JAMAIS de memoire : base = le vivant, l'artefact fait autorite seulement confirme a jour (M2). Lire le log integral en premier vaut le verbatim, supplante tout resume. FRAME-LOCK (M1) : quand Claude siege en temoin, le pool anonymise EST le cadre qu'il juge ; il ne brise pas le cadre pour reconnaitre ou favoriser sa propre entree. L'anonymisation code ce frame-lock, la regle le nomme.
- GARDES - extension à volonté + fallback partout. (a) DÉVERSEMENT (gap réel) : la ligne VERDICT LIVE est un RÉSUMÉ ; le verdict INTÉGRAL (classement par président, scores, carte d'anonymisation, transcript brut du run 20260625-112400) est DÉVERSÉ AU DÉPÔT depuis le 03/08 : `archives/pj/2026-06-25-essaim-run1-transcript-et-analyse.md`, à côté du runner. Extension à volonté = "aucune info comprimée/rognée par MA décision ; déverser l'intégral + pointeur" : DETTE SOLDÉE, la ligne VERDICT LIVE ci-dessus est donc bien un index dont l'intégral est atteignable SANS sortir du repo. (b) FALLBACK JURY : tous les juges externes >75% budget ou injoignables -> dégrader à moins de présidents + FLAG explicite, jamais laisser Claude se juger en silence ; zéro externe dispo -> on ne livre pas un verdict auto-jugé, on diffère/escalade (jamais simuler une hétérogénéité, cohérent avec RUN DIFFÉRÉ). [SUPERSÉDÉ le 07/12/2026 pour « zéro externe dispo -> on ne livre pas un verdict auto-jugé, on diffère/escalade » : ne plus différer ni escalader faute de juge externe ; zéro siège prouvé = N=0 déclaré en tête du verdict, délibération native de plein grade, livrée sans dette de rejeu ; reste en vigueur : le FLAG explicite quand le jury se réduit, et jamais d'hétérogénéité simulée ; règle en vigueur : doctrine/moteur-de-rigueur.md, phrase canonique, ordre du 06/09/2026]

## Selection des modeles (recherche reelle, a chaque fois)
Pool curate par recherche approfondie reelle, reevalue (benchmarks + adequation a la tache, generaliste ou specialise), jamais fige. Socle nomme par l'humain : suite Claude (toi, Cowork, Code), ChatGPT/Codex, Gemini, GLM, Kimi, Gemma, Grok, etc., plus ce que la recherche remonte de meilleur. N selon la complexite (tres simple = 3, jusqu'a une dizaine). Matcher le profil du modele (raisonnement, code, vision, vitesse, langue) a ce que la requete demande.

## Autotune des parametres d'inference + scoring /100 tranche (greffe) [src God Mode Zdd6EZF5XYE]
Deux reglages distincts du CHOIX des modeles (section au-dessus = QUELS modeles ; ici = comment chaque modele est REGLE et comment le verdict est TRANCHE).

- AUTOTUNE PAR TYPE DE QUESTION : avant l'eventail, l'orchestrateur classe la requete par NATURE (factuel / extraction / creatif / raisonnement) et cale les parametres d'inference de l'essaim en consequence. Factuel ou extraction => temperature basse, top-k resserre (on veut la reponse juste et stable, pas de la variete). Creatif => temperature haute, top-k large (on veut diverger). Raisonnement => temperature moderee, budget de reflexion priorise sur la variete lexicale. C'est un reglage PAR-TYPE applique a la passe, distinct du choix de QUELS modeles entrent dans le pool : on peut varier les modeles via la passerelle BYOK (OpenRouter sert de passerelle pour piocher large) ET, en plus, regler finement chacun. Best-effort : un fournisseur qui n'expose pas un parametre est tune sur ce qu'il offre, jamais bloque. Le type retenu est trace dans la sortie (pourquoi ce reglage), comme le routage trace son choix.
- SCORING /100 TRANCHÉ AU VERDICT : à l'ÉLÉVATION (étape 3) et au gate qualité, le président ne rend pas qu'un classement ordinal ; il pose un SCORE /100 tranché sur la sortie consolidée (justesse, profondeur, vérifiabilité, déjà le barème court - ici chiffré, pas seulement ordonné). Un chiffre tranché force la décision et rend les A/B lisibles entre versions. GARDE : le score reste un SIGNAL d'orientation, jamais une vérité de grade prod (même discipline que le banc-de-declenchement) ; et il obéit au VOTE MINORÉ - un modèle PEUT scorer une sortie dont il est l'auteur, et ce score compte alors pour une demi-voix dans l'agrégat, en étant tracé comme tel. Un score élevé ne court-circuite NI le CRV ni l'escalade sur doute de trajectoire. [SUPERSÉDÉ le 07/12/2026 pour « jamais une vérité de grade prod » : ne plus opposer le score à un « grade prod » qui exigerait des instances multi-modèles, ni en tirer une dette de rejeu ; reste en vigueur : le score est un signal d'orientation, il obéit au vote minoré et ne court-circuite ni le CRV ni l'escalade ; règle en vigueur : doctrine/moteur-de-rigueur.md, paragraphe « Ce que ça ferme », 06/09/2026]

## Routage par budget d'usage
Suivre la conso vs la limite de chaque modele autant que l'API le permet ; best-effort, avec une COMPTABILITE LOCALE en repli (compteur d'appels par fenetre) quand l'API n'expose rien. Seuil 75% : au-dela, le modele est RESERVE aux taches a enjeu (l'humain, un proche) et sort du pool des taches courantes. Degradation ordonnee, jamais de coupure brutale.

### Routage par nature de la tache (greffe) [src ruv-FLOW GZyyAl_mn4Q, GitStack G6CSBafc1Oo]
Le budget dit QUI a encore le droit de tourner ; il ne dit pas QUI est le meilleur pour CETTE tache. Deuxieme axe de routage, par NATURE de la tache : code => le modele le plus fort en code ; raisonnement long => un modele de raisonnement ; vision => un modele multimodal ; vitesse/volume => un petit modele rapide. Ca prolonge "matcher le profil du modele a la requete" (section Selection) et l'erige en routeur de premier ordre, a cote du routeur budget, pas a sa place.
- ORDRE DES DEUX ROUTEURS : on choisit d'abord le bon modele pour la NATURE de la tache, puis le routeur budget filtre (un modele au-dela de 75% sort du pool courant et on prend le meilleur SUIVANT pour cette nature). Le budget est un filtre par-dessus l'adequation, jamais l'inverse : on ne degrade la qualite du match que sous contrainte de quota, en degradation ordonnee.
- COMPOSE avec l'autotune (section au-dessus) : la NATURE de la tache informe les DEUX - quel modele (ici) et quels parametres d'inference (autotune). Meme classification en amont, deux usages.

### Memoire partagee entre agents (greffe) [src ruv-FLOW GZyyAl_mn4Q]
Les agents de l'essaim ne repartent pas de zero a chaque passe : ils lisent et ecrivent un SUBSTRAT COMMUN. Ce substrat EXISTE deja - c'est le repo (colonne de persistance de l'ecosysteme, decision C "repo = verite"). Relier, ne pas reimplementer : l'essaim consomme la memoire partagee gouvernee ailleurs (memoire-gouvernance pour le rangement, journal-de-bord pour les logs, redondance-multi-canal pour la survie des porteurs), il n'ouvre pas un magasin parallele. Concretement : les sous-resultats reutilisables (deja caches, section Cout et latence) et les decisions d'une passe sont un etat LISIBLE par les passes suivantes et par les autres conversations, via le repo. GARDE write-scope : un agent ecrit le substrat partage selon le write-scope statique (un chantier = un prefixe qu'il ecrit seul) ; un changement qui traverse une frontiere passe en SIGNAL au proprietaire, jamais une ecriture sauvage dans le scope d'un autre. La memoire partagee amplifie l'essaim sans casser le shared-nothing.

## Gate qualite uniforme (anti-shortcut)
EN AMONT de la boucle, l'orchestrateur fixe le MANIFESTE QUALITE de la requete : faut-il un CRV, un council, un CT booste, un skill-check ? Ce manifeste est IMPOSE a tout l'essaim : le gate est EXTERNE aux modeles, aucun membre ne juge de lui-meme qu'une etape est inutile. Composition = substrat + intensificateurs :
- council (llm-council) = la BASE, de plein grade, toujours jouee en natif (debat anonymise + president + 10e homme) ; l'essaim y ajoute des sieges supplementaires quand la passerelle prouve chaque siege (section Gardes).
- CT booste = elargir l'eventail (jusqu'a 10) et les angles.
- CRV = passer TOUTE sortie (native, ou amplifiee par l'essaim) au cycle rigoureux de verification avant livraison.
- skill-check = verifier quelles competences de l'ecosysteme s'appliquent.
L'essaim ne remplace pas ces competences : elles SONT la machinerie, il en est l'amplificateur optionnel.

**Articulation avec le pipeline du moteur de rigueur.** Ce gate qualite = l'etage (0) du pipeline formalise (cycle-rigoureux-verification, section "Le cycle") : l'orchestrateur fixe le manifeste AVANT la boucle, puis les etages (1) a (8) deroulent -- skill-check front -> council pre-conception -> conception -> 3 CT boostes (#1 angles morts / #2 durabilite / #3 validation) -> skill-check back -> skill-forge. La MEME machinerie tourne en natif (mode nominal, llm-council joue par Claude) ou avec N sieges essaim en plus (sieges prouves par la passerelle) : l'essaim cale le COMBIEN de sieges supplementaires, jamais la tenue de la deliberation, le QUOI ni la rigueur.

## Cout et latence
Parallelisme (latence = le plus lent, pas la somme) + N cale sur la complexite (simple = 3) + routage budget + cache des sous-resultats reutilisables. Bien architecture = peu couteux, latence maitrisee.

## Couche d'integration (l'autre moitie de l'export, par modele)
Pour chaque IA retenue, une grosse passe :
- FICHE D'ADAPTATION : comment l'IA interprete nos competences, quels mots elle comprend autrement, ses subtilites et tips d'usage optimise.
- ADAPTATION : rendre chaque competence bien interpretee par chaque IA via sa fiche.
- AUTO-INSTALLATION : a la 1re requete (et/ou a l'install et/ou sur mot-cle), l'IA ne traite AUCUN prompt avant de dire "avant de te repondre, laisse-moi m'installer et me configurer correctement", s'auto-installe via le protocole arme (declenchement, installation, suppression des flags), puis traite.
- MEMOIRE A NOTE (portabilite) : les notes always-on n'existent que cote Claude. Par IA : reinjecter au bon endroit adapte a son mecanisme, ou convertir le necessaire en competences portables.
- Transport et empaquetage = export-de-competences (deja forge) ; l'integration = cette couche.

## Matériel et séquencement (cloud d'abord) [SUPERSÉDÉ le 07/12/2026 pour « cloud d'abord » : ne plus séquencer le cloud avant le local ; ordre en vigueur : local d'abord, voir le jeton de la ligne suivante ; règle en vigueur : `doctrine/local-first.md`, section I point 1, 16/07/2026]
Passerelle BYOK (LiteLLM ou OpenRouter) = la colonne, l'enabler numéro 1 : un proxy qui route des appels d'API cloud, tourne sur le MSI 2016 (proxy, pas un modèle, ni GPU ni grosse RAM). Ordre : verrouiller le design, monter la passerelle + câbler 2 ou 3 modèles cloud, faire tourner la boucle sur du cloud réel, puis la couche d'intégration, puis le LOCAL (les [noeud] = vrais moteurs ; le MSI = un petit modèle léger ; le fixe du grand frère en option). Local APRÈS cloud. [SUPERSÉDÉ le 07/12/2026 pour « cloud d'abord » et « Local APRÈS cloud » : ne plus séquencer le cloud avant le local ; reste en vigueur : la passerelle comme colonne, et l'exception de la section « Composition du banc » (délibération dont le jugement est le livrable : les meilleurs modèles disponibles, local-first hors jeu) ; règle en vigueur : doctrine/local-first.md, section I point 1, ordre du 16/07/2026, et encart d'état du 04/08/2026 en tête (le substrat de l'essaim est le LOCAL)]

**Réservoir cloud gratuit et passerelles tierces (ajout du 07/12/2026).** OmniRoute ne s'emploie que dans son montage conforme : isolé sous `[racine-locale]`, derrière la passerelle LiteLLM anonymisante, jamais la cible directe d'`ANTHROPIC_BASE_URL`, alias `omniroute-*` pris en dernier et jamais un alias qui dit Anthropic ; détail : `doctrine/releve-modele.md`, section « OmniRoute, réservoir cloud gratuit » (28/09/2026), et `~/.claude/CLAUDE.md`, section OUTILS INSTAGRAM-9. Non vérifié : si un siège Anthropic appelé par OpenRouter tombe sous `engine/hooks/colonne-fiabilite/api_facturee_gate.py`, qui ne nomme pas OpenRouter.

## Forward-compat V2
Boucle, routage et gate exposent un contrat propre que l'orchestrateur de l'app V2 pilotera (une requete, l'orchestrateur cale N et le manifeste qualite, l'essaim tourne, la reponse est notifiee). Rien de cable en dur qui bloque ce raccordement.

## Composition
Compose, ne double pas : llm-council (machinerie native, mode nominal, que l'essaim amplifie), CRV, skill-check, CT booste ; export-de-competences (transport) ; redondance-multi-canal (survie des porteurs).

## Gardes
- SIÈGE PROUVÉ AVANT TOUT RUN (une sonde de liveliness ne prouve pas un siège : le 06/09/2026, /health/liveliness rendait 200 « I'm alive! » pendant que /v1/models rendait HTTP 500) : un siège essaim est compté seulement si engine/fleet/gateway-primary.py rend 0 (/v1/models 200 ET une complétion HTTP 200 à contenu non vide sous 60 s par modèle du manifeste) ET si l'identité du modèle répondant est PROUVÉE, par (i) une requête à repli désarmé (fallbacks: [], num_retries: 0) ou (ii) l'en-tête x-litellm-model-id / x-litellm-model-api-base coïncidant avec le modèle demandé. Sans l'une des deux, le siège s'écrit MUET(identité non prouvée) ; un siège qui ne répond pas s'écrit MUET(timeout <s>), jamais 0. Aucun siège prouvé = ESSAIM_INDISPONIBLE, N=0 déclaré en tête du verdict, délibération tenue en natif, de plein grade, jamais différée. N=0 sur toute surface sans shell atteignable ; sur Claude Chat Claude.ai, pont-agir connecté EST un shell et la même règle par siège s'applique. Machinerie native = mode NOMINAL de plein grade ; essaim = amplificateur best-effort par siège prouvé, jamais un prérequis ni un grade (canon : doctrine/moteur-de-rigueur.md).
- Le gate qualite est EXTERNE aux modeles ; aucun membre ne shortcut une etape qualite decidee en amont.
- ESCALADE : sur doute de fond ou de trajectoire, proposer avec un plan d'action concret, ne pas trancher seul. [SUPERSÉDÉ le 07/12/2026 pour « proposer avec un plan d'action concret, ne pas trancher seul » : ne plus remonter à l'humain un doute de fond ou de trajectoire qui ne touche pas le cœur de La Solution ; reste en vigueur : le plan d'action concret, et la remontée d'un vrai choix stratégique qui touche le cœur de La Solution ou d'un effet irréversible, le reste se tranche seul et se dit ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026 (double verrou), `lessons/2026-07-22-procuration-elargie-chef-absolu.md`]
- VOTE MINORE, PAS DE CASTE (ordre 05/07, generalise 03/08) : toute IA peut etre candidate ET presidente. Un vote porte par un juge sur sa propre entree compte pour 0,5 et declenche un tour de reflexion supplementaire hors mode economique ; il n'est JAMAIS exclu. Anonymisation du pool, accord inter-juges exige, toute exception signalee (section dediee).
- RELECTEUR RIVAL HÉTÉROGÈNE : auteur et relecteur rival ne partagent jamais le fournisseur (un Claude ne relit pas du Claude en adversaire) ; le score /100 d'un président ne porte jamais sur sa propre sortie. Run différé : pas d'adversité hétérogène simulée avec une seule famille. [SUPERSÉDÉ le 07/12/2026 pour « le score /100 d'un président ne porte jamais sur sa propre sortie » : ne plus interdire ce score ; un modèle PEUT scorer sa propre sortie, le score compte pour une demi-voix et se trace ; reste en vigueur : le relecteur rival d'un autre fournisseur, sans adversité simulée ; règle en vigueur : section « Autotune des paramètres d'inférence + scoring /100 tranché », point SCORING, et section « Vote MINORE, pas de caste », 03/08/2026]
- MAXIMES COMPLETES (re-run 2026-06-25) : auto-preference = INCIDENT M7 (pas qu'une alerte) ; escalade GRADUEE M8 (forte=livre / robuste-non-unanime=livre+flag / split=escalade) ; verdict integral DEVERSE au repo + pointeur (extension a volonte) ; fallback jury si externes indispo. Section dediee ci-dessus.
- Budget : au-dela de 75% d'une limite, reserver le modele aux taches a enjeu (l'humain, un proche).

---

## [EXTENSION 30/06 - moteur de sélection + calibration (Phase 1 cloud)]

## MOTEUR DE SELECTION (5 etapes, EN AMONT de la boucle) [doctrine additive]

> Ce moteur s'execute AVANT l'etape 1 de la boucle (eventail aveugle). Il ne touche ni la boucle 5 etapes (eventail -> recoupement -> elevation -> escalade -> reponse) ni la regle du VOTE MINORE, qui restent intactes. Il REMPLACE l'improvisation du "combien + lesquels + a quel effort" par une chaine deterministe. Curseurs HAUTS par defaut : le vrai gaspillage n'est pas le token, c'est le resultat non conforme qui force un 2e prompt (tres energivore si la requete etait exigeante). Biais par defaut = SUFFISANCE/JUSTESSE ; la frugalite ne s'applique qu'au reellement trivial.

**Etape S1 - CLASSER LE BESOIN.** Avant tout chiffre, qualifier la requete sur quatre axes :
- GARDE ASYMETRIQUE : dans le doute sur l'enjeu, ARRONDIR AU-DESSUS. On ne sous-classe jamais par economie ; on sur-classe par prudence.
- DECLENCHEURS DURS D'ENJEU (forcent enjeu >= important, sans discussion) : tiers nomme ou famille ; juridique ; sante ; finance ; identifiants/secrets ; action irreversible. Un seul suffit.
- SCORE DE CONFIANCE du classement : a quel point la qualification d'enjeu est-elle sure ? Confiance basse = appliquer la garde asymetrique (arrondir au-dessus).
- BESOIN_FRESHNESS : la requete exige-t-elle du frais (donnee qui peut avoir bouge) ? Si oui, brancher la fraicheur-multi-source en plus du substrat.
Sortie de S1 = un niveau d'enjeu {trivial, courant, important, critique} + flags (confiance, freshness). Spec complète = le classifieur d'enjeu, spécifié dans `state/essaim-expansion.md`, section « VERSION CORRIGÉE des points fautifs », paragraphe « §3 étape 1 - durcir la classification » (aucun fichier propre au dépôt ; le nom « classifieur-enjeu » n'a jamais eu de fichier).

**Etape S2 - ARBITRER N (0-10).** Du niveau d'enjeu + complexite, deriver le nombre de modeles reels de l'eventail. 0 = aucun siege essaim (aucun siege prouve par la passerelle, requete purement mecanique, ou choix trace) ; trivial ~3 ; courant 3-5 ; important 5-8 ; critique jusqu'a 10. N est le COMBIEN de sieges supplementaires, jamais le SI de la deliberation : la machinerie native tourne dans tous les cas, et N=0 est un etat declare, pas un echec.

**Etape S3 - CHOISIR QUELS MODELES.** Selectionner les N par recherche reelle (comme la section "Selection des modeles"), sous trois contraintes :
- PROFIL : matcher la nature de la tache (raisonnement, code, vision, vitesse, langue) au profil de chaque modele retenu. La LANGUE est un FILTRE de profil (attribut langues{fr,en,ar_msa} du registre), JAMAIS une classe de modeles.
- DIVERSITE : un eventail heterogene (familles/fournisseurs differents) ; pas N variantes du meme moteur, sinon le recoupement perd son sens.
- VOTE MINORE (rappel, contrainte dure) : qui jugera a l'etape 3 (elevation) PEUT sieger dans le pool qu'il juge, son vote sur sa propre entree valant 0,5. La selection du banc de juges n'a donc plus a exclure qui que ce soit ; elle vise la DIVERSITE de fournisseurs, qui reste la vraie garde contre les angles morts partages.

**Etape S4 - CALIBRER (modele, effort, ROLE).** Chaque modele retenu ne part JAMAIS nu : on lui attache un couple (modele, effort) + un ROLE.
- EFFORT derive du niveau d'enjeu (table d'effort canonique ci-dessous), pas d'un reflexe d'economie.
- ROLE : candidat de l'eventail / juge-president (elevation) / elevateur.
- GARDE DE ROLE : un JUGE ou un ELEVATEUR ne tourne JAMAIS sous un effort < high. Juger ou elever sous-calibre, c'est valider a l'aveugle ; le role haut impose l'effort haut, independamment de l'enjeu global de la requete.

**Etape S5 - GATE.** Fixer le MANIFESTE QUALITE (CRV / council / CT booste / skill-check) et le poser, EXTERNE aux modeles, comme l'exige le gate qualite uniforme existant. S5 alimente directement le gate deja decrit ; il ne le duplique pas, il en est l'amont chiffre.

---

## REGLE D'OR DU MOTEUR DE SELECTION

> **Aucun siege ni stage n'est lance avec un nom de modele NU. Chacun porte un couple (modele, effort) derive du besoin declare.**

Un nom de modele seul (`gpt5`, `opus`, `deepseek-reasoner`...) est une commande INCOMPLETE : sans effort attache, l'orchestrateur improvise, et l'improvisation tire vers le bas (frugalite par reflexe) la ou le besoin demandait le haut. Tout point d'entree de l'essaim - un siege de l'eventail comme un stage du pipeline qualite - se refuse a accepter un modele nu. Le couple (modele, effort) se derive du besoin classe en S1, jamais d'une habitude.

---

## MAP "type de stage -> (modele, effort)" [TABLE D'EFFORT CANONIQUE - SOURCE UNIQUE]

Chaque stage du pipeline de rigueur porte son couple. Effort minimal par stage (la garde asymétrique peut arrondir au-dessus, jamais en dessous). **C'est la SEULE table d'effort canonique de l'essaim** ; tout autre artefact (dont le runner et son mapping `EFFORT` côté deploy) POINTE ICI et traduit ces niveaux en paramètres, sans recopier une table divergente. Extension connue : `routeur-semantique-modeles` (section « Rapport à la table MAP de l'essaim ») l'étend par l'axe MODÈLE Claude et la règle +1, en la pointant sans la recopier ; en conflit avec un plancher de rôle, MAX par axe, un plancher relève et ne plafonne jamais. CARVE-OUT des sièges FAMILLE CLAUDE (accepté le 12/12/2026, signal SIG-2026-07-10T044739Z) : leur couple (modèle, effort), fallback llm-council mono-modèle compris, se dérive par ce routeur (point de branchement d) ; il couvre le choix du TIER intra-famille Claude (part de l'étape S3) et l'effort (étape S4) ; le bump +1 reste intra-famille, donc la contrainte de DIVERSITÉ de S3 (familles et fournisseurs différents) et le COMBIEN restent ici, et les autres fournisseurs restent entièrement le territoire de l'essaim.

| Type de stage | Effort minimal | Note |
|---|---|---|
| Candidat d'eventail (trivial/courant) | medium | frugalite reservee au reellement trivial ; trivial ET courant = medium (jamais en dessous d'un reglage d'effort, pas qu'un cap de tokens) |
| Candidat d'eventail (important/critique) | high | l'enjeu remonte l'effort de tout l'eventail |
| Juge-president (elevation, etape 3) | high (plancher dur) | garde de role : un juge jamais sous high, MEME sur une requete "courante" |
| Elevateur (etage CRV / Elevateur CT booste) | high (plancher dur) | elever sous-calibre = ne pas elever |
| CRV (cycle rigoureux de verification) | high | la verification pre-prod ne se brade pas |
| Council pre-conception | medium | releve a high selon enjeu, arrondi au-dessus dans le doute (un seul barreau de l'echelle a 5, jamais un cran « medium-high ») |
| CT booste (#1 angles morts / #2 durabilite / #3 validation) | high | les 10 sieges portent chacun leur couple |
| skill-check (front / back) | medium | audit de competences, releve si enjeu critique |

Correspondance enjeu -> effort effectif (gravee une fois ici, traduite a l'identique par le runner) : **trivial = medium, courant = medium, important = high, critique = high**. Le **plancher de role** (juge-president / elevateur = high) PRIME sur l'enjeu : un juge sur une requete "courante" tourne quand meme a high. Cote runner, c'est `effort_for(enjeu, role)` qui applique d'abord l'enjeu puis releve au plancher de role - jamais l'inverse. Renvoi mutuel : le plancher enjeu du routeur (`routeur-semantique-modeles`, table de routage, ligne « PLANCHER enjeu », barreau du sommet / xhigh en reco pour critique, doctrine partagée ou irréversible) RELÈVE cette correspondance pour les sièges Claude ; pas de contradiction (MAX par axe, le plus haut gagne), et si l'une des deux échelles d'enjeu bouge, l'autre se relit dans la même opération.

---

## COUNCIL / CT BOOSTE / CRV RATTACHES AUX WORKFLOWS

Le gate qualite n'est pas un controle PONCTUEL en bout de chaine : sur chaque prompt important, council / CT booste / CRV / skill-check forment une ORCHESTRATION attachee au WORKFLOW de la requete - vigilance + verification + garanties tout le long de la chaine de traitement, de la classification (S1) a la reponse consolidee (etape 5 de la boucle). Le manifeste qualite (S5) decrit CE workflow ; les etages du moteur de rigueur (cycle-rigoureux-verification, etage 0 = le manifeste, porte par l'orchestrateur seul) le deroulent en NATIF (sous-agents ou taches Workflow, un contexte par siege). Cote infra, le runner (`essaim_run_v5`, PREVU -- non materialise a ce jour, cf. encart d'etat en tete) n'est qu'un fournisseur de sieges supplementaires, jamais la couche d'execution de la machinerie.

RÈGLE DES 5 MINUTES (RÉFLEXE, PAS une cible de latence). Dès que la réflexion / le traitement d'un prompt va dépasser ~5 min, le réflexe est : (1) l'ENVOYER SOUS WORKFLOW (orchestration en arrière-plan, ne pas bloquer l'utilisateur en synchrone) ; (2) EXPLIQUER à l'utilisateur ce qui a été lancé, avec le langage et le niveau adaptés à lui ; (3) donner une ESTIMATION de durée (basée, Chat comme Code, sur la calibration de la jauge auto-apprenante : estimé vs réel -> apprentissage continu). On ne RÉDUIT JAMAIS la réflexion nécessaire à la qualité : conformité d'abord ; un résultat non conforme rendu vite est le gaspillage maximal (il force un 2e prompt). Le gate reste EXTERNE aux modèles ; aucun siège ne shortcut une étape qualité pour tenir un chrono. La règle des 5 minutes route VERS le workflow, elle ne raccourcit PAS son contenu. Réflexe inscrit au chantier essaim-cloud-phase1 (`work/essaim-v2/deploy-spec-phase1.md`, et son écrivain unique `state/registre-capacites.yaml`). Formule d'ETA (estimation + marge de 20 % de l'estimation, bornée entre 2 et 10 min, arrondie à la minute supérieure) : CLAUDE.md du dépôt, puce DIVISION & TEMPS / PARALLÉLISME SYSTÉMATIQUE.

---

## NOTE LANGUE

**Darija : gelee V2, hors essaim.** Aucun modele de l'essaim ne route ni ne traite le darija (comprehension insuffisante, tests faits). Aucune dimension, aucun score, aucune specialite darija dans la selection ou la calibration. Le multilingue FR / EN / arabe-MSA reste OK (la langue est un FILTRE de profil en S3, pas une classe de modeles). A V2, un scout vocal dedie prend la langue en charge (transcription brute transmise a la chaine, dictionnaires de langues synchronises, routage user + langue) - hors perimetre essaim jusque-la.

---

Section produite en cohérence additive avec `skills/essaim-multi-modeles/SKILL.md` (le corps canonique ; l'ancien chemin `[profil-utilisateur]        Claude skills\l\delivered\essaim-multi-modeles\SKILL.md` n'existe plus) : la boucle 5 étapes (éventail -> recoupement -> élévation -> escalade -> réponse) est préservée telle quelle, et la garde anti-auto-préférence y prend sa forme corrigée du VOTE MINORÉ ; le moteur de sélection s'insère strictement en amont de l'étape 1, et la map d'effort / le gate-attaché-workflow étendent le "Gate qualité uniforme" et le pipeline du moteur de rigueur sans les dupliquer. La table d'effort ci-dessus est la source unique : le mapping `EFFORT`/`effort_for` du deploy-spec la traduit sans la dédoubler.

## LOCAL-FIRST (pointeur doctrine, ordre 2026-07-16)
Par défaut, tout traitement LLM DÉLÉGABLE (worker/essaim, scoring, transcription, résumé/extraction de masse) se route vers le LLM LOCAL de la flotte (LiteLLM :4000 / Ollama :11434 [noeud]-[noeud], [noeud] amiral qwen3:30b-a3b) = coût token 0 ; escalade cloud = exception JUSTIFIÉE en un mot (palier de matérialité). [CORRIGÉ le 07/12/2026 : « [noeud] amiral qwen3:30b-a3b » n'existait plus du 03/07 au 19/10/2026 (Ollama de [noeud] mort, celui de [noeud] éteint, tous deux réinstallés le 19/10) ; nœud et modèle par classe de travail : table mesurée de doctrine/local-first.md, section « Ce que la sonde du 19/10 a trouvé »] [SUPERSÉDÉ le 07/12/2026 pour « worker/essaim » : ne plus router en local par défaut une délibération dont le jugement est le livrable ; reste en vigueur : le travail mécanique délégable va au local ; règle en vigueur : section « Composition du banc : la QUALITÉ d'abord », greffe du 14/08/2026]
Maison du principe : doctrine/local-first.md (gachette per-tour G11).


<!-- greffe-juges-raisonnants-2026-08-12 -->

## Un modèle raisonnant est INAPTE au rôle de juge sans recalage (gravé le 12/08/2026)

_Mesuré le 12/08/2026 sur l'essaim de jugement du chantier `choixcatalogue-doulgeridis`, tour 1,
substrat local Ollama. Complète « Selection des modeles » sans la redire : ce n'est pas un critère
de QUALITÉ du modèle, c'est un critère d'APTITUDE AU RÔLE._

Un rôle de juge demande une sortie COURTE et FORMATÉE, un verdict par candidat. Un modèle raisonnant
dépense son budget `num_predict` ENTIER dans son raisonnement et n'atteint jamais la sortie. Les deux
cas mesurés le même jour, même prompt, même substrat :

- `gpt-oss:20b` rend **0 caractère** dans `message.content` : tout part dans `message.thinking`.
- `qwen3:30b-a3b` rend **1923 caractères de raisonnement et zéro verdict**.

`think=false` NE SUFFIT PAS : le champ se tait, le budget part quand même.

**Parade, dans cet ordre.** (1) Pour un rôle de juge, prendre un modèle NON raisonnant ; mesurés
aptes le même jour, quatre laboratoires distincts : `gemma4:26b`, `ERNIE-4.5-21B`, `glm-4.7-flash`,
`qwen2.5:14b`. (2) Si un raisonnant est imposé, relever `num_predict` **au-delà de 1200** ET lire
`message.thinking` en repli quand `message.content` est vide.

Table mesurée des classes de travail par nœud (débits, `gpt-oss:20b` jamais pour un TRI, `qwen3:30b-a3b` toujours appelé avec `format` et `num_predict`) : `doctrine/local-first.md`, section « Ce que la sonde du 19/10 a trouvé » ; routeur local qui vérifie que le modèle nommé existe sur le nœud : `engine/fleet/llm-local-router.py` (ajout du 07/12/2026).

**Garde de dépouillement, distincte et non négociable** : un verdict absent n'est pas un verdict
neutre. Un juge qui rend 0 caractère se compte comme JUGE MANQUANT, jamais comme abstention, sinon
l'unanimité se fabrique sur un panel amputé et le dépouillement déterministe ment. Cf. « Gate qualite
uniforme ».


<!-- greffe-composition-du-banc-qualite-dabord-2026-08-14 -->

## Composition du banc : la QUALITÉ d'abord, et l'arbitrage avec le local-first

_Greffe du 14/08/2026, née d'une correction directe de l'humain : « ne prends pas QUE des
modèles locaux comme la dernière fois, les perfs et la qualité des IA sont la priorité dans
la sélection »._

### La frontière avec `[competence-privee]`

Les deux règles semblaient se contredire, elles ne se contredisent pas. La ligne de partage
tient en une question fermée :

> **Est-ce que la QUALITÉ DU JUGEMENT est le livrable, ou est-ce que le livrable est un
> travail mécanique dont on vérifie le résultat autrement ?**

- **Travail mécanique délégable** (classification de masse, extraction, transcription, scoring
  sur grille, brouillon vérifiable) : le local-first s'applique en plein. C'est le domaine de
  `[competence-privee]`, et il ne bouge pas.
- **Délibération dont le jugement EST le livrable** (essaim sur une copie client, council,
  arbitrage éditorial, architecture, décision stratégique) : le local-first NE S'APPLIQUE PAS.
  On prend les meilleurs modèles disponibles, point. Un banc local sur une question de goût
  rend un consensus de modèles moyens, ce qui est pire qu'un seul bon modèle.

Le coût n'entre pas dans cet arbitrage. Une brochure client mal écrite coûte plus qu'un banc
de dix modèles de tête.

### La diversité de FOURNISSEURS n'est pas la diversité de modèles

Dix modèles d'une même maison partagent leurs angles morts. Le banc se compose donc par
**fournisseur distinct**, un siège par maison, et on prend le modèle de TÊTE de chaque maison.
Banc tenu le 14/08/2026 sur la brochure [societe], dix maisons : OpenAI, Anthropic, xAI,
Google, DeepSeek, Moonshot, Z-AI, Qwen, Mistral, MiniMax.

Mistral mérite un mot : sur une copie en français de registre haut, une maison française tient
une lentille que les neuf autres ne tiennent pas. Le choisir n'est pas de la courtoisie.

### Le roster se RÉSOUT en live, il ne se grave jamais

Les identifiants de modèles bougent de semaine en semaine. Graver `openai/gpt-5.6-sol-pro`
dans une compétence, c'est graver une panne différée. La règle est de **lister le catalogue au
moment du run** (`GET /api/v1/models`), de trier par date de création décroissante, et de
prendre le premier de chaque maison qui n'est ni un `:free`, ni un `-mini`, ni un `-lite`,
ni un `:batch`.

### Un siège qui pend n'attend pas, il se remplace

Mesuré le 14/08/2026 : deux sièges sur dix ont pendu sans jamais répondre ni lever d'erreur,
pendant que les huit autres rendaient en moins de deux minutes. Ce n'est pas un problème de
prompt, c'est un fournisseur qui ne répond pas ce jour-là.

Conduite : **chaque siège porte une liste de substitution**, d'abord un autre modèle de la même
maison, puis une maison de secours. Le timeout d'appel se cale sur trois à quatre fois le
temps du plus lent qui a réussi, jamais sur une valeur généreuse. Un `timeout=900` fait
attendre un quart d'heure sur un siège mort et bloque la phase entière.

Et surtout : **l'index de phase se reconstruit depuis les FICHIERS RÉELLEMENT ÉCRITS**, jamais
depuis le dictionnaire en mémoire du harnais. Un harnais tué en cours de route laisse ses
sorties sur le disque et son index nulle part.

### Le pont a un plafond, la chaîne se lance détachée

Un essaim ne tourne jamais DANS le tuyau du pont : il se lance en processus détaché avec ses
sorties redirigées, et on le SONDE. Mieux encore, on chaîne les phases DANS le script détaché
(`subprocess.run` d'une phase à la suivante) pour ne pas avoir à réveiller le pont entre deux.
Chaque réveil est une occasion de mourir sur un plafond de deux minutes.

## L'étiquette voyage DANS le résultat, jamais à côté (gravé le 09/09/2026)

Un orchestrateur lance N ouvriers, en récupère les rendus, puis les ré-étiquette pour dire qui a
produit quoi. Ce dernier geste est celui qui casse, et il casse en silence.

**Le mécanisme.** Quand un ouvrier meurt, sa case vaut `null`. Un `filter(Boolean)` compacte la liste,
et tout `map((x, i) => ETIQUETTES[i])` qui suit lit une liste d'étiquettes restée à sa longueur
d'origine : chaque survivant hérite du nom de celui qui l'a précédé dans la mort. Mesuré le
03/09/2026 sur un run de deux fusionneurs, dont l'un a heurté le plafond de session : le rendu
survivant portait le nom de l'autre personne, et il a fallu six jours et une relecture du contenu pour
s'en apercevoir.

**Pourquoi c'est pire qu'une perte.** Une case manquante se voit. Un rendu complet, cohérent et mal
attribué ne se voit pas : il ferme la question au lieu de l'ouvrir, et le travail de l'ouvrier mort
n'est jamais réclamé.

**La règle.** Chaque ouvrier renvoie son PROPRE identifiant dans sa sortie structurée ; l'agrégateur
le LIT, il ne le recalcule jamais par position. Si une position doit servir, apparier AVANT de
filtrer, jamais l'inverse. Et le rendu d'un ouvrier mort s'écrit explicitement comme mort, avec son
nom, plutôt que d'être retiré de la liste.

**Le geste de lecture, symétrique et gratuit.** Sur un run terminé, lire les ÉCHECS avant le RÉSULTAT.
Un statut `completed` décrit la terminaison de l'orchestrateur, jamais l'aboutissement des ouvriers ;
et un résultat qui ne porte que des COMPTES (« 170 faits ») a laissé sa matière dans les transcripts
des agents, où elle mourra avec la session si personne ne va la chercher.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « l'essaim », « lance l'essaim », « essaim multi-modèles » se transcrivent « les saints », « l'essai », « lance les seins », « et ses multimodèles », « essai multi modèle ». Dans le contexte d'une délibération ou d'un vote de modèles, les prendre pour l'essaim sans demander.
- **Sortie parlée.** Ni liste d'identifiants de modèles, ni scores sur cent, ni tableau de votes, ni sièges muets ne se lisent : le verdict intégral se déverse au dépôt, et la voix rend la réponse consolidée en deux ou trois phrases, avec l'état de l'essaim dit en clair (« trois modèles prouvés » ou « aucun siège prouvé, délibération tenue en natif »).
- **Étape évidente non demandée.** Choisir le nombre de sièges, résoudre la liste des modèles en direct, remplacer un siège qui pend : rien de cela ne se demande. Seule l'escalade sur doute de trajectoire remonte à l'humain, en une phrase avec un plan concret. [SUPERSÉDÉ le 07/12/2026 pour « Seule l'escalade sur doute de trajectoire remonte à l'humain » : ne plus remonter à l'humain un doute de fond ou de trajectoire qui ne touche pas le cœur de La Solution ; reste en vigueur : le plan d'action concret, et la remontée d'un vrai choix stratégique qui touche le cœur de La Solution ou d'un effet irréversible, le reste se tranche seul et se dit ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026 (double verrou), `lessons/2026-07-22-procuration-elargie-chef-absolu.md`]
- **Travail de fond, toujours.** Un run d'essaim dépasse la conversation : il part en processus détaché côté machine (`spawn-cli-autonome` ou pont AGIR), phases chaînées dans le script, et l'ouvrier écrit le verdict, commite et notifie seul. La voix annonce ce qui part et rend la main.
- **Limite de l'outil d'attente.** Jamais « j'attends la fin de l'essaim puis je rédige » : après expiration, seule la LECTURE des fichiers de verdict marche. On lit d'abord les ÉCHECS, puis le résultat déjà écrit par l'ouvrier.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.


<!-- greffe-banc-au-palier-2026-12-08 -->

## Le banc se résout au PALIER de chaque maison, jamais à la seule date (gravé le 08/12/2026)

_Leçon `lessons/2026-12-08-chat-18-brochure-societe-v10.md`, L1. Récidive du 17/09/2026 (« Gemini Pro manqué, Mistral
Medium au lieu de Large », classé alors « réglage local »)._

La règle « trier par date de création, prendre le premier de chaque maison » ci-dessus (section « Le roster se
RÉSOUT en live ») est INCOMPLÈTE : mesuré le 08/12/2026 sur la brochure [societe] v10, elle a pris
`openai/gpt-5.6-luna-pro` (Luna < Terra < Sol, même date), `qwen/qwen4-35b-a3b` (petit MoE plus récent que
`qwen/qwen4-max`) et n'a trouvé AUCUN siège Google (préfixe `google/gemini-3` périmé ; la famille est
`gemini-4-carbon` frontière, `-neon`, `-hydrogen`).

Quatre questions fermées, avant de lancer :
1. Le siège de chaque maison est-il son modèle de TÊTE, lu au prix et à la description du catalogue
   (« flagship », « frontier ») et non à la seule date ? Non = corriger le banc.
2. Chaque maison voulue a-t-elle un siège (préfixe générique, `google/gemini-` et non `google/gemini-3`) ? Une
   maison sans siège est un trou à combler avant le run, jamais un oubli constaté après.
3. Les modèles raisonnants portent-ils `"reasoning": {"effort": ...}`, et le runner lit-il `finish_reason` et
   garde-t-il la réponse brute quand le contenu est vide ? Sans cela, Fable, GLM, DeepSeek et Qwen rendent VIDE.
4. `max_tokens` est-il calé sur la sortie demandée (8 000 à 12 000 pour 3 500 signes) ? Un 402 sur un modèle de
   tête avec 32 000 est le plafond de crédit OpenRouter, pas une panne : baisser, puis seulement conclure.
Référence de runner : `[racine-locale]` (sièges explicites + relance à effort bas).
