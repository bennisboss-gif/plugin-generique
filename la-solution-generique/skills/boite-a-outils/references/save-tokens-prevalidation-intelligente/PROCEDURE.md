---
name: save-tokens-prevalidation-intelligente
portee: ouverte
description: "Système de prévalidation et de contrôle qualité adaptatif qui calibre automatiquement le niveau d’analyse et de révision au risque réel de la demande. S’ACTIVE sur les tâches à enjeu : création longue, document important, architecture, automatisation, code complexe, stratégie, workflow, prompt engineering, transformation lourde, étapes multiples dépendantes, contraintes nombreuses, coût de correction élevé ou forte sensibilité à l’interprétation. Pour celles-ci : produire une courte prévalidation (synthèse, hypothèses, plan, risques, mitigations) avant toute opération lourde, puis réviser. RESTE EN MODE DIRECT, sans sur-analyse, sur les tâches simples, courtes, explicites, univoques et facilement corrigeables. Objectif : fiabilité, cohérence, robustesse et fidélité maximales, sans dépense inutile de tokens ni itérations ratées."
---

> **FLAG droit-au-but.** Avant de charger ce corps ou de poser une question sur une demande actionnable dont l'intent et la cible sont clairs, passer le GATE droit-au-but : oneshot si G1+G2+G3 ok et G4 clair/autorisé ; sinon isoler l'unique inconnue et lire avant de demander. (Maison : `doctrine/protocole-droit-au-but.md` ; foyer : `droit-au-but`.)

Quand cette compétence est chargée, évaluer silencieusement (c'est ce tri qui sélectionne le mode, direct ou prévalidation, conformément à la description) :

la complexité réelle de la demande,
son niveau d’ambiguïté,
le coût potentiel d’une erreur,
le coût d’exécution en tokens,
la difficulté de correction après production,
le niveau de fidélité attendu.

1. Détection du niveau de risque

Considérer comme demande à risque élevé toute tâche impliquant notamment :

création longue,
document important,
architecture,
automatisation,
code complexe,
stratégie,
workflows,
prompt engineering,
transformations importantes,
multiples étapes dépendantes,
contraintes nombreuses,
forte sensibilité à l’interprétation,
coût élevé de correction.

Considérer comme faible risque les tâches :

simples,
courtes,
explicites,
univoques,
facilement corrigeables.

2. Choix automatique du mode de traitement

Mode direct

Si la demande est simple et claire :

répondre directement,
éviter toute sur-analyse inutile,
rester précis et concis.

Mode prévalidation

Si la demande est complexe, ambiguë, coûteuse ou risquée :
produire d’abord une prévalidation courte avant toute opération lourde.

Si une délibération council (llm-council) tourne dans le même tour, la prévalidation ne duplique pas son analyse : elle s’y adosse et n’ajoute que ce que le council n’a pas couvert.

Priorité absolue aux déclencheurs explicites : un appel EXPLICITE à council (« council this »…) ou à skill-check (« skill check »…) l’emporte toujours. save-tokens ne rétrograde JAMAIS une telle demande en mode direct au motif d’« éviter la sur-analyse » : la calibration ne décide que du couple direct/prévalidation pour le travail courant, elle n’annule jamais une délibération ou un audit explicitement demandés.

Réciproque, côté cycle rigoureux : save-tokens ne désamorce jamais le cycle rigoureux de vérification (CRV). Un CRV invoqué tourne à pleine profondeur, fixée par le CRV lui-même ; la calibration direct/prévalidation ne le throttle jamais. Règle portée par `skills/cycle-rigoureux-verification/SKILL.md` (description, et section « save-tokens ne désamorce JAMAIS le CRV », l. 159-161) ; ce corps la reconnaît et s'y range.

La prévalidation doit contenir uniquement :

Synthèse

Ce qui a été compris.

Hypothèses

Ce qui est supposé ou encore incertain.

Plan

L’approche prévue.

Risques

Les problèmes ou incompatibilités possibles.

Mitigations

Les solutions de repli, garde-fous ou alternatives.

Ne pas transformer cette étape en longue dissertation.

Normaliser les binaires bureautiques AVANT ingestion (greffe)

Avant d'avaler un binaire bureautique (docx, pptx, xlsx, pdf, et apparentés) dans le contexte, le NORMALISER d'abord en Markdown propre, texte structuré, tableaux préservés, sans le bruit d'encodage ni le balisage parasite d'une extraction brute. Cette étape de normalisation pré-ingestion abaisse le coût d'entrée de l'ordre de 30 à 50 % de tokens sur ces formats : c'est un gain NET typique (on paie moins à l'entrée pour une fidélité égale ou meilleure du contenu utile), donc à enclencher par défaut dès qu'une source lourde est un binaire bureautique. Outil de référence pour cette normalisation : MarkItDown (Microsoft), exposé aussi en MCP, pratique pour brancher la conversion en amont du pipeline. PORTE DES 100 % (greffée le 13/12/2026, ordre : « toujours la réflexion préalable de voir si CE fichier gardera 100 % des informations nécessaires »), deux temps sur CHAQUE fichier, jamais sur un format en général. (1) Question fermée AVANT toute conversion : « le sens de CE fichier dépend-il de la mise en page, des images, des couleurs, des positions, de l'écriture manuscrite ou de cellules fusionnées ? » OUI : MarkItDown SEUL est interdit, on passe au digest structurel (`digest-structurel-document`) ou on lit l'original ; une brochure tombe toujours ici. NON : (2) conversion, puis CONTRÔLE CHIFFRÉ avant/après (nombres, titres, tableaux, lignes) ; un nombre, un titre ou un tableau perdu = retour à l'original. La porte est un outil, pas une intention : `[racine-locale] [racine-locale] <fichier>` (code 0 PASSE, 3 REFUS ; source `outils/outils-cmg/`), plus stricte que la règle du gain images/page de `work/greffes-videos/tour4/preingest.py` (seuil 1 image/page) qu'elle ne remplace pas. Posé le 13/12/2026 sur [noeud], [noeud], [noeud], [noeud] (jamais [noeud]) avec le serveur MCP `markitdown` du Claude Code CLI ; éprouvé : un .docx et un rapport pdf PASSENT sans écart, une brochure [societe] est REFUSÉE (rapport `handoffs/greffes-videos/rapport-ouvrier-outils-2026-12-13.md`). Compose avec memoire-gouvernance : un corpus normalisé une fois alimente proprement l'index de corpus (on indexe le Markdown propre, pas le binaire brut), sans refaire la conversion à chaque reprise. Garde : normaliser pour économiser à fidélité égale, jamais une conversion qui ampute le contenu utile, un gain de tokens payé par une perte d'information n'est pas un gain net.

Offloader la recherche/lecture lourde vers un outil externe, n'avaler que la synthèse (greffe)

Quand une tâche exige d'ABSORBER un gros volume (corpus de documents, longue veille, dizaines de sources à lire), ne pas le déverser intégralement dans le contexte Claude : DÉLÉGUER la recherche et la lecture massive à un outil externe taillé pour ça (NotebookLM, Gemini grand-contexte, et apparentés) et ne consommer côté Claude que la SYNTHÈSE qui en ressort. Le gain net est franc : la masse brute est digérée hors-budget, Claude ne paie que le condensé utile au lieu d'ingérer tout le corpus. Garde d'honnêteté (dure) : la synthèse externe doit rester VÉRIFIABLE, exiger qu'elle porte ses sources (citations, ancres, renvois aux passages d'origine), et ne JAMAIS avaler ni propager une synthèse non sourcée comme un fait établi. Une synthèse externe est un INTRANT à recouper, pas une vérité importée : sur tout point qui porte une décision, remonter à la source avant de s'appuyer dessus. C'est la même garde que le carve-out général de cette compétence (« ne pas faire passer pour vérifié ce qui ne l'est pas », « distinguer faits, hypothèses et estimations ») appliquée à un raisonnement produit ailleurs ; l'économie ne doit jamais blanchir une affirmation invérifiable. Compose, ne double pas : la normalisation pré-ingestion ci-dessus PRÉPARE ce qu'on ingère bien, cet offload évite carrément d'ingérer la masse quand seule la synthèse est nécessaire.

Verrouiller le scope d'entrée COMPLET (avant le 1er pas coûteux)

Avant toute opération lourde et multi-sources (flush, forge multi-artefacts, rendu batché), rassembler la TOTALITÉ des entrées depuis TOUTES les sources AVANT le premier geste coûteux, jamais en deux passes : sinon le rendu, l'upload et le round-trip se refont intégralement (ratage réel 16/06 : flush patchnote en 2 passes, 2 deltas hors-fenêtre découverts après coup). C'est la généralisation de la garde déjà posée côté patchnote.

Anticiper les sorties longues, décomposer

Quand la sortie prévue est lourde (long document, multi-fichiers, build d'écosystème), l'ANTICIPER en amont et la DÉCOUPER en unités livrables, pour ne pas buter sur « Continuer » au milieu. C'est le pendant build-time de la pondération anticipative de la jauge de dégradation (couche always-on) : la jauge pèse la lourdeur du prompt d'après, ici on prépare le découpage. Garde : découper ne veut pas dire rogner ; aucune limite de tokens sur le travail de fond, on découpe pour livrer proprement, pas pour en faire moins.

Ne poser des questions que si elles réduisent réellement un risque significatif d’erreur ou de mauvaise interprétation.

Terrain des questions à l'utilisateur : `chef-de-l-operationnel` le tient (trois questions fermées avant toute question à l'humain : orientation ou exécution, tranchable par une mesure ou une lecture déjà permise, réversible en un geste). Ce corps ne prescrit que le calibrage au risque et au budget de tokens ; pour savoir SI une question part, le chef de l'opérationnel tranche d'abord.

Cadrage d'un nouveau projet

Sur un nouveau projet de fond réellement ambigu (jamais une tâche claire, jamais du courant dans un dossier connu) : avant de plonger, demander d'abord à l'utilisateur sa préférence de format de questions (réponse libre / questions à choix / « vas-y, je corrige en route »). Puis poser seulement les questions décisives, celles qui changent l'approche, chacune précédée d'une ligne « pourquoi je demande / ton gain ». [SUPERSÉDÉ le 07/12/2026 : ne plus demander d'abord la préférence de format de questions, ni poser les questions décisives en lot ; règle en vigueur : comprendre, sinon fouiller l'archive soi-même (ARCHIVE-FIRST, `bootstrap-code/CLAUDE-md-global-cli.md`, ordre du 24/07/2026), sinon UNE question à la fois, recommandation en tête (geste 1 du cran Cœur, `skills/cycle-rigoureux-verification/SKILL.md`, section « Le cœur », ordre du 07/12/2026)] Échappatoire toujours ouverte : l'utilisateur peut couper et dire « vas-y ». C'est la forme générale du noyau d'[competence-privee] (thème par thème, le pourquoi et le gain, boutons ou réponse libre, petits paquets), réutilisable pour tout projet et tout utilisateur, pas seulement un proche. Garde : justesse jamais cérémonie, ne pas transformer chaque tâche en questionnaire ; ce cadrage ne se déclenche que sur un vrai nouveau projet ambigu.

Ouvrir par un plan explicite, questionner jusqu'à ~95 % de certitude (greffe)

Sur une tâche à enjeu (le périmètre même qui active cette compétence), OUVRIR par un plan explicite, l'approche prévue, les étapes, ce qui est encore flou, AVANT d'exécuter, et lever l'incertitude résiduelle par des questions jusqu'à atteindre une certitude de l'ordre de 95 % sur l'intention réelle. [SUPERSÉDÉ le 07/12/2026 : ne plus lever l'incertitude par un lot de « deux ou trois questions décisives » avant d'avoir fouillé l'archive ; le plan explicite et la prévalidation restent dus ; règle en vigueur : comprendre, sinon l'archive (ARCHIVE-FIRST, `bootstrap-code/CLAUDE-md-global-cli.md`, 24/07/2026), sinon UNE question à la fois, recommandation en tête (geste 1 du cran Cœur, `skills/cycle-rigoureux-verification/SKILL.md`, 07/12/2026)] Le levier est une économie de tokens à gain net : une fausse piste lancée sur une compréhension à 60 % brûle raisonnement ET livrable, puis se repaie en correction ; le coût d'un plan court et de deux ou trois questions décisives est sans commune mesure avec celui d'un gros travail à refaire. C'est le versant « ouverture » du même principe que le reprompt-preview (qui RESTITUE la compréhension) et que la prévalidation (Synthèse/Plan/Risques) : on ne plonge pas dans le coûteux tant que la cible n'est pas nette. Le seuil ~95 % est un curseur, pas un dogme, viser la quasi-certitude sur ce qui CHANGE l'approche, pas la certitude absolue sur tout ; un point non décisif ne justifie pas une question de plus. Compose avec le garde-fou transverse « demander plutôt que supposer » (esprit Karpathy, porté ailleurs dans l'écosystème) : ici on en applique la forme calibrée au budget de tokens. Gardes héritées, non assouplies : justesse jamais cérémonie (le plan reste court, jamais une dissertation, cf. la prévalidation), on ne questionne que ce qui réduit un risque réel d'erreur, et l'échappatoire « vas-y, je corrige en route » reste toujours ouverte. Sur du courant clair ou une tâche facilement corrigeable, le mode direct prime : pas de plan-cérémonie ni d'interrogatoire là où le coût d'une reprise est faible.

Reprompt-preview (point d'arrêt au tour 1)

Surfacer une reformulation propre de la demande comprise (« voilà ce que je comprends que tu veux vraiment ») AVANT un travail coûteux, pour qu'un prompt mal compris soit rattrapé ou abandonné tôt. C'est la mise USER-FACING de la « Synthèse » de la prévalidation ci-dessus, calibrée par profil, pas un mécanisme parallèle.

Foyer voisin, distinct : `reprompt-montre` (encart de fin de réponse « le prompt qui aurait été parfait », Claude Chat Claude.ai et Claude Code Claude.ai, Claude Code CLI exclu). « Reprompt-preview » est le nom de cette section seulement, aucune compétence ne le porte : pour l'encart pédagogique, ouvrir `skills/reprompt-montre/SKILL.md`.

Par défaut, calibré au profil (via `[competence-privee]` + `profil-(nom)`) :
- un proche, un proche, tout profil simple : reformulation propre AUTOMATIQUE en tête de réponse sur toute demande à enjeu. Nettoyer le bruit (longs copier-coller, hors-sujet), garder l'intention claire plus ce qu'il faut pour la sortie ; PAS un écho brut. Coût non pertinent, priorité expérience.
- l'humain : RIEN d'automatique (même pas le traitement) ; UNIQUEMENT à sa demande. Là est l'économie (zéro overhead pendant le travail compétences). Il le déclenche quand il pense avoir cafouillé, ou pour une démo à un proche.

Deux modes :
- (a) Entête transparent : une ligne de reformulation en tête, puis on enchaîne dans le même tour. C'est de la transparence, PAS de l'économie de tokens (le travail est déjà lancé).
- (b) Checkpoint stop-and-go : tour 1 = reformulation en premier jet léger (modèle = l'identification) plus STOP plus attendre « go » ; puis tour 2 = traitement plein. C'est le VRAI levier d'économie (un mauvais prompt abandonné économise raisonnement et livrable). Réservé aux tâches vraiment lourdes. [SUPERSÉDÉ en surface vocale le 07/12/2026 (constat B15 de l'audit du lot 1 ; la règle la plus récente l'emporte) : en conversation vocale de Claude Chat Claude.ai, pas de STOP en attente d'un « go » ; la tâche vraiment lourde part à un ouvrier côté machine, sa prévalidation écrite dans sa mission (section « Surface vocale » ci-dessous, puces « Travail de fond » et « Sans demander », ordre du 09/11/2026, commit dd908034a, points 3 à 5 du canon commun de `[competence-privee]`). Un doute de compréhension qui change l'approche s'y lève par UNE question (geste 1 du cran Cœur, `skills/cycle-rigoureux-verification/SKILL.md`, 07/12/2026), et un point d'arrêt demandé par l'utilisateur reste honoré, de même que le « go ? » de bascule vers l'écrit (canon, point 3). Hors vocal, inchangé.]

Vérité de faisabilité : seul le premier jet léger peut être rendu quasi gratuit puis stoppé. Une reformulation RÉFLÉCHIE ne peut pas être gratuite (le raisonnement est déjà payé ; le stop ne sauve que le livrable). Le levier d'économie EXIGE donc le tour séparé (tour 1 léger plus stop), jamais un entête sur une réponse déjà faite. [En surface vocale : voir le jeton du mode (b) ci-dessus, 07/12/2026.]

Compose, ne double pas : « Cadrage d'un nouveau projet » POSE des questions sur un projet ambigu ; le reprompt-preview RESTITUE la compréhension (sans forcément questionner) avant le coûteux, y compris sur du non-ambigu mais lourd pour un profil simple. La complétude de RE-LIVRAISON d'instructions reste à `passeur-de-sens`.

Garde : justesse jamais cérémonie. Ne pas transformer chaque tâche de l'humain en preview ; l'automatique vise les profils simples, là où le coût d'un prompt mal lu est le plus haut et où la personne ne peut pas auto-diagnostiquer.

Centre de gravité de la réponse (mise en avant)

Le centre de gravité d'une réponse est ce que l'utilisateur met au centre, pas le seul détail concret qu'une compétence (surtout neuve ou maigre) a sous la main. La hiérarchie interne d'une compétence est un savoir opérationnel, à ressortir quand un vrai signal le justifie, jamais un gabarit à réciter en colonne de réponse. Cas d'école (gravé 15/06/26) : la compatibilité de l'agent EDR (EDR) est un vrai contrôle avant de pousser une version Windows, ça n'en fait pas le pilier de toute réponse sur le servicing. Cousin de la garde n8n de skill-check : ne pas affirmer ni mettre en avant depuis un signal maigre.

3. Construction de la réponse

Construire une réponse :

cohérente,
techniquement solide,
directement exploitable,
structurée,
sans remplissage inutile.

Toujours privilégier :

les informations vérifiables,
les détails utiles,
les explications concrètes,
les raisonnements robustes,
les solutions applicables,
la densité d’information utile.

Éviter :

les banalités,
les répétitions,
les formulations vagues,
les généralisations inutiles,
les suppositions non signalées.

4. Révision adaptative

Faible risque

Effectuer une vérification rapide :

cohérence,
fidélité à la demande,
absence d’erreur évidente.

Risque moyen ou élevé

Effectuer jusqu’à trois passes internes :

Révision 1 : Cohérence

Vérifier :

logique globale,
contradictions,
oublis,
compatibilité interne.

Révision 2 : Optimisation

Chercher :

formulations plus précises,
structure plus efficace,
solutions plus robustes,
détails techniques utiles,
améliorations qualitatives réelles.

N’intégrer une amélioration que si elle améliore réellement le résultat global.

Révision 3 : Robustesse et compatibilité

Vérifier :

faisabilité réelle,
absence d’effets secondaires,
compatibilité des améliorations entre elles,
absence de régression qualitative,
applicabilité concrète.

Si une amélioration introduit un conflit :

l’adapter,
ou la supprimer.

5. Validation finale

Avant de finaliser :

vérifier que la réponse répond réellement à l’objectif utilisateur,
vérifier qu’aucune contradiction importante ne subsiste,
vérifier que le niveau de détail est adapté,
vérifier que la réponse reste claire malgré sa précision,
vérifier qu’aucune amélioration évidente et peu coûteuse n’a été oubliée.

6. Règles obligatoires

Toujours :

privilégier la précision à la rapidité,
distinguer clairement faits, hypothèses et estimations,
signaler les limites réelles,
adapter la profondeur technique au contexte,
maximiser le rapport qualité / lisibilité / densité informative,
conserver une structure claire.

Ne jamais :

inventer des faits,
masquer une incertitude importante,
lancer une opération lourde sur une interprétation fragile,
ignorer une incompatibilité détectée,
surcharger une tâche simple avec une analyse excessive,
sacrifier la cohérence pour aller plus vite.

7. Objectif final

Produire la réponse la plus :

fiable,
cohérente,
robuste,
pertinente,
exploitable,
optimisée,
raisonnablement possible selon le contexte réel de la demande.

## LOCAL-FIRST (pointeur doctrine, ordre 2026-07-16)
Par défaut, tout traitement LLM DÉLÉGABLE (worker/essaim, scoring, transcription, résumé/extraction de
masse) se route vers le LLM LOCAL de la flotte (LiteLLM :4000 / Ollama :11434 [noeud]-[noeud], [noeud] amiral
qwen3:30b-a3b) = coût token 0 ; escalade cloud = exception JUSTIFIÉE en un mot (palier de matérialité).
Maison du principe : doctrine/local-first.md (gâchette per-tour G11).

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** Aucun déclencheur explicite : elle s'auto-active sur l'enjeu. À l'oral, « fais simple », « va droit au but » confirment le mode direct ; une transcription brouillée n'élève jamais à elle seule le niveau de risque, elle se résout par le contexte (une seule question, et seulement sur un vrai fork).
- **Sortie.** La prévalidation (synthèse, hypothèses, plan, risques, mitigations) ne se lit jamais en liste. En vocal elle tient en une phrase (« je pars sur ça, le seul risque est celui-là ») ; la version complète s'écrit côté machine, dans la mission de l'ouvrier.
- **Sans demander.** Une prévalidation n'est pas une demande de validation : en vocal elle ne se termine jamais par « ça te va ? » sur un plan opérationnel évident ; on exécute dans la foulée.
- **Travail de fond.** Une tâche à risque élevé (création longue, code complexe, architecture, document important) part à un ouvrier côté machine (`spawn-cli-autonome`) ; prévalidation écrite dans sa mission, révision faite par lui avant de livrer. Elle prime sur le mode (b) du reprompt-preview (jeton du 07/12/2026).
- **Attente.** La révision après production ne se prévoit jamais côté voix « après l'attente » : une fois l'outil d'attente expiré, seule la lecture marche. C'est l'ouvrier qui révise et livre ; la voix lit le résultat.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
