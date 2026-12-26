---
name: coffre-a-pieces
description: "garde ce fichier, passation : Coffre à pièces : persistance et rappel À VIE des pièces jointes binaires, AGNOSTIQUE DE SURFACE. Orchestrateur MINCE qui ne stocke rien : sur une PJ à garder, il fetche les octets, les hashe, délègue le stockage chiffré à bascule-reprise sous redondance-multi-canal, et grave un INDEX adressable AU REPO, jamais un pointeur de surface. Confiance à 2 états : REÇU, puis CONFIRMÉ après round-trip re-vérifié par une instance DISTINCTE. Surface aveugle : FILE d'ingestion, persistance au premier relais à accès. Sensible jamais en clair. S'AUTO-DÉCLENCHE quand une PJ doit être gardée ou rappelée à vie. DÉCLENCHEURS : 'garde ce fichier', 'coffre à pièces', 'ressors le fichier', «le fichier que je t'avais donné», 'avais donné', 'passation', 'passe ça à une autre conv'. Jamais noyé dans un copier-coller. COMPOSE : capteur-de-contexte (faits), journal-de-bord (magasin), bascule-reprise (binaire), redondance-multi-canal (survie), rappel-archive (mention)."
---

# Coffre à pièces

> Détail sorti de la description le 07/12/2026 pour faire place aux déclencheurs (méthode skill-forge, chantier audit-ecosysteme-competences), recopié mot pour mot : INDEX adressable (contenu/nom) AU REPO

> Déplacé de la description le 03/12/2026 (plafond de 1024 octets UTF-8, sonde `python engine/sonde_description_octets.py --seulement coffre-a-pieces`) : « (bug brochures) »
> Déplacé de la description le 03/12/2026 (déclencheurs en tête de description, plafond de 1024 octets UTF-8, sonde `python engine/sonde_description_octets.py --seulement coffre-a-pieces`) : « `(sha256 + hash logique)` »

La garantie que **toute pièce jointe (PJ) binaire** transmise à une instance, PDF validé, bundle, image source, archive, soit **persistée durablement et rappelable à vie depuis n'importe quelle surface**, sans que l'utilisateur ne réuploade jamais. Né d'un trou prouvé (12/07/2026) : les bundles brochures [collection] v7 / [collection] v1 n'existaient que derrière des liens x0.at pointés depuis des notes claude.ai, invisibles côté Code. Conçu sous CT boosté (4 sièges + premortem).

**Garde de tête, orchestrateur MINCE.** Cette compétence NE STOCKE RIEN elle-même. Elle porte les deux seuls manques nets de l'écosystème : le **déclencheur d'ingestion** et l'**index adressable à vie**. Tout le reste est délégué à des briques éprouvées. Si elle se met à re-chiffrer, re-héberger ou re-nommer, elle DOUBLONNE `bascule-reprise §6` + le store de `journal-de-bord`, l'exact écueil d'accrétion à ne pas commettre.

## L'invariant, énoncé HONNÊTEMENT (pas de fausse promesse)

« IMMÉDIATEMENT persisté sur n'importe quelle surface » est **faux** : une instance cloud aveugle n'a ni disque ni droit d'écrire (preuve : le HTTP 403). L'énoncé qui TIENT :

> Toute PJ reçue est mise en **file d'ingestion durable** dès réception ; sa persistance **CONFIRMÉE** (round-trip indépendant) survient au premier relais disposant d'un accès disque/repo OU via un endpoint réseau d'ingestion pré-armé. Sur une surface aveugle sans cet endpoint, le relais est [noeud].

De la surface de l'utilisateur, la promesse reste entière : *un fichier gardé est rappelable à vie, quand il l'appelle, de partout*. Ce qui est conditionnel (quelle instance grave les octets) est de la plomberie invisible.

## Pipeline d'ingestion (côté « garder »)

1. **CAPTURE, fetch avant hash.** « J'ai vu un lien » ≠ « je possède les octets ». Beaucoup de PJ sont des références (x0.at, Drive) ou des images recompressées par la surface. **Rapatrier les octets réels sur un hôte qu'on contrôle** AVANT de hasher. Ne jamais indexer un pointeur étranger comme s'il était le contenu.
2. **HASH, double empreinte.** `sha256` (identité exacte, dédup, intégrité) **+** un hash logique/perceptuel (m-mime, taille, nom logique) pour retrouver la même pièce même si une surface l'a re-encodée (sha256 différent, pièce identique).
3. **GATE DE SENSIBILITÉ, défaut conservateur.** Réutilise le gate de `journal-de-bord` : dans le doute = sensible. **Une PJ sensible (identifiants, juridique, perso d'un tiers) ne part JAMAIS en clair.** Défaut souverain ici : **tout binaire est chiffré au repos**, et le repo ne reçoit JAMAIS les octets (voir stockage), ce qui neutralise d'un coup la fuite irréversible (un blob committé en clair est indélébile : historique git, forks, caches).
4. **STOCKAGE, jamais dans git, délégué.** Les octets vont au mécanisme `bascule-reprise §6` (tar.gz + AES-256, multi-hôte) sous le standard `redondance-multi-canal` (2 canaux live + 1 réserve, empreinte, fraîcheur), sur un magasin objet **effaçable** + coffre chiffré. **Git ne porte JAMAIS le binaire** : il gonfle sans borne (le `.git` tue la surface Code qu'on voulait sauver) et n'oublie jamais un blob (fuite = permanente). Un magasin durable doit pouvoir OUBLIER ; git ne peut pas. [SUPERSÉDÉ le 07/12/2026 pour « magasin objet **effaçable** » posé en premier : ne plus prendre le canal principal R2 de `bascule-reprise §6` comme premier canal du coffre ; le chiffrement, la délégation à `bascule-reprise` et l'interdit du binaire dans git restent ; règle en vigueur : section « Périmètre ÉLARGI et ordre des canaux », point 2 ([noeud] puis [noeud], ensuite R2), ordre du 28/07/2026]
5. **INDEX, au REPO, la seule chose que git porte.** Une entrée append-only signée dans un index **au repo** (`delivered/coffre-a-pieces/_INDEX.jsonl` + `_LATEST.json`, convention de `journal-de-bord`) : sha256 + hash logique, taille, mime, provenance, date, **nom humain**, classe de sensibilité, **N URLs de fetch redondantes**, état de confiance. C'est la vérité **agnostique de surface** (doctrine `unicite-d-acces`), plus jamais un pointeur piégé dans une note d'une seule surface.
6. **CONFIANCE, deux états, jamais l'auto-attestation.** L'index écrit `REÇU` à l'ingestion. Il ne passe à `CONFIRMÉ` **qu'après un round-trip re-vérifié par une instance DISTINCTE de l'émettrice** (re-télécharge par le hash, re-vérifie le contenu). Un `✓ persisté` déclaré par la seule instance qui a écrit est un espoir déguisé en fait.

## Périmètre ÉLARGI et ordre des canaux (ordre 28/07/26)

Trois précisions données par l'humain, chacune comble un manque réel de la version ci-dessus.

1. **LES DEUX SENS, pas seulement l'entrant.** Le pipeline parlait des PJ *reçues*. l'humain : « **tout ce que tu fournis comme fichier depuis Chat, Code ou CLI ET ce qu'on te joint** ». Donc **tout fichier que JE produis et livre** (installeur, PDF, export, capture, script, brochure, topo) entre au coffre par le même pipeline, au moment de la livraison, avec son nom humain. Motif : un livrable que l'humain a validé et que je ne retrouve plus se re-fabrique de mémoire, et une reconstruction de mémoire perd les nuances validées, c'est le ratage fondateur des brochures, dans l'autre sens.
2. **LOCAL-FIRST, R2 EN SECOND.** L'ordre des canaux est **[noeud] puis [noeud]** (les deux miroirs de la flotte), **ensuite** R2. Le texte ci-dessus traitait R2 comme le canal de référence : c'est l'inverse de la doctrine local-first de la maison. R2 reste indispensable (surface aveugle, hors flotte, mobile) mais comme **second**, pas comme premier. **[noeud] n'est pas encore un miroir** ; il le deviendra sur un mot de l'humain, littéralement « **C'est [noeud], go miroir** », et ce jour-là [noeud] rejoint [noeud] et [noeud] dans le premier rang sans autre changement.
3. **IMMÉDIATEMENT, et en DISANT où c'est.** La persistance se déclenche à la réception ou à la livraison, dans le tour, jamais « à la prochaine passe ». Et toute mention d'une pièce s'accompagne de **où la retrouver** (nom humain + entrée d'index), jamais d'un simple « c'est gardé ». Rappel du gate de sensibilité ci-dessus : une pièce sensible est nommée par un **nom de fromage** (convention de caviardage maison) et jamais par son contenu.

## Rappel (côté « ressortir »)

- `rappel-archive` **DÉCOUVRE** la mention conversationnelle (« le fichier dont je te parlais »), l'**INDEX résout l'adresse** (nom/contenu → entrée), `bascule-reprise` **restaure** les octets (fetch la plus fraîche des N URLs, déchiffre, round-trip). Trois rôles, zéro doublon : le rappel n'est pas une nouvelle recherche, c'est une résolution d'adresse sur l'index.
- Depuis une **surface aveugle** : résoudre le nom/hash sur l'index (au repo, lisible via `[ecosysteme]-mcp`) → servir l'URL la plus fraîche ou router vers un relais à accès. Jamais « je ne l'ai plus », toujours une adresse.

## Acheminer une charge vers une AUTRE conv (les trois voies), outil : `passation.ps1`

Le pipeline ci-dessus règle **garder à vie**. Cette section règle le cas jumeau : **faire passer
maintenant** un contexte exhaustif, charge binaire incluse, à une conv sœur ou à une autre surface.
Même racine, la durée de vie n'est qu'un paramètre : *une charge a besoin d'un magasin ADRESSABLE,
et c'est l'ADRESSE qui voyage, jamais la charge.*

**Ne pas confondre avec le transport NOEUD A NOEUD (fiche 16, 19/09/2026).** Cette section règle
conv <-> conv ou surface <-> surface, où R2 est le magasin adressable légitime. Entre deux noeuds de
la FLOTTE ([noeud], [noeud], [noeud], [noeud]), la charge passe PAR LE PONT AGIR -- `engine/pousser_fichier.py` /
`engine/tirer_fichier.py`, jamais par R2 comme moyen de transport interne (R2 y reste légitime
seulement pour SERVIR un lien à un humain hors flotte). Voir `skills/[competence-privee]/SKILL.md`, section
« TRANSPORT INTER-NOEUD : compter les tiers, seuil zéro », et `engine/hooks/canal_possede_gate.py`.

**Le principe, et pourquoi il n'est pas négociable.** Le bus (ntfy/R2) est un canal de **messages**.
Il ne peut pas porter une image, un log de 40 Mo ni un dossier. Constat de l'humain, 19/07/2026 :
« *je t'envoyais des screenshots en disant à Haiku de les envoyer à l'ID de la conv, mais en réalité
il extrait seulement le texte et c'est normal, le bus n'est pas un hébergeur d'images* ». Exact, et
la réponse n'est pas de muscler le bus, c'est de **poser la charge dans un magasin et de ne faire
voyager que son adresse**. Un relais texte (Haiku sur Chat) ne peut relayer que du texte : lui
confier des octets est une impasse de conception, pas une défaillance de l'exécutant.

**Règle de choix (haiku-capable, aucune interprétation). Qui doit LIRE la charge ?**

| Lecteur | Voie | Magasin | État |
|---|---|---|---|
| une conv sur **cette machine** | **1, LOCALE** | `[racine-locale]<AAAA-MM-JJ>-<slug>\` | **implémentée + vérifiée** |
| une conv sur un **autre nœud de la flotte** | 2, FLOTTE | R2 (`engine/r2_put.py`) | **implémentée + vérifiée** (aller-retour réel sur R2) [SUPERSÉDÉ le 07/12/2026 pour « R2 » entre deux nœuds de la flotte : ne plus transporter la charge d'un nœud à l'autre par R2 ; `engine/r2_put.py` et son banc restent, pour la voie 3 ; règle en vigueur : paragraphe « Ne pas confondre avec le transport NOEUD A NOEUD » plus haut (fiche 16, 19/09/2026) (sa deuxième phrase tranche ce cas : entre deux noeuds de la FLOTTE, la charge passe PAR LE PONT AGIR), outil `engine/pousser_fichier.py` par le pont AGIR] |
| l'humain ou une surface **hors flotte** (Claude Chat Claude.ai, mobile, autre compte) | 3, HORS FLOTTE | R2 + **URL signée** | **implémentée + vérifiée**, mais l'URL **expire** (voir plus bas) |

**Toujours la PORTÉE MINIMALE qui couvre le lecteur.** Moins de portée = moins de transport, moins
de dépendances, moins d'exposition. La voie 1 est **gratuite** : zéro réseau, zéro chiffrement
nécessaire, et une conv sœur lit une image **directement par son chemin** avec l'outil Read. C'est
la voie **privilégiée** dès que l'humain et les convs sont sur le même nœud (le cas courant : CLI sur
[noeud] / [noeud] / [noeud]). Une conv sœur Claude Code CLI sur ce nœud se lance et se surveille par Claude, jamais par l'humain : `skills/spawn-cli-autonome/SKILL.md`, section « Un travail destiné au CLI ne s'écrit jamais comme une phrase à coller » (ordre du 07/12/2026).

**Contenu sensible** (secret, identifiant, jeton) : chiffrer AVANT dépôt (délégué à
`bascule-reprise`, AES-256) dès qu'on quitte la voie 1. En voie 1, le disque local fait déjà foi.

### La voie 1, en quatre commandes (`passation.ps1`, livré ici)

```powershell
$p = '[racine-locale]'
powershell.exe -NoProfile -File $p -Nouvelle 'mon-chantier' -Titre 'Ce qu''il faut reprendre'
powershell.exe -NoProfile -File $p -Ajouter 'C:\...\un-log.txt','C:\...\une-image.png' -Vers 'mon-chantier'
powershell.exe -NoProfile -STA -File $p -Capturer 'mon-chantier'            # écran entier (troubleshoot d'un nœud)
powershell.exe -NoProfile -File $p -Lister
```

`-Nouvelle` crée le dossier, un **squelette de brief** (`LIRE-MOI.md`), y **recopie le harnais de
capture silencieuse**, pose un **raccourci sur le Bureau**, et **imprime le message de bus prêt à
poster**. `-Capturer <slug> -Fenetre <exe> -FenetreArgs <args>` capture la fenêtre d'une application
sur un **bureau Windows invisible**, jamais rien à l'écran de l'humain. Le slug se résout **sans la
date** : une conv qui ne connaît que « poseur-logo-dpi » retrouve le dossier.

### Ce que le brief doit porter, sinon la passation échoue

**Déléguer, c'est franchir une frontière de contexte : rien ne la traverse que ce que le brief
contient explicitement.** Un réflexe que JE possède ne s'applique pas tout seul à l'instance que je
lance. Le squelette impose donc, dans l'ordre : **geste 0 = la sonde de swarm en commande exécutable**
(pas « vérifie l'état »), la tâche sans ambiguïté, ce qui est déjà là **par chemin**, les boutons à
tourner **avec fichier + symbole exact + valeur actuelle**, les gardes avec la commande de banc **et
sa sortie ATTENDUE**, le contexte lié en verbatim, et la preuve à produire à la fin.

### Voies 2 et 3 : la primitive existe (`engine/r2_put.py`), et voici sa portée EXACTE

La pièce qui manquait est livrée : **`engine/r2_put.py`**, « dépose ce fichier sur R2 et rends-moi
clé + sha256 + taille », avec **vérification par round-trip** (on re-télécharge, on recalcule le
sha256, on compare ; divergence ⇒ exception). Un PUT non relu n'est pas une preuve de dépôt.

```powershell
python [racine-locale] 'C:\...\capture.png' --prefix 'passation/'
# -> {"url": "...", "key": "passation/<ts>-<sha8>-capture.png", "sha256": "...", "octets": 123456}
```

```python
from r2_put import r2_put
res = r2_put(chemin, prefixe="passation/")   # lève si le round-trip ne matche pas
```

**Ce qui est vérifié** (banc `engine/test_r2_put.py`, 22 tests [CORRIGÉ le 07/12/2026 : 31 tests ; `grep -c "def test_" engine/test_r2_put.py` rend 31], dont un aller-retour **réel** sur
R2 qui nettoie derrière lui) : dépôt, relecture, détection de corruption / troncature / objet
illisible, échec du PUT, creds absents, et un **contrôle négatif** qui prouve que le banc vire au
rouge si l'on neutralise la couture de vérification.

**Voie 2, un autre nœud de la flotte : couverte.** Le nœud pair a les creds `R2_*` ; il lit
l'objet par sa **clé**. Le bus ne transporte que la clé et le sha, jamais les octets. [SUPERSÉDÉ le 07/12/2026 pour « Voie 2, un autre nœud de la flotte : couverte » par R2 : ne plus faire lire au nœud pair un objet R2 pour un transport interne à la flotte ; la voie 3 par R2 reste ; règle en vigueur : paragraphe « Ne pas confondre avec le transport NOEUD A NOEUD » plus haut (fiche 16, 19/09/2026) (sa deuxième phrase tranche ce cas : entre deux noeuds de la FLOTTE, la charge passe PAR LE PONT AGIR) et `skills/[competence-privee]/SKILL.md`, section « TRANSPORT INTER-NOEUD » (18/09/2026)]

**Voie 3, hors flotte : couverte et DURABLE 7 JOURS.** Mesuré le 20/07 : le bucket est **privé**,
un GET anonyme sur l'URL canonique est **refusé**, l'URL nue rendue par `r2_put` **ne s'ouvre
pas** depuis un mobile ou une conv claude.ai. Le véhicule réel est donc l'option
**`--presign-to <fichier>`** (verbe `-Publier -Signer` côté `passation.ps1`), qui écrit une **URL
signée dans un fichier** (jamais sur stdout, jamais dans un log, jamais en ligne de commande, un
hook bloque les jetons en argv). Vérifiée end-to-end : HTTP 200, octets identiques à la source.

**L'URL signée vit 7 jours** (`EXPIRE_VOIE3_DEFAUT = 604800 s`, dans `engine/r2_put.py`), plus 1 h.
C'est le **maximum autorisé par SigV4**, et c'est mesuré, pas supposé : 604800 s → **HTTP 200** ;
691200 s (8 j) → **HTTP 400 `InvalidArgument`**. Attention, `boto3` **ne valide pas** cette borne :
il signe volontiers une URL de 8 jours que R2 refusera à l'ouverture, d'où un contrôle explicite à
la génération, on ne remet pas un lien mort à un lecteur qui ne pourra pas diagnostiquer.

**Arbitrage tranché le 20/07** (signal `2026-07-20T0030Z-...voie3-lecture-anonyme-durable`) :
**pas de bucket public.** Une URL signée longue donne la même durabilité utile pour une passation,
sans bucket anonymement lisible, sans second jeu de creds, et l'accès **expire par construction**
au lieu de dépendre d'une purge à écrire et à surveiller. Au-delà de 7 jours, on **régénère**,
c'est un geste d'un détenteur des creds, pas une dérogation.

**Contenu sensible : chiffrer AVANT dépôt** (délégué à `bascule-reprise`, AES-256). Règle
inchangée, et la durée longue la rend **plus** importante, pas moins : l'URL signée protège
l'**accès**, jamais le **contenu**. Elle donne la lecture à quiconque l'obtient, elle se traite
comme un secret, sur 7 jours au lieu d'une heure.

## Placement (anti-doublon, verdict Intégrateur)

- **Déclencheur d'ingestion : PAS dans `capteur-de-contexte`.** Son filtre sémantique renvoie explicitement une « PJ-pour-tâche » vers l'arbitrage de `skill-check` et n'archive que les FAITS. Y greffer un persist-tout casserait ce filtre. `capteur` lit le fichier comme *source de faits* ; le coffre le persiste comme *octets*. **Orthogonaux, co-tournent.** Garde dure : `capteur` émet déjà l'accusé de trouvabilité d'un dépôt muet, le coffre n'en émet **pas un second**.
- **Magasin : ni extension de `journal-de-bord`, ni magasin neuf.** Un binaire n'est pas un événement (un `type:"asset"` violerait son modèle un-événement-par-ligne, per-conv, autoritaire-en-avant). On RÉUTILISE son *contrat* de stockage 3-acteurs + verify + nommage `_LATEST` ; le *mécanisme* binaire reste `bascule-reprise §6`.
- **Rappel : ni `rappel-archive` seul, ni `[competence-privee]`.** Le premier fait de la découverte conversationnelle, le second est la carte opérationnelle. L'adressage contenu/nom → binaire vit dans l'INDEX du coffre.

## Modes de défaillance connus (sortis hors prod)

- **Le vrai point unique n'est pas l'hôte, c'est le SECRET.** Redonder 3 hébergeurs ne protège pas de la perte de la clé AES unique ni de la révocation du token unique. `redondance-multi-canal` doit s'appliquer **à la clé et au token**, pas qu'au stockage. « À vie » honnête = « tant que la clé, le token et ≥1 hôte survivent ».
- **L'index qui ment.** Une entrée `CONFIRMÉ` dont le blob a été GC/expiré = 404 au pire moment. Parade : le vérificateur de liens morts (déjà défini, `state/automatisation-planifiee.md`) re-teste les URLs en cadence et RE-passe l'état à `REÇU`/`À REMPLACER` si un round-trip échoue. Un `CONFIRMÉ` n'est jamais éternel sans re-vérification.
- **Pourriture d'hôte** (502, expiration 72h, refus d'IP, incident réel tracé le 21/06/26) : couverte par la réserve prête de `redondance-multi-canal`, jamais retomber sous 2 live.

## Honnêteté pré-prod (grade prod = instances fraîches)

Le **grade prod** du round-trip est le critère de réfutation nommé au CT boosté : *un log où une instance FRAÎCHE, AVEUGLE, distincte de l'émettrice, re-télécharge la PJ par son hash et valide le contenu APRÈS rotation du token et APRÈS 30 jours.* Tant que ce log n'existe pas, le système est **candidat**, pas prouvé. C'est le banc final, à ne jamais annoncer « vérifié » sur la seule recette (garde CRV héritée de `banc-de-declenchement`).

<!-- greffe-piece-jointe-ingeree-jamais-redemandee-2026-08-26 -->
## Une pièce jointe se PERSISTE à la réception, elle ne se REDEMANDE jamais (26/08/2026)

Ordre, verbatim : « on n'est pas censé dépendre du cloud ou du local, on a les deux, il y
a un vrai souci dans ta réflexion ».

FAUTE MESURÉE, session Chat 2026-08-26#6. l'humain dépose une photo dans une conversation Chat. Le pont
local AGIR cesse de répondre. J'écris au ledger que la pièce « ne survivra pas à la bascule » et je
lui demande de la REDÉPOSER dans la conversation suivante. Dans le MÊME tour, j'appelle
`sessions_view` et j'obtiens une réponse : le canal cloud était donc VIVANT pendant que je déclarais
ne pas pouvoir transporter le fichier. J'ai utilisé le canal vivant pour me plaindre du canal mort.

Le geste correct a pris trois appels et zéro geste humain : `transit_r2.py presign`, `curl -T` depuis
le bac à sable, `pull` avec sha256 vérifié. 163 688 octets, HTTP 200, empreinte identique.

DÉCLENCHEUR, au moment où la faute se commet et pas ailleurs : **dès qu'une pièce jointe binaire
arrive dans une conversation, elle est INGÉRÉE avant tout autre geste**, sans attendre qu'on
demande de la garder. Une surface de conversation n'est pas un support : elle est aveugle et
jetable. Le pointeur de surface est déjà nommé « bug brochures » dans la description de cette
compétence, et il vient d'être repayé : une règle déjà écrite qui ne se déclenche pas ne protège
de rien. [CORRIGÉ le 07/12/2026 : « (bug brochures) » n'est plus dans la description, il en a été déplacé le 03/12/2026 et vit sous le titre de ce corps (ligne « Déplacé de la description le 03/12/2026 ») ; source : `git log -S '(bug brochures)' -- skills/coffre-a-pieces/SKILL.md`]

INTERDIT DE FORMULATION, vérifiable mécaniquement : les phrases « redépose-le », « renvoie-moi le
fichier », « il faudra le re-uploader » sont INTERDITES tant que la file d'ingestion n'a pas été
tentée sur TOUS les canaux et que chacun n'a pas échoué par une mesure. Demander à un humain de
refaire un geste qu'un canal encore vivant permet d'éviter est une faute, pas une précaution.

<!-- greffe-local-d-office-et-organe-hook-2026-12-16 -->
## LOCAL D'OFFICE, CLOUD SOUS QUATRE CONDITIONS, ET UN ORGANE QUI NE DÉPEND PLUS DE MA MÉMOIRE (16/12/2026)

Ordre, 16/12/2026 (session 2026-12-16#9), verbatim : « quand on te joint une QUELCONQUE pièce jointe ou qu'un quelconque élément que tu génère (peu importe le format) doit être sauvegardé, tu vas immédiatement le sauvegarder en local et dans certains cas surtout si c'est léger et que ça n'impacte pas le budget R2/GitHub en cloud lorsqu'il n'y a pas de données sensibles ou hautement sensibles dedans et que c'est justifié pour des raisons de rapidité ou de performances notables. » Il remplace l'ordre du 20/08/2026 (« ET en local ET sur le cloud ») et précise le point 2 de la section du 28/07/2026 : le cloud n'est plus un second rang systématique, c'est une exception.

CAS PAYÉ. Session 2026-12-14#10 (un proche, séjour client) : deux exports WhatsApp de client, `WhatsApp_Chat_-_client_1.zip` et `WhatsApp_Chat_-_client_2.zip`, ont été LUS, résumés, et jamais versés au coffre. Session 2026-12-15#19 : la question du nombre de bagages n'a plus trouvé sa source. Le résumé ne portait pas les bagages, les octets étaient restés dans le bac à sable d'une autre conversation, et la session a redemandé les deux zips. La règle était écrite depuis le 14/08/2026 ; elle dépendait de ma mémoire au moment de la réception.

Trois règles, chacune avec sa question fermée, sa sonde et son seuil :

1. **LIRE N'EST PAS GARDER.** Question : la pièce que je viens de lire, d'extraire ou de résumer a-t-elle une ligne au coffre ? Sonde : `Select-String -Path delivered\coffre-a-pieces\_INDEX.jsonl -Pattern <sha256>` sur le nœud. Seuil : 0 ligne = pièce perdue, même si son contenu a servi. Un résumé ne remplace jamais la source : la question de demain porte sur le détail que le résumé a laissé.
2. **LOCAL D'OFFICE.** Question : la pièce est-elle posée sur un nœud de la flotte ? `engine/coffre_pose.py` pose en local par défaut (nœud qui exécute, [noeud] et [noeud] inscrits « A TIRER »). Le cloud est l'option `--cloud "raison"`, que le script REFUSE si la pièce est `--sensible` ou pèse plus de 5 Mo. Une pièce jointe est sensible d'office. Le transit R2 n'est pas un stockage : `transit_r2.py pull` le supprime après le contrôle du sha256. Seuil : `"cloud": {"copie": true}` sur une pièce sensible = 0 ligne admise.
3. **L'ORGANE, PAS [noeud] MÉMOIRE.** Le plugin la-solution-chat porte `hooks/coffre_garde.py` (source : `plugin-hooks/la-solution-chat/`, copiée par `engine/build_marketplace.py`). UserPromptSubmit injecte la liste des pièces sans reçu et le rappel G5 ; Stop bloque UNE fois la fin du tour tant qu'une pièce n'a pas de reçu ou que le G5 n'est pas fait ; PostToolUse note les livrables (SendUserFile, artefacts publiés) et les gestes G5. Sonde : `python engine/tests/test_coffre_garde.py`. Seuil : code 0 (16 cas, dont un sabotage qui doit rougir).

GESTE, en quatre blocs : `python3 ${CLAUDE_PLUGIN_ROOT}/hooks/coffre_garde.py liste` imprime (1) les presign pour le pont AGIR, (2) les `curl -T` du bac à sable, (3) le tirage plus `coffre_pose.py --session <sid> --sensible`, (4) `coffre_garde.py recus`, qui lit les lignes `RECU-COFFRE` et pose les reçus par sha256. Le reçu est ce que le hook vérifie ; sans lui la pièce reste « en attente ».

SONDE RÉTROACTIVE : `python engine/coffre_audit_pj.py --depuis <AAAA-MM-JJ>` relit les transcripts Chat et liste chaque pièce jointe absente du coffre. Code 1 = au moins une absente.

Interdit maintenu (section du 26/08/2026) : « redépose-le », « renvoie les zips » restent interdits tant que (a) la conversation d'origine n'a pas été réveillée pour verser elle-même ses pièces, son bac à sable les garde jusqu'à 30 jours, et (b) chaque canal n'a pas échoué par une mesure.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « garde ce fichier », « ressors le fichier », « ressors-moi le fichier », « le fichier que je t'avais donné », « le coffre à pièces », « coffre à pièce », « passation », « passe ça à une autre conversation ».
- **Sortie parlée.** Jamais de clé de stockage, d'empreinte, d'URL signée ni de chemin lus. La voix dit le nom humain de la pièce et l'endroit où elle arrive (« je te l'envoie sur le téléphone », « elle est sur le Bureau ») ; une pièce sensible se nomme par son nom de fromage.
- **Zéro autorisation.** Ingérer une pièce jointe à réception est un geste d'office, jamais « je la garde ? » ; et « redépose-la » reste interdit tant que tous les canaux n'ont pas échoué par une mesure (section du 26/08).
- **Rappel.** Résoudre le nom sur l'index est une LECTURE, donc possible même après expiration de l'attente ; servir les octets (lien signé vers le téléphone, copie au Bureau) part côté machine.
- **Travail de fond.** Stockage chiffré, passage en CONFIRMÉ par une instance distincte, passation par les voies 2 ou 3 : un ouvrier côté machine (`spawn-cli-autonome`) va au bout et notifie.
- **Limite de l'outil d'attente.** Jamais « j'attends le round-trip puis j'écris l'index » : après expiration, seule la lecture reste ; c'est l'ouvrier qui écrit l'entrée d'index et la fait confirmer.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
