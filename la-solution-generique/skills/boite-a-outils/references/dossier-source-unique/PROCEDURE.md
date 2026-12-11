---
name: dossier-source-unique
description: "compile tout : Dossier-source unique par chantier : TOUT ce qui entre (messages écrits verbatim, vocaux rapatriés + transcription, pièces avec sha256, ordres donnés en session, décisions) est compilé AU FIL DE L'EAU dans UN journal append-only versionné, chaque entrée portant un identifiant stable, sa provenance, sa date et son STATUT d'application par livrable (appliqué vN / en attente / écarté avec raison datée) ; un gate refuse de rendre un livrable tant qu'une entrée attend ou qu'un vocal n'a pas sa transcription. Organe pur Python `engine/dossier_source.py`. S'AUTO-DÉCLENCHE dès qu'un chantier reçoit une entrée (lecture WhatsApp, transcription, pièce reçue, ordre donné en session) et avant tout rendu ou envoi d'un livrable de projet, brochure, agenda. DÉCLENCHEURS : 'dossier source', 'dossier-source', 'source unique', « qu'est-ce qui reste en attente », 'compile tout'. COMPOSE : [competence-privee] (lit), coffre-a-pieces (octets), [competence-privee] (rend)."
---

# Dossier-source unique

Ordre, verbatim (20/09/2026 15h) : « C'est évident que la méthodologie pour compiler et centraliser de façon
exhaustive absolument tout (assets, fichiers, vocaux, écrit) dans un fichier, dès que tu as fait la transcription tu
l'ajoutes, etc, je pense que naturellement ce n'était pas fait, sinon tu n'aurais pas eu à faire tout ça, donc réfléchis
bien là-dessus, puis soumets-le au CRV puis établis ça une bonne fois pour toutes pour tout projet/brochure/etc. »

Portée : UNIVERSELLE (présomption d'universalité, doctrine du 07/08). Tout chantier qui reçoit des entrées humaines et
rend un livrable : brochure, agenda, itinéraire, dossier client, projet technique piloté par messages.

## 1. Le cas payé (mesure fondatrice, 09/09 -> 19/09/2026, chantier brochure-paris-client)

- 7 lectures WhatsApp du groupe « client » en JSON PARTIELS sur [noeud] (`wa_lire_*.json`, fenêtres de quelques
  heures), jamais fusionnées.
- 9 messages VOCAUX d'un proche jamais rapatriés ni transcrits (champ `PAS_DE_BLOB`).
- 17 documents et images jamais inventoriés.
- Les ordres donnés en session (« Vicomte », « Giverny », 31/08 et 17/09) vivaient dans des transcripts de
  session, pas dans le dossier du projet.
- Résultat : l'agenda v29 a omis les marchés de Noël, Vaux-le-Vicomte, Giverny, les expositions, les après-midi, et
  l'humain a relevé les omissions LUI-MÊME. Il a fallu 2 h de re-lecture, un patch du lecteur et le rapatriement des
  vocaux pour reconstituer [noeud] source.

Fait racine : aucun ORGANE ne compilait, au fil de l'eau, la totalité des entrées en UN lieu que le build RELIT avant de
rendre. La complétude d'un livrable se mesurait contre ma mémoire, jamais contre l'ensemble des entrées.

## 2. La règle, en cinq points fermés

1. **UN dossier par chantier** : `work/<chantier>/SOURCE.jsonl` (versionné au dépôt), un événement JSON par ligne,
   APPEND-ONLY : on n'y réécrit jamais une ligne, on n'y supprime jamais rien ; l'écart se MARQUE par un événement
   `statut`. `work/<chantier>/SOURCE.md` est un rendu DÉRIVÉ, régénéré par l'organe, jamais édité à la main.
   `<chantier>` = le slug du registre de chantier (lettres, chiffres, `.`, `_`, `-`).
2. **Toute entrée va au dossier DANS LE MÊME TOUR où elle arrive** : un message lu -> `importer-whatsapp` ; un vocal
   transcrit -> `importer-transcriptions` ou `transcrire` DÈS la transcription ; une pièce reçue -> `ajouter --type
   piece --fichier` (octets, sha256 calculé ; un pointeur n'est pas une pièce) ; un ordre ou d'un client donné
   en session, à l'oral, par mail -> `ajouter --type ordre --texte "<verbatim>" --source session:<id>` AVANT d'agir
   dessus.
   La date d'un ordre (`--date`) est une heure LUE, jamais calculée : `registre-de-chantier`, section « Une heure écrite se LIT, jamais ne se calcule ».
3. **Chaque entrée porte** : identifiant stable (content-addressed : `m-`, `v-`, `p-`, `o-`, `d-`, `n-` + 8 hex de la
   clé source), type, source (`whatsapp:<groupe>`, `session:<id>`, `email:<boîte>`, `oral`), auteur, date DE [noeud] SOURCE
   (ISO minute), texte verbatim, message cité comme CHAMP séparé (leçon du 07/08/2026 : aplatir la citation fausse le
   brief), et pour un vocal : fichier + transcription ; pour une pièce : fichier + sha256 + ce qu'elle montre.
4. **Statut par LIVRABLE, par famille** : `Agenda_v30` se lit famille `Agenda`, version `v30`. États : `applique`,
   `ecarte` (raison), `sans_objet` (raison), `retire` (raison ; appliqué puis retiré garde ses deux traces), `en_attente`
   (implicite tant qu'aucun statut n'existe pour la famille ; posable pour ROUVRIR). Appliqué en v30 reste appliqué en
   v31 jusqu'à un `retire`. Une entrée neuve après v30 est en attente pour v31 : c'est exactement le cas Giverny.
   **Un statut `applique` NOMME sa preuve dans le volume** (identifiant de fiche ou page du rendu), jamais « idem » ni
   « reconduit tel quel » en série (ancrage du 28/09/2026, faute CS-20 : « v17 : fiche Fondation Louis Vuitton inchangée » marqué
   appliqué pour Cultural Spots alors qu'aucune fiche Fondation Louis Vuitton n'existe dans ce volume, 28 fiches mesurées dans
   `data.json`). **Câblé le 29/09/2026 (vérificateur adverse : la règle n'était vérifiée par aucun code)** : `statut ... --etat applique` exige
   `--preuve "<où le relire : fichier:ligne, texte extrait du PDF, sha, commit>"` (rc 2 sinon), et `verifier` compte comme
   BLOQUANT (« APPLIQUE SANS PREUVE ») tout statut `applique` daté du 29/09/2026 ou après sans preuve ; les statuts antérieurs
   sont datés, la dispense ne peut pas s'allonger. Question fermée par statut posé : l'identifiant cité existe-t-il dans la donnée du volume ? Non = le statut est
   faux, et un `verifier` à rc 0 ne prouve alors rien (même famille : `[competence-privee]` § 7 ter, « une garde ne
   s'assouplit jamais pour faire passer ma lecture »).
5. **Le gate refuse le rendu** : `python engine/dossier_source.py verifier <chantier> --livrable <Famille_vN>` rend
   rc 0 seulement si 0 entrée en attente pour la famille, 0 vocal sans fichier ou sans transcription (sauf `ecarte` avec
   raison), 0 pièce sans octets (sauf `ecarte`/`sans_objet` avec raison). rc 1 = bloquants NOMMÉS (id, date, auteur,
   début du texte). rc 2 = dossier absent, illisible ou VIDE (0 entrée : rendre sans source n'est pas un vert).

## 3. L'organe : `engine/dossier_source.py` (pur Python, stdlib, zéro LLM)

```
python engine/dossier_source.py init <chantier> --motif "src-paris/agenda/build\.py" --livrable Agenda
python engine/dossier_source.py importer-whatsapp <chantier> <wa_lire_*.json>       # idempotent par data_id, N partiels -> union
python engine/dossier_source.py importer-transcriptions <chantier> <transcriptions.json>   # attendus/joints/orphelins, orphelin = rc 1
python engine/dossier_source.py ajouter <chantier> --type ordre --source "session:2026-09-17#13" --auteur l'humain --date 2026-09-17T19:05 --texte "..."
python engine/dossier_source.py ajouter <chantier> --type piece --source "email:un proche" --auteur un proche --date 2026-09-10T09:00 --fichier <chemin> --texte "ce qu'elle montre" [--remplace <id>]
python engine/dossier_source.py transcrire <chantier> <id> --texte "..." --langue darija --modele oreille
python engine/dossier_source.py triage <chantier> --livrable Agenda_v30            # imprime CE QUI ATTEND, texte en clair
python engine/dossier_source.py statut <chantier> <id> [<id>...] --livrable Agenda_v30 --etat applique|ecarte|sans_objet|retire|en_attente --raison "..."
python engine/dossier_source.py verifier <chantier> --livrable Agenda_v30           # rc 0 / 1 / 2
python engine/dossier_source.py rendre-md <chantier>                                # SOURCE.md dérivé, déterministe
python engine/dossier_source.py --selftest                                          # banc : 53 cas, deux polarités, 2 sabotages [CORRIGÉ le 07/12/2026 : banc VERT à 57 cas ; `python -B engine/dossier_source.py --selftest`, mesuré le 07/12/2026]
```

Banc joué le 20/09/2026 : `RESULTAT : VERT (53 cas)`. [CORRIGÉ le 07/12/2026 : le banc rend `RESULTAT : VERT (57 cas)` ; `python -B engine/dossier_source.py --selftest`, mesuré le 07/12/2026] Deux sabotages prouvent que les cas mesurent (contrôle EN ATTENTE
retiré -> le cas ne rougit plus ; contrôle vocal retiré -> idem).
Les dates des exemples ci-dessus sont des exemples. La date d'un ordre (`--date`) est une heure LUE, jamais calculée : `registre-de-chantier`, section « Une heure écrite se LIT, jamais ne se calcule ».

## 4. Le protocole, par événement (chaque geste a SA ligne)

**A. Lecture WhatsApp** (après `wa_lire.py`, JSON écrit, garde_cite verte) :
1. `importer-whatsapp <chantier> <json>` ; lire la ligne `bulles=N ajoutees=A enrichies=E identiques=I vides_ignorees=V`.
2. `V > 0` : la liste des data_id vides est imprimée ; aucune n'a de corps, de citation ni de média, sinon relire le JSON.
3. Pour chaque vocal importé sans fichier : `python work/whatsapp-web/wa_web.py media <data_id> <dossier>` (rc 0), puis
   `transcrire_vocaux.py <dossier>`, puis `importer-transcriptions` (étape B). Un vocal reste bloquant tant que ces trois
   gestes n'ont pas rendu leur reçu.
4. Pour chaque pièce importée sans octets : rapatrier (route blob ou `[racine-locale]`, hors dépôt, présent sur [noeud], décrit dans `[competence-privee]`, « rapatrier par tranches »), passer par `coffre-a-pieces`, puis
   `ajouter --type piece --fichier <chemin> --ref <data_id> --texte "<ce qu'elle montre>"` (même `--ref` = même entrée,
   enrichie du sha256).

**B. Transcription** : `importer-transcriptions <chantier> <transcriptions.json>` ; `orphelins > 0` = rc 1, les entrées
vocales sont créées sans date : importer le JSON WhatsApp qui porte ces data_id (étape A) pour les enrichir. Vocal en
darija ou langue détectée avec `proba_langue < 0.6` : le rendu marque « A RELIRE » ; passer le texte par
`[competence-privee]` + `[competence-privee]`, puis `transcrire <id> --texte "<corrigé>" --langue darija --modele
oreille` (la transcription machine reste dans le journal, la corrigée prend le dessus).

**C. Ordre donné en session, à l'oral, par mail, par ntfy** : dans le MÊME tour, avant d'agir :
`ajouter <chantier> --type ordre --source "session:<id>" --auteur <qui> --date <ISO> --texte "<verbatim>"`.
Un ordre qui n'est pas au dossier n'existe pas pour le build suivant.
La date d'un ordre (`--date`) est une heure LUE, jamais calculée : `registre-de-chantier`, section « Une heure écrite se LIT, jamais ne se calcule ».

**D. Pièce qui en remplace une autre** : `ajouter --type piece --fichier <neuf> --remplace <id_ancien>` ; l'ancienne
sort des bloquants (rendue « REMPLACEE PAR »), la neuve entre en attente pour toutes les familles.

**E. Avant de rendre ou d'envoyer un livrable** :
1. `triage <chantier> --livrable <Famille_vN>` : lire CHAQUE entrée listée (le texte est imprimé pour ça).
2. `statut` entrée par entrée ; un `applique` posé sans avoir lu l'entrée est une faute, pas un gain de temps.
3. `verifier <chantier> --livrable <Famille_vN>` doit imprimer `rc 0`. rc 1 = retour à 1. rc 2 = le dossier est vide ou
   absent : aucun rendu.
4. `rendre-md <chantier>` et committer `SOURCE.jsonl` + `SOURCE.md` avec le livrable.

**F. Entrée appliquée puis retirée** (la cliente reprend un créneau) : `statut <id> --livrable <Famille_vN> --etat retire
--raison "<qui, quand, quoi>"`. Jamais de suppression.

## 5. Le gate mécanique

- **Dans le build (CÂBLÉ le 29/09/2026, faute TAB-28, récurrente)** : `dossier_source.exiger_avant_rendu(<chantier>, <Famille_vN>)`
  est appelé AVANT toute page par `brochures/src-paris/v14/assembler_v14.py` (Tables), `brochures/src-paris/generer.py`
  (Cultural Spots) et `brochures/src-paris/agenda/build.py` (Agenda, `garde_ancrage_0929`) ; rc != 0 = SystemExit qui nomme
  les bloquants. Mesure avant câblage : `git grep dossier_source` ne trouvait l'appel dans AUCUN bâtisseur. Tout bâtisseur neuf
  d'un chantier qui a un dossier-source porte cet appel en tête de ses gardes.
- **PreToolUse** : `python engine/dossier_source.py --hook` lit l'événement Claude Code ; si la commande (ou son cwd,
  script relatif résolu) matche un motif lié par `lier --motif <regex> --livrable <famille>`, il joue `verifier` sur cette
  famille et REFUSE (exit 2) avec les bloquants nommés. Échappatoire consciente : `[DOSSIER-SOURCE ASSUME: <raison>]` dans
  la commande. Fail-open sur erreur interne ; REFUS sur dossier lié mais vide. **NON ENREGISTRÉ** (mesure du 29/09/2026 : aucune
  entrée dans `[profil-utilisateur]` ni dans `.claude/settings.json` du dépôt) : le refus mécanique vit dans les
  bâtisseurs (point ci-dessus), qui le portent sur toute surface où ils tournent ; le mode `--hook` reste un second filet
  disponible, à enregistrer avec l'aval de l'humain (réglage persistant du poste). [SUPERSÉDÉ le 07/12/2026 pour « à enregistrer avec l'aval de l'humain » : ne plus attendre un go de l'humain pour enregistrer ce hook, réversible en un geste (une entrée de `settings.json` se retire) ; le hook reste NON ENREGISTRÉ à ce jour ; règle en vigueur : CLAUDE.md du dépôt, puce PROCURATION PILOTE, élargissement du 22/07/2026]
- **Chaînage des lecteurs** (backlog daté 20/09/2026, `work/whatsapp-web/` hors write-scope) : `wa_lire.py` appelle
  `importer-whatsapp` juste après son `json.dump` ; `transcrire_vocaux.py` appelle `importer-transcriptions` après le sien.
  Tant que ce n'est pas posé, l'étape A.1 et B sont des gestes de la session, dans le même tour.
- **Déclenchement** : l'organe chef d'orchestre ne lit pas les déclencheurs de la famille `dossier-` (`FAMILLES_MUETTES`, `engine/chef_orchestre_guard.py`) ; cette compétence se déclenche par sa description (décision du 07/12/2026, état du chantier audit-ecosysteme-competences, section 24.9, mesure de corrections-lot2).

Question fermée, haiku-capable : avant CE rendu, `python engine/dossier_source.py verifier <chantier> --livrable
<Famille_vN>` a-t-il imprimé `VERDICT <chantier> : rc 0` ? Non, ou pas lancé = pas de rendu, pas d'envoi.

## 6. Frontières (pour ne rien doubler)

- `[competence-privee]` LIT (DOM, citation en champ, plis, blob) et produit le JSON ; cette compétence COMPILE ce JSON. Elle
  ne sait rien du navigateur.
- `coffre-a-pieces` garde les OCTETS à vie (sha256, index, redondance) ; cette compétence garde le FAIT qu'une pièce est
  entrée, son sha256 et son statut d'application. Une pièce va au coffre, puis au dossier avec le même sha256.
- `[competence-privee]` REND (charte, modèle, gardes de contenu) ; son `consignes/` (un fichier par message client,
  verbatim, lu par `qualifier_message.py`) reste l'entrée du test PROGRAMME/PRÉFÉRENCE. Chaque consigne est aussi une
  entrée du dossier (`ajouter --type message --texte "$(cat consignes/<f>.txt)"`) : le dossier est le SUR-ENSEMBLE, la
  consigne le cas particulier qui alimente une garde.
- `source-humaine.json` + `source_humaine_gate.py` (fiche 24) : manifeste des PRESTATIONS d'une brochure de capacités.
  Le dossier-source porte les ENTRÉES ; la source humaine porte ce que la maison FAIT. Une prestation retirée y laisse sa
  trace, une entrée écartée laisse la sienne ici. Deux registres, deux objets.
- `registre-de-chantier` porte l'ÉTAT du chantier (FAIT / EN COURS / RESTE) ; le dossier porte ses ENTRÉES.
- `[competence-privee]`, `[competence-privee]`, `[competence-privee]` : qualité de la transcription ; ici on la STOCKE
  et on trace sa langue et sa confiance.

## 7. CRV du 20/09/2026 (cycle joué nativement par la session, sièges Élévateur / Long-jeu / Intégrateur, zéro essaim)

**Intention profonde** : pas « un fichier », mais une complétude MESURABLE : un build qui ne peut pas rendre tant qu'une
entrée n'a pas été triée, donc une omission qui devient VISIBLE avant que le client ne la voie ; et zéro dépendance à la
vigilance (une règle dont l'appelant est « moi, si j'y pense » est un document, 04/08/2026).

**Prompt réécrit** : « Établis pour tout chantier un journal-source unique, append-only, alimenté au fil de l'eau par les
lecteurs existants et par les ordres de session, où chaque entrée porte identifiant stable, provenance, date et statut
d'application par livrable ; un organe pur Python le tient ; un gate refuse le rendu tant qu'une entrée attend ou qu'un
vocal n'a pas sa transcription ; câble-le dans la compétence des brochures et grave la leçon. »

**Skill-check front** : `consignes/` (agenda seul, sans statut, sans vocal), `source-humaine.json` (prestations d'un genre),
`coffre-a-pieces` (octets, sans statut d'application), `registre-de-chantier` (état, pas entrées). Aucun ne compile TOUTES
les entrées avec un statut par livrable : CRÉER, frontières en section 6.

**Corrections produites par le cycle (ce que la première conception n'avait pas)** :
1. Statut par FAMILLE de livrable, pas par version exacte : re-trier 200 entrées à chaque version pousse au `applique` en
   masse, et un gate contourné en réflexe est pire qu'aucun gate.
2. Identifiants CONTENT-ADDRESSED (sha8 de la clé source), jamais un compteur : deux sessions parallèles n'écrasent rien,
   et l'import est idempotent par construction (lentille « décomposition de clé » : data_id = attribut DOM, sha256 =
   octets, ordre = hash de session+date+texte ; rien n'est tapé).
3. Le `.md` est DÉRIVÉ et déterministe : un `.md` éditable invite à supprimer, et deux rendus identiques prouvent que
   rien d'autre que le journal ne le nourrit.
4. L'import ENRICHIT une entrée existante au lieu de la sauter : une transcription peut arriver avant la bulle (orphelin
   enregistré ET rc 1, jointure exposée `attendus / joints / orphelins`).
5. La citation reste un CHAMP (`cite`, `cite_auteur`) : « leave Friday morning empty » ne veut rien dire sans ce qu'il
   cite (faute du 07/08/2026).
6. `sans_objet` REFUSÉ sur un vocal non transcrit : on ne sait pas qu'un vocal ne concerne pas un livrable sans l'avoir
   écouté ; `ecarte` avec raison lève le blocage (média expiré côté WhatsApp), sinon le rouge devient permanent et cesse
   d'être un signal.
7. Le hook résout un script relatif contre le cwd (`python build.py` depuis `.../agenda`) : trouvé par le banc, le cas
   « motif matché par le cwd » a rougi à la première exécution.
8. `verifier` sur dossier VIDE = rc 2, jamais 0 : rendre sans source est le défaut exact qu'on ferme.

**Cas limites passés au banc** : projet multi-canaux (préfixe de source, clé native par canal, une chronologie) ; vocal en
darija (langue + proba stockées, « A RELIRE » sous 0,6, correction humaine qui prend le dessus sans effacer) ; pièce qui
remplace une autre (`--remplace`) ; ordre oral hors WhatsApp (type `ordre`, source `session:`/`oral`, clé hachée) ;
deux livrables qui divergent (familles, verdict par famille, matrice par entrée dans le `.md`) ; entrée appliquée puis
retirée (`retire`, historique conservé).

**Rubrique (grille écrite avant de noter, seuil 7/10)** : cohérence 9 (un seul repli d'événements nourrit hook, verifier,
triage et rendu) ; cas limites 8 ; modes de défaillance 8 (ligne illisible NOMMÉE, fail-open du hook sur erreur interne,
écriture d'une ligne en un seul `write`) ; intégration 6 (deux câblages hors write-scope, datés en section 5). Global
7,75 : au-dessus du seuil, avec les backlogs nommés.

**Honnêteté pré-prod, ce que le banc ne prouve PAS** : (a) la charge réelle du triage sur un chantier de 300 entrées, et
la tentation du `applique` en masse (contre-mesure non mécanique : le triage imprime le texte, chaque statut porte date
et `qui`, le `.md` est committé et relu par le pilote) ; (b) le taux de faux positifs du hook sur des commandes réelles
(préfiltre `build|generer|rendre|assembler*.py|wa_envoyer|wa_web.py livrer`, mesuré sur le banc seulement) ; (c) une
transcription Whisper confiante et fausse sur du darija n'est pas détectable mécaniquement.

**Premortem (dans six mois, ça a échoué)** : le hook n'a jamais été enregistré et `verifier` n'a tourné que « quand j'y
pensais » ; les lecteurs n'ont pas été chaînés et l'import a été oublié un tour sur trois ; le nom du chantier a divergé
entre deux sessions et deux dossiers ont vécu (défaillance SÛRE : le hook lit tous les dossiers liés, deux dossiers
liés au même motif doivent être verts tous les deux). Les deux premières causes sont les backlogs datés de la section 5.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « dossier source », « source unique », « compile tout », « qu'est-ce qui reste en attente » survivent à la transcription ; « dossier-source » arrive aussi « dossier sources » ou « dossier de source ».
- **La voix est une source.** Un ordre ou d'un client donné en conversation vocale est une entrée `--type ordre --source "oral"` (ou `session:<id>`), au verbatim transcrit puis corrigé (`[competence-privee]`, `[competence-privee]`), versée au dossier AVANT d'agir dessus.
- **Écrire hors de la voix.** Le versement (`ajouter`, `statut`, `rendre-md`, commit) est une écriture : il part dans le tour à un ouvrier côté machine (`spawn-cli-autonome`, pont AGIR) avec le verbatim, jamais « après l'attente » ; après expiration de l'outil d'attente, seule la lecture marche et l'ordre ne serait jamais versé.
- **Sortie parlée.** Ni identifiant d'entrée, ni code retour, ni chemin du journal : « qu'est-ce qui reste en attente » se répond en mots (combien d'entrées attendent, pour quel livrable, de qui), le triage complet part côté machine.
- **Pas de demande.** Ni « je l'ajoute au dossier ? » ni « je lance la vérification avant le rendu ? » : versement et `verifier` sont automatiques. Le gate ne s'assouplit jamais en vocal : un rendu demandé à la voix reste refusé tant que `verifier` n'imprime pas le code retour 0.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
