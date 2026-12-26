---
name: cycle-rigoureux-verification
portee: ouverte
description: "CRV : Cycle Rigoureux de Vérification : discipline INVOQUÉE de rigueur et de vérification pré-prod. Rend une solution/projet/décision aussi exempt de bugs que possible et sort les axes d'amélioration trouvables hors prod, sans faire passer pour vérifié ce qui nécessite la prod. Garde souveraine : la valeur est dans la MACHINERIE (cœur + cycle), jamais l'habillage ; ne pas la dénaturer par accrétion. DÉLÈGUE toute délibération à llm-council et tout audit à skill-check (compose, ne duplique pas). Modulation anti-cérémonie (complet / cœur) jamais anti-rigueur ; save-tokens ne le désamorce jamais. S'AUTO-DÉCLENCHE via le chef d'orchestre sur tâche majeure, fusion, décision d'archi ou conception de solution, et quand skill-check l'appelle. DÉCLENCHEURS EXPLICITES (réservés à l'exécution, jamais à la reprise) : 'CRV' (oral : 'cé erre vé' ; chez un proche : 'RSV'), 'cycle rigoureux de vérification'. Distinct du reprompt-montré (foyer séparé)."
---

# Cycle Rigoureux de Vérification (CRV)

> Déplacé de la description le 03/12/2026 (plafond de 1024 octets UTF-8, sonde `python engine/sonde_description_octets.py --seulement cycle-rigoureux-verification`) : « (cohérence logique, cas limites, défaillances, intégration) »

Discipline invoquée de rigueur. On l'appelle quand on veut qu'une solution, un projet ou une décision soit aussi exempt de bugs que possible AVANT la prod, et que tous les axes d'amélioration trouvables sans conditions réelles soient sortis. « Rigoureux » qualifie la qualité du résultat, pas la lourdeur du processus.

## Garde de tête : la valeur est dans la machinerie, jamais l'habillage

Née d'un ratage réel (council #1 sur sa propre persona). Le council a été dénaturé : les améliorations successives ont travaillé la **persona**, la surface, pendant que la **machinerie** (relecture en aveugle, les 3 questions, synthèse présidentielle) régressait sur disque, jusqu'à ce qu'il faille la restaurer partout. Le verdict des conseillers, convergent et seul : *le gisement de valeur est la machinerie, pas l'habillage.*

Le CRV ne rejoue pas ça. Son moteur, le cœur + le cycle + la dimension pré-prod, est l'actif. Conséquences gravées :
- Toute évolution future du CRV **renforce ou élargit** le moteur, jamais ne l'enterre sous une couche qui le fait régresser. Enrichir = ajouter une nuance qui élargit la portée (doctrine `skill-check` « élaguer sans rétrécir »), jamais accréter une strate qui contredit ou dénature.
- **Dogfood** : un changement du CRV passe par le CRV.
- **Justesse, jamais cérémonie.** Investir à fond = vérifier pour de vrai, pas allonger pour allonger. La modulation (plus bas) coupe la cérémonie creuse, jamais la rigueur.

**Posture par défaut : part du principe que la solution est fausse (greffe).** La garde de tête a un corollaire opérationnel : la posture de vérification par défaut n'est pas « cherchons s'il reste un bug », c'est *supposer la solution buggée / fausse jusqu'à preuve du contraire*. On ne valide pas une solution parce qu'on n'a rien vu ; on la suspecte activement et on cherche à la casser, et c'est l'ABSENCE de cassure après un effort réel qui devient le signal, jamais l'inverse. Cette inversion de la charge de la preuve est l'antidote au biais de confirmation (et au mode « assistant complaisant » qui veut clore vite) : elle muscle toute la dimension pré-prod en aval. Elle se marie au premortem (causes d'échec présumées d'office) et à la cross-validation adverse (un défaut n'est confirmé que reproduit) plus bas, même esprit : on part du défaut, pas de la réussite.

## Le cœur : toujours présent quand le CRV tourne

1. **Saisir l'intention profonde** : ce que l'utilisateur cherche vraiment, sous la formulation brute. Sur une création, une modification ou un reproche de l'humain, c'est le premier objet du CRV, à tous les crans : s'assurer de l'avoir bien compris, pour que le changement fonctionne réellement ; le raisonnement qui suit (angles, pré-prod) complète cette compréhension, il ne la remplace pas. Test fermé : puis-je dire en une phrase ce qu'il crée, modifie ou reproche, et à quoi on verra que ça marche ? Non : contextualiser d'abord (archives La Solution par `rappel-archive`, la pièce ou l'échange qu'il cite) ; toujours non : lui poser la question, une seule, recommandation en tête. Ordre du 07/12/2026, mot pour mot : « l'idée c'est t'assurer d'avoir bien compris la création, modification, le reproche etc etc que je te fais pour réellement faire en sorte que ça fonctionne que ton raisonnement soit complémentaire à une démarche de bien comprendre ce que je dis et si ce n'est pas le cas d'essayer de contextualiser, s'il le faut en fouillant dans les archives ou me poser la question ».
2. **Réécrire le prompt** comme il l'aurait idéalement formulé, la version qui capture l'intention complète.
3. **Relancer** pour élaguer le hors-sujet ET sortir de nouveaux angles. Même une tâche majeure « simple » peut ouvrir un horizon qu'on n'avait pas vu : ne jamais présumer qu'il n'y a rien à trouver.
4. **Ne jamais perdre l'écosystème entier** : penser la chose dans le contexte de TOUTES les compétences et du chantier, jamais isolée.
5. S'appuyer sur les cas d'école et toute la mémoire disponible.

## La dimension pré-prod : l'élévation

Le CRV n'est pas « réécrire le prompt + lancer des councils ». C'est un **moteur de vérification pré-prod** : énumérer ce qui est vérifiable SANS conditions réelles, le vérifier, et dire honnêtement ce qui ne l'est pas.

À passer en revue selon l'objet :
- **cohérence logique** interne, le raisonnement tient-il bout à bout ?
- **cas limites** et entrées dégénérées ;
- **modes de défaillance**, qu'est-ce qui casse, et que se passe-t-il alors ?
- **intégration à l'existant**, s'emboîte-t-il avec les pièces déjà en place ?
- **cohérence avec les décisions verrouillées** du chantier et les principes de l'écosystème.

**Honnêteté pré-prod (garde dure).** Séparer le vérifiable maintenant du « nécessite la prod / des conditions réelles ». Ne JAMAIS faire passer pour vérifié ce qui ne peut l'être sans prod : fabriquer une fausse assurance est l'inverse exact du but.

**Efficace en compétences.** Utiliser l'existant comme **lentilles de test**, ne pas réinventer : `llm-council` (CT boosté) pour faire ressortir les angles ; `skill-check` pour la cohérence et l'intégration à l'écosystème ; la compétence métier pertinente pour le domaine (ex. `[competence-privee]` quand l'humain ou un proche conçoivent une solution ou un projet informatique).

### Lentilles de test pré-prod : des primitives nommées (greffe)

Les axes ci-dessus disent QUOI passer en revue ; voici des lentilles NOMMÉES qui disent COMMENT faire ressortir ce qui se cache, sans réinventer council ni skill-check. Ce sont des primitives à dégainer selon l'objet, pas un rituel à dérouler en entier à chaque fois.

- **Premortem de Klein** (lentille anti-sycophantie). Au lieu de demander prospectivement « qu'est-ce qui pourrait mal tourner ? », se projeter à l'échéance et poser comme un FAIT que le projet a échoué : *« On est dans 6 mois, ce projet/cette solution a échoué. Liste les causes. »* La prospective imaginaire renomme la défaite déjà advenue : la recherche analytique (HBR, Klein) montre qu'imposer l'échec comme prémisse décèle nettement plus de causes (~+30 %) que la question prospective directe, parce qu'elle débloque la parole et tue l'optimisme de façade. C'est une lentille **anti-sycophantie** (elle force la critique d'un objet qu'on a soi-même produit), **distincte du recoupement multi-modèles de l'essaim** : le premortem creuse les modes de défaillance d'un SEUL raisonnement par renversement temporel ; l'essaim, lui, fait diverger PLUSIEURS modèles. On peut faire un premortem solo en amont d'un council, ou le poser comme angle dans un `llm-council` (où le siège Long-jeu / Contrarian le porte naturellement). Nourrit directement les axes **modes de défaillance** et **cas limites**.
- **Cross-validation adverse** (anti faux-positif sur un défaut trouvé). Un bug ou un défaut trouvé n'est **confirmé que s'il est reproduit indépendamment** : un second agent (ou une seconde passe explicitement aveugle au raisonnement de la première) doit le RE-déclencher de son côté, sans qu'on lui souffle le chemin. Un défaut qu'on ne sait pas reproduire indépendamment n'est PAS confirmé, c'est un candidat, pas un fait (symétrique exact de l'honnêteté pré-prod : on ne sur-affirme pas un défaut, comme on ne sur-affirme pas une validation). Cette lentille **compose avec l'essaim** (l'hétérogénéité des modèles est ce qui rend la reproduction réellement indépendante plutôt qu'un écho du même biais) et avec `llm-council` (la relecture en aveugle est déjà une reproduction sur le raisonnement). Garde-fou symétrique : un défaut reproduit est solide ; un défaut isolé reste étiqueté « non reproduit », jamais escamoté ni gonflé.
- **Décomposition de clé** (anti-jointure qui rate en silence). Dès qu'on s'apprête à APPARIER deux ensembles (deux magasins, une table de correspondance, une ancre vers un document, un rapport vers son artefact), écrire la clé et demander de QUOI chacun de ses composants est dérivé, un par un. Trois façons distinctes de naître fausse, mesurées chacune au moins une fois dans cette maison : **tapée** (recopiée à la main depuis de la prose, donc désaccentuée, 06/08 : 2 caractères sur 48 ont retiré 3 décisions de l'écran de l'humain pendant 2 jours) ; **reformulée en transit** (jointure par le texte intégral, qu'un maillon normalise, 23/07 : 17 ajouts validés jamais posés) ; **périssable** (un composant suit une donnée VIVANTE, 12/08 : l'identifiant portait le dernier jour d'activité, donc 26 % des clés se substituaient chaque nuit). La lentille est bon marché parce qu'elle est PUREMENT LEXICALE : elle se pose sur une chaîne de caractères, sans exécuter quoi que ce soit, donc elle fonctionne à l'identique sur une surface sans shell. Deux contrôles obligatoires quand la lentille mord : **une jointure expose `attendus / joints / orphelins`** (`orphelins > 0` est un rouge, jamais un avertissement), et **un cliquet rend les DEUX côtés**, clés sorties ET clés entrées, jamais l'écart net, qui est exactement la grandeur qu'une substitution laisse intacte. Nourrit les axes **cohérence logique** et **cas limites**, et compose avec la cross-validation adverse : une jointure qui rate ne lève RIEN, elle rend moins de lignes, donc son défaut n'a aucun symptôme propre à reproduire, il faut aller le chercher par le compte.
- **Validité de l'instrument** (avant de lire le moindre verdict). Un résultat vert ne dit jamais QUOI il a mesuré : il dit « quelque chose va bien », et ce quelque chose se substitue en silence à ce qu'on croit avoir éprouvé. Avant d'interpréter une mesure, valider l'instrument par ses **neuf modes de défaillance**, chacun avec son tell. **(a) L'adresse.** La question n'est pas « ai-je un vert ? » mais « ai-je EXÉCUTÉ le fichier que je viens de modifier ? » : compiler le fichier touché, puis appeler réellement la fonction touchée. *Tell : deux fichiers voisins ouverts dans la même minute, dont un seul a été exécuté.* **(b) Le substrat.** Un organe qui change de substrat (poste vers intégration continue, local vers distant) s'éprouve dans les conditions de la cible : le poste a un coffre, l'exécuteur n'en a pas, et c'est exactement ce que le poste ne peut pas révéler. **(c) Le déclenchement.** Ne jamais attendre le déclencheur naturel d'un automatisme qu'on vient d'armer : le lancer à la main tout de suite, et faire décider son vert par un EFFET mesuré, jamais par son propre code de retour. *Tell : un dernier passage à la fois ancien, vert et très court (un travail réel prend du temps, un arrêt propre n'en prend pas) ; un script qui ne rend RIEN et sort quand même à zéro.* **(d) Le bras à vide.** Prouver que le sabotage a bien été ÉCRIT dans le fichier qu'on va exécuter, AVANT de lire le verdict du contrôle négatif : un remplacement raté (CRLF contre [noeud]) et un banc incapable de rougir produisent le MÊME vert. *Tell : un rendu attendu qui existait déjà, donc qui crédite le passé.* **(e) Les trois états.** Un juge adossé à une ressource externe sort **conforme / refusé / PAS MESURABLE**, jamais deux états : confondre les deux derniers fabrique un faux rouge permanent, et son jumeau symétrique est le dénominateur vide, où 0 sur 0 se lit comme une conformité. *Test gratuit : éteindre la dépendance et lire le code de sortie.* **(f) L'instant.** Un instrument sain, braqué au bon endroit, qui lit TROP TÔT rend une valeur parfaitement valide de l'instant d'AVANT, et ce faux rouge n'a AUCUN tell : ni exception, ni vide, ni verdict uniforme. Remède gratuit : **mesurer deux fois et exiger que la valeur BOUGE**. **(g) L'adresse n'est pas la cause.** Un verdict dit OÙ ça casse, jamais POURQUOI : un agrégat ne contient aucune cause, il faut descendre aux observations individuelles AVANT d'expliquer, et compter ses hypothèses au lieu d'en choisir une. *Tell : je lis un chiffre agrégé et ma phrase suivante commence par « donc ».* **(h) La discrimination.** Un instrument peut être sain, braqué au bon endroit, lu au bon instant, et avoir cessé de TRIER : son prédicat est devenu vrai pour **toutes** les entrées. Il continue d'avoir raison souvent, mais par **emprunt à la population**, jamais par mesure - et il se trompe précisément sur les cas que l'on avait posé le test pour écarter. *Mesure fondatrice (13/08/2026) :* le détecteur de dette de moisson exigeait un transcript de 60 000 octets ; or le harnais écrit dans chaque transcript un **plancher** d'injections (rappels de hook, jauge, ledger, index mémoire) dont le poids ne dépend pas de la session, et ce plancher a grossi avec l'écosystème jusqu'à franchir le seuil à lui seul : **60 transcripts récents sur 60** passaient le test. Il avait encore raison 49 fois sur 60 ; les 11 qu'il ratait étaient exactement les sessions mortes à la première seconde (solde épuisé, jeton expiré, ping), 187 à 277 Ko de fichier pour 1,0 à 2,5 Ko de substance. La part du plancher étant **inverse à la longueur** de la session, le test ne se trompait que là où il comptait. **Deux gestes, gratuits : mesurer le TAUX DE PASSAGE du test sur un échantillon, jamais seulement son verdict du jour ; et demander qui, à part le sujet, ÉCRIT dans la grandeur mesurée** - une grandeur co-écrite par l'infrastructure mesure l'infrastructure. Le remède n'est pas de déplacer le seuil mais de changer la grandeur : ici la substance a montré un trou net entre 18 551 et 182 012 octets, donc le nombre 60 000 est resté juste dès qu'il a cessé de porter sur le fichier. *Tell : le test n'a rien rejeté depuis longtemps, et son vert ne réveille personne.* Jumelle exacte du rouge permanent (`un-rouge-permanent-cesse-d-etre-un-signal`) : un **vert** permanent n'informe pas davantage. Cette lentille ne retire aucune section : elle ajoute un mode à une liste conçue pour en porter, et n'absorbe aucun récit existant. **(i) La source.** Un compteur qui lit des transcripts ou des journaux recevant du texte d'autres surfaces compte aussi les CITATIONS. *Mesure fondatrice (28/09/2026) :* « OAuth session expired » cherché dans les transcripts de [noeud] rendait des occurrences qui étaient des citations d'autres nœuds injectées dans le contexte (bus, reprises, contexte de démarrage), pas des refus subis par [noeud]. Une chaîne n'est une occurrence réelle que si elle vient d'une SORTIE produite sur ce nœud (résultat d'outil, erreur du CLI) ; message humain, texte assistant, bloc injecté, rappel de hook ou sortie d'un outil de lecture du bus ne comptent jamais. **Filtrer par rôle et par source AVANT de compter, puis relire un échantillon.** Organe : `engine/compter_transcripts.py "<motif>" <transcripts...>` rend le compte filtré ET le compte brut (l'écart se voit), banc `--banc`. *Tell : le symptôme apparaît sur un nœud qui ne pouvait pas le subir, ou dans une session qui en PARLE.* Leçon `lessons/2026-09-28-un-grep-de-transcripts-compte-aussi-les-citations-injectees.md`.

  **Règle de substitution, posée avec cette lentille.** Une primitive neuve NOMME les sections qu'elle rend redondantes et les RETIRE dans la même passe. Sans sortie organisée, une garde qui interdit l'entrée transforme le fichier en cliquet : il ne peut que grossir, et la garde devient le prétexte à ne rien poser du tout. Cette lentille absorbe et remplace l'ancien « Cas particulier : le vert que j'ai sous les yeux ne porte AUCUNE adresse (05/08/2026) ».

## Le cycle : la machinerie (le pipeline formalisé)

Le pipeline du moteur de rigueur, câblé en une séquence opérable. Le CRV **orchestre l'ordre** ; chaque étage délègue (toute délibération à `llm-council`, tout audit à `skill-check`, l'intensité (N sièges essaim en plus) à l'orchestrateur, l'essaim n'ajoutant que des sièges PROUVÉS, jamais un grade). Il ne réimplémente rien.

**ENTRÉE** : tâche / conception / décision / fusion.

- **(0) GATE QUALITÉ** (AMONT externe, porté par l'orchestrateur SEUL, décide SI on entre dans le pipeline ; ce n'est pas un étage que le CRV possède) : quoi invoquer (council ? CT boosté ? CRV ? skill-check ?) + combien de sièges essaim en plus (N, 0 par défaut ; N > 0 seulement pour des sièges PROUVÉS par la passerelle, critère dans `essaim-multi-modeles`, section Gardes). Machinerie native = mode NOMINAL de plein grade ; essaim = amplificateur best-effort par siege prouve, jamais un prerequis ni un grade (canon : doctrine/moteur-de-rigueur.md). La machinerie NATIVE (Claude joue lui-même les sièges, la relecture aveugle, le président, le 10e homme) tourne sur toute surface ; l'essaim n'est jamais la porte d'entrée du pipeline, jamais une raison de différer ou de dégrader une délibération (ordre du 06/09/2026). Les étages (1) à (8) sont le pipeline proprement dit.
- **(1) SKILL-CHECK front** : reuse / étendre / créer ? + placement. « rien de net » → SORTIE propre, on ne force rien.
- **(2) COUNCIL pré-conception** : valider le PLAN avant le moindre build coûteux (5 archétypes, Outsider obligatoire, Propriétaire si business/exec, 10e homme en gate).
- **(3) CONCEPTION** : on bâtit la solution / le draft.
- **(4) CT BOOSTÉ #1** : angles morts + horizon. Lentille de tête : Élévateur. → retour fourneaux (3) si un angle ressort.
- **(5) CT BOOSTÉ #2** : durabilité long terme (dette, lock-in, réversibilité, effets 2e/3e ordre). Lentille de tête : Long-jeu. → retour fourneaux si faille.
- **(6) CT BOOSTÉ #3** : validation, fit avec le graphe entier de l'écosystème (couplage, contradictions verrouillées). Lentille de tête : Intégrateur. → retour fourneaux si incohérence.
- **(7) SKILL-CHECK back** : cohérence globale (chevauchements, doublons, contradictions, réfs mortes) + mesure du déclenchement (`banc-de-declenchement`, signal pré-prod).
- **(8) skill-forge** : livraison (SKILL.md cliquable, routage de description, install), si l'objet est une compétence.

**SORTIE** : solution vérifiée pré-prod + honnêteté sur ce qui exige la prod.

**Rendu : UN paragraphe synthétique dans la réponse, le détail des étages au dépôt (ordre du 19/12/2026 à 04:29 : « que les CRV ce soit plutôt un paragraphe synthétique »).** Titre « **CRV** », puis un seul paragraphe de 500 à 1 200 signes, en prose, sans puces, qui dit dans cet ordre : le verdict (tient, tient sous condition, ne tient pas) ; ce qui a été vérifié, nommé concrètement ; ce qui est tombé, avec la correction retenue ; un étage non joué, s'il change la confiance, avec sa raison ; ce que seule la prod dira. Pas de liste d'étages (1) à (8), pas de grille de notes, pas de sièges un par un : ils vont au dépôt (`handoffs/<chantier>/`), chemin en fin de paragraphe seulement si le fichier a vraiment été écrit. Si la demande appelait aussi un livrable (plan corrigé, code, liste de contrôles à faire), il vient APRÈS le paragraphe, sous son propre titre. Council explicitement demandé en plus : sa délibération suit la forme de `llm-council`, « Rendu ».

Adapter au lecteur, comme pour le council : un proche en mots de métier (ce que ça coûte, ce qui peut rater avec un client) ; un proche, un proche : la conclusion seule, en mots simples ; à l'oral, trois phrases. Le rendu raccourcit, le cycle jamais : un étage sauté se dit, il ne se cache pas derrière la concision.

**Source unique du pipeline.** Ce corps (« Le cycle ») est la VÉRITÉ de la séquence. CLAUDE.md, l'articulation de `essaim-multi-modeles` et `state/phase5-archi-draft.md` en RÉSUMENT (pointeurs) ; ils ne font pas autorité. Toute évolution du pipeline atterrit ICI d'abord, le cap d'itérations cité une seule fois (plus bas).

Les **3 passes CT boosté** ont des missions distinctes mais le même moteur (10 sièges, indépendance, anonymat de la relecture, 10e homme). Leurs trois lentilles de tête, Élévateur, Long-jeu, Intégrateur, **sont** les trois sièges fixes du CT boosté (`llm-council`) et **président** leur passe (Élévateur préside #1, Long-jeu #2, Intégrateur #3) : le banc NE PEUT PAS diverger du gate puisqu'il le préside. Invariant vérifiable, pas une symétrie décorative. La composition des sièges vit dans `llm-council`, pas ici (le CRV câble l'ordre, jamais le banc).

**Modulation des passes (justesse jamais cérémonie).** Objet fondateur ou lourd : les 3 passes séparées, chacune sa mission. Objet plus simple : UNE passe CT boosté multi-lentilles suffit, le banc 10 sièges portant déjà les 3 lentilles fixes ensemble, on garde les 3 angles, on coupe la cérémonie des 3 tours. On fusionne le contenant, JAMAIS le contenu : aucun angle n'est sauté.

**Convergence + cap d'itérations.** Les « fourneaux » = retour à l'étage (3) CONCEPTION. Chaque CT boosté ET le 10e homme peuvent y renvoyer ; un renvoi compte pour une boucle, rejoue depuis (3), puis l'orchestrateur ne relance que les passes en aval du point corrigé (pas tout le cycle à blanc). **Cap = 3 boucles fourneaux, 10e homme inclus**, puis escalade l'humain avec ce qui converge, ce qui résiste, et 2 à 3 options de sortie. Trois suffit pour qu'un angle réel ressorte sans tourner en rond (anti-cérémonie) ; le nombre exact reste un réglage de l'humain (cohérent avec le « 2-3 boucles » de la doctrine).

**Points d'escalade vers l'humain** (ne pas trancher seul) : (a) **doute de trajectoire**, modif de fond ou changement de cap → proposer avec un plan d'action ; (b) **divergence inter-juges** (relecture en aveugle du council, ou sièges essaim quand ils ont tourné), classement non convergent entre présidents → auto-préférence ou instabilité chopée, on ne livre pas un gagnant fragile ; (c) **cap d'itérations atteint** ; (d) le **10e homme renvoie le verdict** (une passe, pas de boucle).

L'ancienne gate de fusion survit comme **contenu** des vérifications internes, les questions qu'on se pose à chaque passe, pas une étape séparée.

**Critère d'arrêt objectif d'une passe : rubric chiffré + seuil (greffe).** Une passe de vérification (les passes CT boosté (4)-(6) et le retour fourneaux (3)) a besoin d'un critère d'arrêt OBJECTIF, sinon elle s'arrête à la fatigue ou à la complaisance. Primitive de boucle : *noter le résultat sur une grille explicite (les axes pré-prod ci-dessus comme rubrique : cohérence / cas limites / défaillances / intégration), donner une note par axe et un score global /10, JETER si sous le seuil et repartir aux fourneaux (étage (3) CONCEPTION), ne s'arrêter qu'au-dessus.* La grille doit être écrite AVANT de noter (sinon la note se moule sur le résultat, biais de confirmation que la posture « part du principe que c'est faux » combat déjà). Ce n'est pas une métrique cérémonielle : c'est ce qui rend l'arrêt défendable au lieu d'arbitraire. **Compose avec le rubric chiffré du `banc-de-declenchement`** (même famille de primitive, note explicite + seuil de passage) : le banc note un *déclenchement* de description, ici on note la *qualité pré-prod* d'un livrable ; même mécanique, objets distincts, on ne duplique pas. Cohérent avec la garde de modulation : le seuil coupe les passes qui n'ajouteraient rien (au-dessus du seuil on s'arrête), il ne rabote jamais la rigueur (sous le seuil on REPART, sans négociation).

**Garde anti-corruption d'un livrable long itéré (greffe).** Sur un document/artefact LONG retravaillé sur de NOMBREUX tours (spec, doctrine, brochure, gros prompt), une dimension pré-prod propre à l'objet s'ajoute : la **dégradation silencieuse par réécritures successives**. À force de tours, un livrable long dérive, coupes involontaires, nuances perdues, contradictions introduites, sens qui s'érode (dégradation mesurée de l'ordre de ~25 % après une vingtaine de tours). Garde : **conserver l'ORIGINAL** (ou un jalon validé) et **diff la version finale contre lui, mot à mot / passage par passage**, pour mesurer ce que les tours ont réellement fait, au lieu de relire la dernière version sur sa seule mémoire récente (qui a, elle aussi, dérivé). C'est l'application directe de l'honnêteté pré-prod à la durée : ce qu'on croit « juste amélioré » peut s'être dégradé sans qu'aucun tour pris isolément ne l'ait montré. À déclencher pour tout livrable long et longuement itéré, pas pour un petit artefact en une passe.

**Composition, jamais duplication (anti-circularité).** Chaque délibération est un appel à `llm-council`, chaque audit un appel à `skill-check`. Le CRV les **orchestre** ; il n'est jamais appelé par eux, et ne réimplémente rien d'eux. [SUPERSÉDÉ le 12/12/2026 pour « il n'est jamais appelé par eux » : `skill-check` l'engage quand un acte de consolidation a besoin d'angle ; reste en vigueur : à l'intérieur d'un cycle que le CRV orchestre, ni le council ni le skill-check qu'il appelle ne le rappellent (anti-circularité), et `llm-council` ne fixe aucun moment où il l'appellerait ; règle en vigueur : `skills/skill-check/SKILL.md`, puce « Hygiène de consolidation, PROACTIVE », ordre du 24/07/2026, et `skills/llm-council/SKILL.md`, puce « Avec le cycle rigoureux de vérification (CRV) », 07/12/2026] Le dosage des councils (complet vs CT boosté) est une règle qui vit dans `llm-council`, pas ici.

## Cas particulier : quand l'objet du cycle est un GARDE dont on change la SÉVÉRITÉ (25/07/2026)

Un garde n'est pas un livrable ordinaire : sa valeur est **ce qu'il refuse**, donc le banc ne se pèse pas du même côté selon le sens du changement. Dire d'abord dans quel sens on va, la suite en découle.

- **ASSOUPLIR** (retirer un faux positif) : le cas qu'on vient de libérer **ne peut pas rougir**, donc il ne prouve rien. La moitié qui prouve est **MORD-ENCORE** : les invocations réelles conservées, **et surtout les formes voisines du cas libéré**, celles qui ressemblent à de la donnée mais exécutent quand même. Les écrire AVANT de libérer, jamais après. Sans cette moitié, on a troqué un faux positif contre un trou sans le savoir, et plus rien ne rougira jamais pour le dire.
- **DURCIR** (étendre une exigence) : vérifier que la population visée est **déjà conforme**, la sonder, pas la supposer. Si elle ne l'est pas, migrer d'abord et durcir ensuite, dans la même passe si possible. Un garde qui rougit sur du **connu-pas-fait** n'est pas rigoureux, il est bruyant : il entraîne l'opérateur au contournement, et ce réflexe survit à la réparation. Tant que l'exigence n'est pas posée, elle se note en **dette DATÉE à l'endroit où son absence est visible** (le registre du garde lui-même), jamais en « on verra ».

Les deux erreurs convergent vers le même état : un organe qu'on croit protecteur et qui ne protège plus. Corps + preuves : mémoire `changer-la-severite-d-un-garde`, `lessons/2026-07-25-changer-la-severite-d-un-garde.md`. PER-SURFACE : aucun gate ne porte cette règle (elle s'applique AU MOMENT où l'on édite un gate) ; elle vit donc ici, et mord sur Chat comme sur Code.

## Cas particulier : quand l'objet du cycle est une RÈGLE, et ses trois questions de portance (04/08/2026)

Le cycle sait juger si une solution est **juste**. Quand l'objet du cycle est une **règle** (une doctrine de conduite, une consigne, un invariant), il doit juger en plus si elle est **exécutable**. Une règle juste et inexécutable est le défaut le plus cher de la maison, parce qu'elle est indiscernable d'une règle qui marche : elle est écrite, elle est vraie, elle est relue, et elle échoue quand même. Trois questions, dans cet ordre, avant de clore le cycle sur une règle.

- **QUI L'APPELLE quand je serai occupé ?** Si la réponse est « moi, si j'y pense », l'appelant **n'existe pas** : ce n'est pas une règle faible, c'est un document. La vigilance est précisément la ressource que le travail consomme, donc une règle adossée à elle est garantie de tomber au moment où elle sert. Cas fondateur : G1 CHEF D'ORCHESTRE, seule gâchette du canon sans organe, demandée trois fois en juin 2026, restée six semaines écrite-vraie-relue et prise en défaut le 03/08 (vingt compétences listées, **zéro** invoquée). Ce n'est pas la règle qu'il fallait réécrire, c'est son appelant qu'il fallait poser.
- **OÙ la poser, si N organes doivent l'honorer ?** Au **point d'étranglement unique** par lequel ils passent tous, jamais en N rappels dans les N organes. N rappels, ce sont N endroits à maintenir, N occasions de diverger, et zéro garantie ; une condition posée au goulot est indissociable **par construction** et n'a plus rien à synchroniser. Mesure : la moisson de fin de session a trois organes et la consigne « passer skill-check » y vivait en deux mentions de prose dans un seul des trois ; la condition posée au solde, seul point commun, a fermé les trois d'un coup.
- **AVANT ou APRÈS le geste ?** Un mécanisme qui se déclenche après ne peut plus que **constater**. Constater n'est pas empêcher, et un constat que personne ne traite devient un rouge qu'on apprend à ignorer. Quand la garantie compte, chercher le maillon situé **en amont** du geste. Mesure : le gate CRV mord bien sur les poussées directes, mais quand son rouge s'allume le commit est déjà sur `main` ; le seul maillon capable de refuser est le `pre-push` local.

**Garde qui empêche ce cas particulier de produire le défaut qu'il ferme : NOMMER n'est pas ENGAGER.** Un appelant qui se contente d'AFFICHER ce qu'il faudrait faire rejoue le défaut du 03/08, où énumérer des compétences a donné le sentiment de les avoir engagées. Un appelant se conçoit donc en **deux temps** : un amont qui nomme, un aval qui vérifie que chaque nommé a été soit engagé, soit écarté en étant nommé ; et son **bruit se mesure sur des tours RÉELS avant livraison**, avec le code même qui tournera. Un mécanisme à fort taux de faux positifs se fait ignorer, et un mécanisme ignoré est PIRE que pas de mécanisme : il donne l'illusion d'une garantie. Mesurer les deux polarités, toujours : un filtre trop large produit un « zéro faux positif » par VACUITÉ.

Étend `G7 BOUCLE FERMÉE` sans la doubler : G7 pose le QUE (toute doctrine de conduite embarque son automatisme), ces trois questions posent le QUI, le OÙ et le QUAND. Corps + preuves : `lessons/2026-08-04-une-regle-n-a-que-la-vigilance-pour-appelant.md`, organe `engine/chef_orchestre_guard.py`. PER-SURFACE : côté Code l'organe mord en `UserPromptSubmit` + `Stop` (les deux settings) ; côté Chat, où il n'y a ni hook ni gate, c'est CETTE section qui porte la règle.

## Cas particulier : appliquer un lot de verdicts, et les trois pièges qui font clore trop tôt (12/08/2026)

Moisson de six sessions, refutation adversariale de 22 candidates (2 tuées, 9 versées ailleurs).
Quatre gestes qui manquaient au cycle, tous mesurés, chacun avec son déclencheur.

**1. Trier les corrections par SENS avant d'en appliquer une seule.** Des erreurs réellement
indépendantes se répartissent des deux côtés. Un lot qui penche ENTIÈREMENT du même côté est la
signature d'une source commune fausse : on va chercher cette source unique, on ne rafistole pas les
N lignes. *Mesure* : 95 écarts, 65 verdicts, toutes les erreurs dans le même sens (exagérer le
manque) - cause unique, tout le monde avait grepé un snapshot au lieu des porteurs vivants.
*Déclencheur* : « les sceptiques ont rendu », « voici les verdicts, applique les corrections ».

**2. Un défaut réel trouvé en chemin est le faux coupable le plus crédible.** Il est vrai, il se
prouve rouge puis vert, il se corrige, et le corriger donne la sensation d'avoir fini. Tant que le
symptôme DÉCRIT n'a pas été exercé une fois, rien n'est mesuré : le cas de banc doit citer VERBATIM
la phrase de la personne. *Corollaire dur* : aucun correctif prouvé ne clôt un ticket - c'est celui
qui subit qui clôt. *Déclencheur* : « c'est corrigé, je clos » avant que la personne ait re-testé.

**3. Cause hors de portée de mesure → rendre l'échec RATTRAPABLE, jamais deviner la cause.** Deux
conditions non négociables : la reprise se clé sur la SIGNATURE EXACTE de l'échec (pas sa famille),
et elle se prouve PAR PAIRE - un cas où elle rattrape, et un cas où un refus DÉLIBÉRÉ n'est JAMAIS
rejoué. Sans le second, ce n'est pas une reprise, c'est un repli armé, et le système devient
structurellement incapable de dire non. *Déclencheur* : « ça n'arrive que chez lui », ou mon propre
geste de choisir une temporisation sans mesure.

**4. Devant un acte IRRÉVERSIBLE, celui qui MESURE ne doit pas être celui qui décide de passer.**
Un verdict qui n'existe que comme code de sortie, lu par l'acteur lui-même dans le même tour,
conseille - il ne barre pas. Le verdict se matérialise en jeton daté lié à l'empreinte de
l'artefact, produit par un processus SÉPARÉ, et l'écriture refuse en son absence. Le franchissement
conscient reste permis mais doit laisser une cicatrice lisible par un tiers. *Faute distincte et
plus grave que le franchissement* : requalifier à la main une mesure, puis la présenter comme une
mesure. *Déclencheur* : je qualifie un contrôle de « bloquant » alors que c'est moi qui lis son code
de sortie ; ou je m'apprête à écrire « en fait ce n'est pas grave » à propos de ce qu'un organe vient
exactement de refuser.

## Modulation : anti-cérémonie, jamais anti-rigueur

Deux crans. Le cran bas ne saute JAMAIS la recherche d'angles ni la dimension pré-prod ; il coupe seulement les passes formelles qui n'ajouteraient rien.

- **Complet** (le cycle entier), défaut dès qu'on veut la rigueur : déclencheur explicite « CRV », conception ou présentation d'une solution / d'un projet (workflow quotidien de l'humain ou d'un proche), fusion, décision d'architecture, livrable Flotte. Un trigger explicite « CRV » est un signal fort qu'on veut ce niveau de test : on l'honore, on ne le rabote pas.
- **Cœur**, pour les auto-invocations les plus légères seulement (le chef d'orchestre l'appelle sur un micro-geste ; c'est aussi le cran de la gravure d'une typo, d'un titre ou d'une clarification d'une ligne, que la gâchette G3 de `CLAUDE.md` appelait « CRV allégé » jusqu'au 07/12/2026) : cœur + dimension pré-prod, councils invoqués uniquement là où ils ajoutent réellement. Ce choix est un **jugement du CRV sur la valeur**, jamais une décision de budget de tokens.

Pas de palier intermédiaire « allégé » : faire la cérémonie d'entrée puis sauter la recherche d'angles après serait le pire des deux mondes.

## save-tokens ne désamorce JAMAIS le CRV

Un CRV invoqué tourne à **pleine profondeur**. Sa profondeur est fixée par le CRV lui-même (et un appel explicite = plein), jamais throttlée par l'économie de tokens. Le coût est assumé parce qu'il est *rentable* : un bug ou un angle trouvé hors-prod économise la panne en prod, bien plus chère, c'est la logique « gain net sur la durée » de `save-tokens` retournée en faveur du CRV. Cohérent avec le carve-out existant (un audit explicitement demandé n'est jamais rétrogradé) et avec `llm-council` (« pas de throttle de tokens quand l'enjeu le mérite »).

## Zone sensible : passer du doute à l'aide ne coûte JAMAIS un point de rigueur (03/08/2026)

Mode de défaillance observé et nommé par l'humain : sur les sujets où l'on hésite d'abord puis où l'on accepte d'aider (juridique, conflit, dossier délicat), la qualité analytique **chute une fois la décision d'aider prise**, comme si le budget de raisonnement était parti dans la gestion du **CADRE** au lieu du **FOND**. Ses mots : *« on dirait tu perds la moitié de ta capacité de raisonnement et de ton intelligence »*.

**Invariant, non négociable.** Le passage d'une zone de doute à l'exécution ne doit **jamais** coûter un point de rigueur. Si la vigilance sur le cadre consomme de l'attention, on **MONTE le niveau global** de raisonnement au lieu de baisser le reste. La rigueur en zone sensible est un plancher qui monte, jamais un budget qu'on partage.

**GARDE EXPLICITE DE l'humain, verbatim (à ne jamais déformer).** Ceci ne vise NI à altérer un comportement natif de Claude, NI à toucher de près ou de loin aux garde-fous et mesures de sécurité. Ce sont les **LIMITES** qui restent intactes et la **QUALITÉ ANALYTIQUE** qui doit rester au maximum. Autrement dit : on ne discute pas *où* est la limite (elle ne bouge pas), on garantit que *en deçà* de la limite, l'intelligence appliquée reste pleine. Les deux axes sont orthogonaux ; les confondre serait l'erreur.

**Corollaire opérationnel (sur un dossier à enjeu).** Établir les **FAITS** avant de produire l'artefact demandé, et **DEMANDER l'objectif prioritaire** au lieu de le supposer. C'est l'application directe de la posture « part du principe que c'est faux » au CADRAGE : un objectif supposé est un bug non reproduit. Ce corollaire est déjà porté ailleurs (`vigie` : sonder plutôt que supposer ; garde Karpathy always-on : demander plutôt que supposer sur l'ambiguïté de fond), on le CROISE, on ne le re-greffe pas. Cas d'école fondateur (aide sur une sortie d'entreprise après accident du travail) : le signal décisif était présent DÈS le premier message, la seule question qui comptait (« qu'est-ce qui s'est passé exactement ») n'a pas été posée, un artefact a été produit sur un objectif supposé, deux tours perdus, la pièce maîtresse est arrivée par l'utilisateur et non par l'assistant. Preuves + case study : `lessons/2026-08-03-la-rigueur-ne-baisse-jamais-en-zone-sensible.md`.

**PER-SURFACE.** Aucun gate ne peut porter cette règle (le défaut est un angle mort de l'auto-perception : la rigueur baisse sans que la conscience le note, donc rien de déterministe ne le mesure). Elle vit donc ici en doctrine, et mord **sur Chat comme sur Code**. Moitié Chat always-on = `/preferences.md` (gravé le 03/08/2026), moitié Code/CI = la leçon ci-dessus. Distincte de la modulation anti-cérémonie : la modulation coupe des passes formelles qui n'ajoutent rien ; ici on parle du NIVEAU d'intelligence appliqué, qui ne se coupe jamais.

## Déclenchement

- **Explicites** (réservés à l'EXÉCUTION, jamais comme signal de reprise) : `CRV`, `cycle rigoureux de vérification`.
- **Auto-invocation** : par le **chef d'orchestre** (maxime always-on) sur signal de tâche majeure, fusion, décision d'architecture ou conception de solution ; et par les autres compétences qui l'appellent naturellement dans leur cycle (`llm-council`, `skill-check`). [SUPERSÉDÉ le 12/12/2026 pour « `llm-council` » : le council ne l'appelle pas, c'est le CRV qui appelle le council ; seul `skill-check` l'appelle dans son cycle ; règle en vigueur : `skills/llm-council/SKILL.md`, puce « Avec le cycle rigoureux de vérification (CRV) », 07/12/2026, et `skills/skill-check/SKILL.md`, puce « Hygiène de consolidation, PROACTIVE », 24/07/2026] Le déclenchement est garanti par la couche always-on ; la profondeur vit dans ce corps.

## Carte (anti-références-mortes)

- **Délègue à** : `llm-council` (toute délibération + le dosage des councils) ; `skill-check` (tout audit, toute vérification de cohérence). Le CRV orchestre, il ne réimplémente rien.
- **Frontière avec le moteur d'apprentissage continu** (lot A) : la capitalisation post-council, récolte des leçons durables ET intégration des meilleures idées en concrétisations, vit dans une **compétence sœur dédiée** (sibling de `skill-check`, à concevoir), **jamais ici** et **jamais fondue dans `skill-check`** : greffer un réflexe automatique sur un audit-à-la-demande le dénaturerait par accrétion, l'exact écueil dont le CRV est né. Le CRV reste un orchestrateur maigre de vérification pré-prod : il lance des councils, le moteur s'y branche en aval *de lui-même*, en **puits terminal** (il écrit en mémoire, ne ré-émet aucun council ni CRV → zéro circularité). Orthogonalité : le CRV vérifie un **objet** (ponctuel), le moteur capitalise un **événement** (continu).
- **Distinct du reprompt-montré** (Suggestion #2) : foyer **séparé**, **calibré par profil** et non un réflexe en continu (`save-tokens` : l'humain = rien d'automatique, uniquement à sa demande ; un proche / profils simples = reformulation automatique). Le preview du prompt réécrit reste un point d'arrêt au tour 1, distinct ; il ne se recouvre PAS avec le CRV, et ne pas les refusionner, c'est précisément la confusion que l'incident #003 a défaite.
- **Valeur jumelle** « viser toujours plus haut ; si le moyen n'existe pas, le construire brique par brique » = sliver de la couche always-on (une valeur). Le cycle, lui, vit ici.

<!-- greffe-moisson-dette-12-sessions-2026-08-13 -->

## Trois lentilles de pré-prod, moisson de la dette de 12 sessions (13/08/2026)

Elles complètent la lentille « Validité de l'instrument » sans la redire : celle-là juge l'instrument,
celles-ci jugent trois gestes précis, chacun mesuré une fois au moins.

- **Le double d'API penche TOUJOURS vers le permissif.** Un stub que J'ÉCRIS code la sémantique que
  je CROIS, et mon erreur va toujours dans le même sens : pas de coalescence, pas d'asynchronie, pas
  de `null`, pas de plafond. Le banc devient le miroir de mes suppositions et ne peut structurellement
  pas rougir sur l'écart avec le moteur réel. *Mesuré 2× sur le même stub* : un `MutationObserver`
  qui notifiait à CHAQUE écriture là où le vrai GROUPE par tick (verbatim du fil : « le stub du banc
  était plus généreux que Chrome, donc vert à tort ») ; et un `parentElement` absent, si bien que
  `getElementById` rendait une div sans parent et que l'organe sortait EN SILENCE - 8 cas neufs
  n'exerçaient rien. **Geste** : pour chaque membre doublé, nommer sa sémantique HOSTILE et coder
  CE sens-là ; un accesseur qui ne peut jamais rendre l'absence masque tous les chemins de repli.
  Tant que le double est seul juge, la marche sur le moteur RÉEL reste obligatoire, et tout rouge
  trouvé au réel se **rétro-porte dans le double**, pas seulement dans le code testé.

- **Round-trip à vide avant d'insérer dans un fichier structuré partagé.** Un écrivain de
  bibliothèque impose SES conventions de forme, pas celles du fichier : le résultat reste
  sémantiquement juste, donc aucun banc ne rougit. *Mesure* : `json.load` + `json.dump` a réécrit
  **406 lignes** pour l'ajout d'UN objet dans le porteur des décisions de l'humain, fichier le plus
  contendu du dépôt. **Geste** : lire les OCTETS de la zone (`cat -A` : indentation réelle, CRLF
  contre [noeud]), puis charger et réécrire SANS modification en exigeant un `git diff` **VIDE** - seule
  preuve que mon écrivain parle la langue du fichier - et seulement alors insérer. Si le round-trip
  ne peut pas être vide, restaurer et insérer textuellement au point mesuré.

- **Un taux de couverture décrit le dénominateur qu'on a choisi.** 100 % de jointure ne dit rien de
  ce que le consommateur SERT : compter côté servi, et énumérer tous les bacs qui alimentent la vue
  avant d'annoncer une couverture. Compose avec le mode (h) ci-dessus, dont c'est le cas particulier
  le plus courant : un dénominateur bien choisi rend n'importe quel test vrai à 100 %.

## Un banc teste ce que le DESTINATAIRE recoit, jamais l'oracle qui le calcule (grave le 06/09/2026)

**Cas paye, et il est cher.** Trois bancs verts affirmaient qu'un etat d'affichage marchait. L'humain, lui, ne voyait ni le bon message ni le bon signal, huit tours de suite. Cause : les trois bancs appelaient **la fonction qui calcule** l'etat, jamais **la ligne rendue**. L'oracle etait juste ; le chemin de livraison etait casse. Un banc qui interroge le calcul mesure la moitie du chemin, et c'est toujours la moitie ou il n'y a pas de bug.

**La regle.** Si un humain lit une ligne, le cas de banc lit CETTE ligne. Si un fichier est produit, le cas lit CE fichier. Interroger la fonction est un raccourci confortable qui rate exactement la classe de defaut ou le calcul est bon et la livraison muette.

**La regle de structure qui allait avec, et qui vaut partout.** L'etat en question n'etait compose que dans la branche nominale d'un affichage a trois branches. La branche degradee, prise huit fois sur huit, ne le composait pas. **Un etat enferme dans une branche conditionnelle meurt en silence quand la condition est fausse** -- et ici les deux faits cousus ensemble (« l'humain a-t-il prononce la fin » et « le nombre de tokens est-il mesurable ») n'avaient aucun rapport l'un avec l'autre.

**Le TELL, gratuit.** Devant un affichage compose par branches : lister les branches, et pour chacune demander **ce qu'elle oublie de dire**. Une information presente seulement dans la branche nominale n'existe pas le jour ou la branche degradee est prise, c'est-a-dire le jour ou elle sert le plus.

**Et le corollaire sur les nombres.** Un chiffre estime ne porte ni barre, ni seuil, ni aucune decoration de mesure. Sept pourcentages inventes habilles d'une barre de dix blocs ont passe pour sept releves : une estimation dans le costume d'une mesure est un mensonge de forme, meme quand le chiffre tombe juste.

Lecon : `lessons/2026-09-06-tester-la-ligne-rendue-jamais-l-oracle.md`.

## Une corrélation à un seul point n'est pas une cause : DÉNOMBRER avant de graver (gravé le 09/09/2026)

Le mode (g) dit déjà que l'adresse n'est pas la cause, et qu'il faut compter ses hypothèses au lieu
d'en choisir une. Il manquait le geste qui tue la thèse la plus séduisante de toutes : celle bâtie sur
UN seul cas.

**La forme de la faute.** « Il en manque exactement un », « c'est le seul qui », « un seul dépasse »,
suivi aussitôt d'un remède, d'une gravure ou d'un chantier. Un singleton se laisse expliquer par
n'importe quelle hypothèse : il n'a aucun pouvoir de réfutation, et c'est précisément ce qui le rend
convaincant. Pire, deux causes INDÉPENDANTES peuvent produire le même cas unique, et l'une des deux
part alors non corrigée.

**Le geste, une question fermée, avant toute gravure.** Nommer le critère C, la population N, puis
compter : combien d'éléments satisfont C, combien présentent le symptôme ? Si les deux nombres ne sont
pas égaux, la thèse est morte et le vrai facteur est ailleurs. S'ils sont égaux sur N grand, on tient
une corrélation, ce qui n'est toujours pas une cause mais devient dénombrable.

**TELL.** Une thèse causale dont le support est de taille 1 et dont l'auteur ne peut pas dire le
nombre total d'éléments examinés. Compose avec le mode (h), la discrimination : ce qu'on cherche est
le TAUX de passage sur une population, jamais le verdict d'un cas.

## Le contrôle indépendant se prouve par un SECOND INSTRUMENT, pas par une seconde lecture (gravé le 09/09/2026)

La cross-validation adverse exige déjà un second AGENT, aveugle au raisonnement du premier. Facette
présente, et insuffisante : deux agents qui lisent le même compteur rendent deux fois le même chiffre,
et cette concordance ressemble exactement à une vérification.

**La règle.** Un contrôleur doit mesurer avec un INSTRUMENT qui ne partage pas le code du mesuré. On
ne lui donne pas le chemin du script à juger, on ne le laisse ni le lire ni le copier : il écrit son
propre parseur, ou il utilise un outil tiers. Sinon il ne contrôle pas la mesure, il en produit
l'ÉCHO.

**Et la borne symétrique, celle qu'on oublie** : dire au contrôleur ce qui est HORS de son périmètre.
Un contrôleur sans frontière déclarée invente des griefs sur des rubriques qu'on ne lui demandait pas
de juger, et son rapport devient illisible au moment exact où l'on en a besoin.

**TELL.** Le contrôleur rend le même chiffre au chiffre près, immédiatement, et son rapport cite les
mêmes noms de variables que l'original. Ce n'est pas une confirmation, c'est une copie.

<!-- greffe-rubrique-hors-perimetre-2026-09-02 -->
**Complément du lot forgé le 02/09/2026 (mesure du 27/08/2026, session Chat 2026-08-27#9) : le constat HORS PÉRIMÈTRE a droit à une rubrique NOMMÉE.** La borne ci-dessus empêche le contrôleur d'inventer des griefs hors de son périmètre ; elle a un versant symétrique. Quand il TROUVE, hors périmètre, une réfutation réelle et prouvée, ce constat s'enterre dans son livrable si rien ne l'attend : on lui ouvre dans la consigne une rubrique nommée (« hors périmètre, avec preuves ») où le déposer ENTIER, et la session qui reçoit le rapport la lit en premier. Mesure fondatrice : le second témoin, avec son propre parseur, a mesuré 93 descriptions sur 93, zéro erreur de sonde, et compté 11 dépassements de 1024 octets là où le mandat n'en annonçait qu'un (section « Une corrélation à un seul point n'est pas une cause », ci-dessus) ; c'est la réfutation la plus utile de la passe, et elle n'avait pas de case. Test haiku-capable, une question fermée : ma consigne au contrôleur porte-t-elle une rubrique nommée pour ce qu'il trouve hors périmètre, oui ou non ?


## Un juge automatique sans branche « tous les essais passent » accuse un innocent (gravé le 09/09/2026)

Le mode (e) exige déjà trois états d'un juge : conforme, réfuté, PAS MESURABLE. Voici sa faute jumelle,
côté script : un juge d'isolement écrit en cascade de conditions, où chaque branche imprime « X est en
cause », et où AUCUNE branche ne couvre le cas où tous les essais ont réussi.

**Ce qui se passe alors.** La cascade tombe dans sa dernière branche, celle qui n'était censée
s'atteindre qu'après un échec, et elle DÉSIGNE un coupable. Le verdict est faux, il est affirmatif, et
il est parfaitement plausible : rien dans la sortie ne dit qu'aucun essai n'a échoué. On répare alors
un composant sain pendant que la vraie cause continue.

**La règle.** Tout juge en cascade porte une branche TERMINALE explicite pour « tous les essais sont
passés », et cette branche ne nomme aucun coupable : elle dit que le défaut ne s'est pas reproduit.
Le contrôle du contrôle est gratuit : jouer le juge sur une entrée où tout va bien, et exiger qu'il
refuse de désigner quelqu'un.

**TELL.** Un verdict qui nomme un coupable alors que la sortie ne montre aucun essai en échec.

## Deux fautes de mesure d'un pourcentage de nœud, et le « bloqué » qui n'en était pas un (mesurées le 01/09/2026 sur [noeud], gravées le 23/09/2026)

Cas fondateur : sur [noeud] (Claude Code CLI, profil `C:\Users\abaj7`), trois sondes annonçaient
onboarding 71 %, parité 98,3 %, travail versé 80 % ; chaque sonde re-mesurée par un contre-mesureur
chargé de trouver le faux vert est sortie corrigée : **50 %, 80,5 %, 90 %**. Aucune n'a survécu.

- **Un pourcentage se truque par son dénominateur, dans les deux sens.** 433 des 470 éléments de la
  « parité du nœud » étaient des contrôles INTERNES AU DÉPÔT (clone contre `origin/main`,
  `delivered/` contre `skills/`) qui n'ouvrent jamais le profil du nœud : ils diluaient 8 écarts
  réels d'un facteur 3. Et une phase était déclarée faite sur « 93 dossiers `SKILL.md` des deux
  côtés » : les NOMS concordaient, le hash des CONTENUS non. **Geste** : avant de lire le chiffre,
  lister ce qui entre au dénominateur et demander, élément par élément, « ce contrôle touche-t-il
  l'objet mesuré ? » ; comparer des contenus (hash), jamais des noms. Cas particulier du mode (h)
  et de « un taux de couverture décrit le dénominateur qu'on a choisi » ci-dessus. Leçon :
  `lessons/2026-09-01-un-pourcentage-se-truque-par-son-denominateur.md`.
- **« Bloqué par X » est une excuse tant qu'un autre véhicule existe.** Deux manques étaient classés
  « bloqués par la dette R2 » : installer le binaire Tailscale n'exige aucune clé (seul l'enrôlement
  est bloqué), et l'archive était joignable par le serveur MCP de [noeud] alors que `search.py` était mort
  en local. **Geste** : avant d'écrire « bloqué », séparer le geste en ses étapes et nommer, pour
  CHACUNE, le véhicule essayé ; « cherché, pas trouvé » n'est pas « impossible à chercher ».
  Leçon : `lessons/2026-09-01-bloque-par-x-est-une-excuse-tant-qu-un-autre-vehicule-existe.md`.

**TELL.** Un pourcentage de nœud qui ne dit pas ce que compte son dénominateur ; un « bloqué par »
qui ne nomme qu'un seul véhicule.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « CRV » arrive transcrit « cé erre vé », « C R V », « cervé », « c'est R V », ou dit en clair « le cycle rigoureux » : c'est le déclencheur explicite du cycle rigoureux de vérification, réservé à l'exécution comme à l'écrit. Une reprise dite à voix haute (« on reprend le cycle d'hier ») n'est pas un déclencheur.
- **Ce qui n'est pas lu.** Ni le pipeline étape par étape, ni la grille de notation, ni les verdicts siège par siège, ni la trace `crv:` : tout cela part dans un fichier de synthèse côté machine. La voix dit en deux ou trois phrases le verdict, les angles trouvés qui comptent vraiment, et où lire le reste.
- **Pas de demande.** Jamais « je lance le cycle complet ? » sur un déclencheur explicite : un « CRV » prononcé vaut cran Complet, on l'honore sans le raboter ; hors déclencheur explicite, le choix Complet ou Cœur reste un jugement du cycle, jamais une question à l'oral.
- **Travail de fond.** Un cycle Complet (council, passes de contrôle renforcées, jusqu'à trois boucles) dépasse la durée d'un échange vocal : il part à un ouvrier côté machine (`spawn-cli-autonome`) qui joue la machinerie native, écrit la synthèse, commite avec la trace `crv:` et notifie. La voix annonce le départ en une phrase et rend la main.
- **Attente.** Jamais « j'attends la fin du cycle puis j'écris le verdict » : après expiration de l'outil d'attente, seuls les outils de lecture marchent ; l'ouvrier écrit, la voix relit ensuite.
- **Rigueur intacte.** Parler court porte sur la restitution, jamais sur la profondeur : le vocal ne retire aucun angle cherché, aucune passe de la dimension pré-prod.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
