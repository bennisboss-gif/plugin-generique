---
name: confidentialite-par-defaut
portee: ouverte
description: "Confidentialité et minimisation PAR DÉFAUT : à CHAQUE installation ou ajout d'une solution (logiciel, app, service, extension, OS, onboarding de nœud), désactiver D'OFFICE et sans le demander tout ce qui collecte ou partage des données, la vérification de MAJ non désirée, la géolocalisation et le superflu, de façon RÉVERSIBLE. JAMAIS la sécurité : on coupe la COLLECTE, pas la protection. Répercute sur l'EXISTANT comme sur tout choix FUTUR, toutes surfaces. S'AUTO-DÉCLENCHE dès qu'on installe / empaquette / ajoute / onboarde / configure une solution. DÉCLENCHEURS EXPLICITES : 'confidentialité par défaut', 'durcis la vie privée', 'coupe la télémétrie', 'désactive le superflu', 'minimise la collecte', 'privacy by default'. Et ANONYMISER avant toute IA hors liste blanche (sur Chat : anonymiser_texte). Jamais si noyé dans un copier-coller. Compose avec sdi-empaquetage, [competence-privee], [competence-privee], veille-techno ; ne double aucun."
---

# Confidentialité par défaut (minimisation à l'installation)

Principe souverain, ordre 2026-07-24 : **quand on installe ou ajoute une solution, si on PEUT désactiver la
collecte/partage de données et le superflu, on le fait D'OFFICE** -- sans demander, sans attendre une plainte. La
vie privée et la sobriété sont le DÉFAUT, pas une option à soumettre. Ce réflexe vaut sur l'EXISTANT (rattraper ce
qui est déjà posé) ET sur tout choix FUTUR (dès la pose), et sur TOUTES les surfaces (Windows, Android, apps,
navigateurs, extensions, services cloud, OS).

## La garde qui ne plie jamais : COLLECTE coupée, PROTECTION intacte
On coupe ce qui REMONTE ou PARTAGE (télémétrie, analytics, crash-reports, métadonnées réseau, art auto, ID pub,
suggestions, "usage & diagnostics", MAJ-notif intrusive) et ce qui est SUPERFLU. On NE coupe JAMAIS :
- les **patchs de sécurité** (Windows Update de sécurité reste ON ; distinguer "vérif de MAJ applicative intrusive"
  d'un "canal de sécurité") ;
- la **sécurité du compte** (2FA, garde de session, antivirus) -- jamais désactivée, jamais (cf. capteur-de-contexte) ;
- une **fonction que l'utilisateur VEUT** (une MAJ auto qu'il souhaite, une sync qu'il utilise). Minimiser n'est pas mutiler.
- l'**OBSERVABILITÉ D'UN ORGANE DONT ON DÉPEND** (ordre 2026-07-26) -- voir ci-dessous, c'est la garde la
  plus contre-intuitive des quatre, parce qu'elle a l'AIR d'aller contre la minimisation.

## Diagnostic et optimisation ne s'opposent pas : c'est une FAUSSE DUALITÉ (ordre 2026-07-26)
Couper l'observabilité pour "alléger", c'est se priver du moyen de savoir qu'on optimise un système cassé. Une
panne qu'on ne voit pas coûte du bruit, du temps perdu et des tokens dépensés à croire que tout va bien : c'est de
l'**ANTI-optimisation**. Optimiser sans diagnostic, c'est polir une bouse de vache -- au bout, c'est toujours une
bouse. Diagnostiquer tôt et agir tôt est donc un ACTE d'optimisation, pas son contraire.

**Ce que ça change concrètement** : un canal de diagnostic n'est PAS du "superflu" par défaut. Avant de couper un
journal, une trace, un compteur ou un capteur, poser la question qui tranche : **est-ce l'observabilité d'un organe
dont je DÉPENDS ?** Si oui, on le garde -- et s'il est déjà coupé, on le RARME.

**Le discriminant, et il n'est pas mécanisable** (cf. `partition-cable-jugement-tranchee-par-la-mesure`, nom de leçon
sans fichier au dépôt, cité de seconde main par `lessons/2026-07-26-diagnostic-et-optimisation-ne-s-opposent-pas.md`
l. 51 et 76 : c'est ce fichier qu'on ouvre) : ce n'est
pas "un journal c'est bien". C'est le lien entre CE canal et un organe PORTEUR. Exemple mesuré le 2026-07-26 :
`Microsoft-Windows-TaskScheduler/Operational` est load-bearing (les tâches planifiées SONT les mains de la flotte :
rattrapage de dette, capteurs, refresh d'URL, courtier d'élévation) -> armé sur les 4 noeuds. Au même moment,
`Microsoft-Windows-DriverFrameworks-UserMode/Operational`, verbeux et ne portant aucun de nos organes, est LAISSÉ
coupé : l'allumer serait du bruit, pas du diagnostic. La garde ne dit pas "rallume tout", elle dit "ne t'aveugle
pas sur ce qui te porte".

**Ce qui l'a payée** : ce jour-là, [noeud] était désarmé depuis trois jours sans que rien ne le dise, et 5 tâches de [noeud]
ont été désactivées deux fois par un auteur qu'on n'a PAS pu nommer -- précisément parce que ce journal était
coupé. L'angle mort était exactement sur l'organe qui a lâché.

**La forme qui rend la garde acceptable** : un instrument se pose BORNÉ et RÉVERSIBLE (journal plafonné, mode
circulaire, ligne d'annulation donnée avec). Le coût d'un canal borné est fini et connu ; le coût d'une panne
invisible ne l'est pas. C'est cette asymétrie qui tranche, pas une préférence pour les journaux.

## Le réflexe (quand ça tire)
À CHAQUE : installation / empaquetage (sdi-empaquetage) / ajout d'une app ou extension / onboarding d'un noeud /
première configuration d'un logiciel. Le contrôle mental : *"qu'est-ce que cette solution collecte / envoie /
vérifie par défaut, et lesquels puis-je couper sans casser ce qui sert ?"* -> couper le coupable, tout de suite.

## Checklist par défaut (ce qu'on coupe d'office)
1. **Télémétrie / analytics / "usage & diagnostics" / statistiques d'utilisation** -> off.
2. **Remontée d'erreurs / crash-reports automatiques** -> off (ou "demander", jamais "envoyer auto").
3. **Métadonnées / art / vignettes récupérées en réseau** (ex. VLC album-art) -> off.
4. **Vérification / notification de MAJ intrusive** (applicative) -> off. (PAS les patchs de sécurité OS.)
5. **Géolocalisation** quand la solution n'en a pas besoin -> off.
6. **Publicité / ID publicitaire / contenu sponsorisé / suggestions** -> off.
7. **Comptes / cloud sync / "connexion pour améliorer le produit"** non désirés -> off / non connecté.
8. **Démarrage auto, agents résidents, tâches planifiées superflues** de l'éditeur -> off.
9. **Dialogue "politique de confidentialité au 1er lancement"** -> PRÉ-RÉPONDU "non" via la config, jamais laissé
   défaut (le pré-répondre AVANT le 1er lancement, pas après, sinon un fetch a déjà eu lieu).

## Le cadran opérationnel vs fork (procuration G6)
- **Opérationnel-sur-réversible => GO d'office**, sans demander : la coupure est réversible, ne casse aucune
  fonction voulue, reste dans mon write-scope. Ex. couper la télémétrie d'une app, poser un vlcrc durci, désactiver
  DiagTrack quand la politique télémétrie est déjà à 0.
- **Vrai fork => SOUMETTRE à l'humain** (une question cadrée, pas un menu vague) quand : risque de CASSER une fonction
  qu'il pourrait vouloir, PERTE de capacité (géoloc coupée = plus de météo/"localiser mon appareil"), effet
  IRRÉVERSIBLE ou difficile à défaire, service SYSTÈME critique, ou arbitrage qui DÉPEND de la personne / du rôle
  du noeud (un serveur fondateur se durcit fort ; la machine familiale de un proche/un proche ne doit RIEN casser).
- Doute réel => une question d'une ligne, jamais une présomption.

## Réversibilité obligatoire
Toute coupure système (services, registre, tâches) s'applique **de façon réversible** : on ENREGISTRE l'état
antérieur (StartType, valeur) dans un manifeste daté AVANT de changer, et on livre un `-Restore` qui rejoue l'état
d'origine (même esprit que le `ANNULER.ps1` d'[competence-privee]). Une coupure sans chemin de retour n'est pas
"opérationnelle" : elle est un fork. Idempotent, contexte utilisateur ou élevé selon la cible, per-noeud/per-profil.

## Leviers PAR SURFACE

### Windows (coupe la collecte + services réellement inutiles ; identifie les leviers forts)
- **Télémétrie** : `AllowTelemetry=0` (HKLM Policies\DataCollection) ; service **DiagTrack** (Connected User
  Experiences and Telemetry) -> Disabled ; **dmwappushservice** -> Disabled ; tâches planifiées CEIP
  (`\Microsoft\Windows\Customer Experience Improvement Program\*` : Consolidator, UsbCeip) + Application Experience
  (Microsoft Compatibility Appraiser) -> Disable. [opérationnel-sur-réversible]
- **Publicité / suggestions** : `AdvertisingInfo\Enabled=0` ; ContentDeliveryManager
  `SilentInstalledAppsEnabled=0` + `SubscribedContent-*Enabled=0` (stoppe l'auto-install de bloatware et les
  suggestions Menu Démarrer). [opérationnel-sur-réversible]
- **Remontée d'erreurs** : WerSvc laissé Manual (déjà inactif) ; ne pas casser le diagnostic à la demande.
- **Géolocalisation** : service **lfsvc** -> Disabled SI le noeud n'a aucun usage de localisation. [FORK sur un poste
  de l'humain / familial : il peut vouloir météo/localiser ; GO d'office sur un noeud serveur fondateur.]
- **Optimisation (leviers forts, classer op/fork)** : services inutiles selon l'usage réel -- Xbox
  (Xbl*/XboxNetApiSvc) si pas de jeu, MapsBroker si pas de Cartes, RetailDemo, Fax, RemoteRegistry (déjà Disabled =
  bon). Un service **réellement inutile** (aucun consommateur sur ce noeud) et **réversible** = GO ;
  une coupure qui touche une capacité potentiellement voulue = FORK. Ne JAMAIS toucher aux patchs de sécurité.
- Enforcement flotte = un script RÉVERSIBLE (`work/maintenance/windows-privacy-hardening.ps1`, manifeste + `-Restore`),
  posé/rejoué par le baker de parité (comme le fond d'écran) et la maintenance mensuelle.

### Android (via Shizuku/ADB, cf. enrôlement flotte mobile)
- Désactiver "Usage & diagnostics" / envoi de données Google + télémétrie constructeur (paquets OEM) via
  `pm disable-user` sous Shizuku ; ID pub réinitialisé + "supprimer l'ID" ; permissions au strict minimum
  (localisation "seulement pendant l'usage" ou jamais) ; pas de compte publicitaire ; store minimal. [op vs fork
  selon le paquet : un paquet OEM inconnu = FORK, un tracker connu = GO.]

### Applications / navigateurs
- À l'install : privilégier les **flags installeur** qui coupent la télémétrie ; à défaut, config juste après
  (patron vlcrc). Navigateurs : télémétrie off, pas de sync non désirée, DNS/recherche neutres ; extensions au
  minimum. Tout futur logiciel du socle flotte suit le **patron VLC** (ci-dessous).

## Câblage per-surface (comment le réflexe MORD partout)
- **Code / CLI** : CETTE compétence (auto-déclenchement à l'install) + la leçon
  `lessons/2026-07-24-confidentialite-par-defaut-a-l-installation.md` (mord Code/CI) + **sdi-empaquetage** (étape
  OBLIGATOIRE de durcissement à tout empaquetage) + la **parité flotte** (le baker installe DURCI, ex. VLC).
- **Chat (claude.ai)** : note mémoire re-lue (pas de hook là-bas) -- le réflexe entre dans le paquet de reprise.
- **Per-OS / per-noeud** : script réversible Windows ci-dessus ; Android via l'enrôlement mobile.
- **Compose avec** (liste de la description) : `sdi-empaquetage`, `[competence-privee]`, `[competence-privee]`, `veille-techno` ;
  ne double aucune.

## Anonymiser avant de confier un texte à une IA (ordre du 27/09/2026)

Verbatim : « un hook et garde-fou sur toutes les apps qui anonymise ce qui doit l'être avant de leur confier (sauf si elles sont sur notre whitelist, qui n'existe pas encore mais que tu vas créer toi même, en jugeant seul) ».

**Le discriminant est le DESTINATAIRE.** La liste blanche `doctrine/liste-blanche-ia.json` (page lisible `doctrine/liste-blanche-ia.md`) juge chaque destination : CONFIANCE (Anthropic en première partie, nos modèles locaux, notre infrastructure, les propres comptes Google de l'humain), ANONYMISER (service d'IA tiers dont la fonction supporte un pseudonyme : Firecrawl, context7, Kiwi.com, les alias cloud de la passerelle LiteLLM, `opus` compris puisqu'il passe par OpenRouter), PROPRE OU REFUS (un outil qui AGIT : Composio, Shopify, tout outil inconnu), PLANCHER (WebFetch et WebSearch), REFUS (appel direct à une API d'IA tierce depuis une commande). Vers une destination hors confiance, la FORME devient sensible : courriel, téléphone, IBAN, carte, adresse, pièce d'identité, plaque, noms du registre et des clients, hôtes et IP internes, en plus du coffre.

**Sur Claude Code (CLI et application), c'est mécanique** : le hook `anonymiseur_gate.py` pseudonymise l'entrée des outils à anonymiser, refuse les actions tierces qui porteraient une donnée identifiante, refuse les appels directs ; le pipeline `sortie_pipeline.py` restaure les pseudonymes dans la réponse. Rien à faire à la main, sauf lire le refus et prendre la voie qu'il indique.

**Sur Chat (claude.ai), aucun hook ne mord : le réflexe est le mien.** Avant d'appeler un connecteur qui n'est pas de confiance :
1. `verdict_destination(<connecteur ou outil>)` sur le serveur [ecosysteme], si je doute du verdict ;
2. ANONYMISER : `anonymiser_texte(<le texte>)`, j'envoie au tiers le seul texte rendu, je garde la table, puis `restaurer_texte(<réponse>, <table>)` ; la table ne part JAMAIS chez le tiers ;
3. PROPRE OU REFUS : rien d'identifiant ne part ; si l'usage l'exige, la voie de confiance (connecteurs natifs Gmail, Agenda, Drive) ou la question à l'humain ;
4. une commande par LIVE AGIR qui appelle une IA tierce en direct est refusée par le pont lui-même : passer par la passerelle LiteLLM.

**Un connecteur ajouté au compte sans être jugé reçoit du texte sans aucune garde.** `python engine/anonymiseur/sonde_connecteurs.py` compare les connecteurs branchés à la liste ; un « NON JUGÉ » se juge dans le JSON (verdict, raison, date), il ne se coupe pas d'office. Recommandation en attente de l'humain : déconnecter Composio du compte (jetons OAuth et bash distant pour un seul usage connu, la lecture d'un reel public).

Doctrine complète : `doctrine/anonymisation-avant-ia.md`. Leçon : `lessons/2026-09-27-un-texte-ne-part-vers-une-ia-hors-liste-blanche-qu-anonymise.md`.

### Confier un texte à une autre IA : la cascade (ordre du 25/12/2026)

Organe : `engine/anonymiseur/ia_tierce.py`. Une IA locale repère les données, le code les remplace, l'IA tierce travaille, le code remet les vraies valeurs. Gemini, DeepSeek, Kimi, Qwen, GLM. Claude et ChatGPT restent de confiance et n'y passent pas.

1. **Ai-je besoin d'une autre IA ?** Oui seulement si la personne la demande, ou si elle fait nettement mieux que moi sur cette tâche. Non : je réponds moi-même, sans parler d'anonymisation. Aucune alerte dans ce cas.
2. **J'envoie la demande** `{"texte": "...", "consigne": "...", "alias": "gemini-flash"}`.
   - Compte de l'humain et d'un proche, et ChatGPT : LIVE AGIR, `write_file` avec noeud = [noeud] vers `[profil-utilisateur]<mot>.json`, puis `run_powershell` avec noeud = [noeud] : `python [profil-utilisateur] <ce fichier>`. [noeud] éteint : même geste avec noeud = [noeud]. Le script efface le fichier.
   - un proche et un proche : LIVE AGIR, `utiliser_service`, service `ia-tierce`, POST `/demande`.
3. **Je lis `etat`** :

| etat | Ce que ça veut dire | Mon geste |
|---|---|---|
| OK | [noeud], sinon [noeud], [noeud], [noeud], [noeud] a repéré les données | donner `reponse` |
| RELAIS | aucun poste local ne répond, rien n'est parti | relire le texte, rappeler avec `relais` = chaque nom, société, coordonnée, adresse recopiés exactement ; ne pas alerter la personne |
| CHOIX | je ne peux pas repérer moi-même (`relais_impossible` = true), rien n'est parti | prévenir la personne avec le message rendu ; après son oui seulement, `choix_utilisateur` = `envoyer` ; vaut aussi pour un proche et un proche |
| PANNE | l'IA tierce ne répond pas | autre alias, ou répondre moi-même |
| REFUS | alias inconnu ou texte vide | corriger la demande |

Limites à dire quand elles comptent : ni image, ni PDF, ni audio ; un nom de deux lettres peut passer ; un texte sans nom peut trahir quelqu'un par son contexte. Preuves : `banc_anonymiseur.py` famille I (cascade), `banc_ia_tierce_reel.py <poste>` (120 textes fictifs sur un vrai poste).

## Le portrait d'une personne sur le compte partagé (règle du 12/12/2026)

Posée le 12/12/2026 par le propriétaire de cette compétence (signal SIG-2026-12-07T1900Z-confidentialite-portrait-d-un-tiers, relevé par le correcteur de `[competence-privee]`), en prolongement de `doctrine/degres-de-sensibilite.md`. Le compte Claude est partagé : n'importe qui peut ouvrir une conversation et demander un bilan sur quelqu'un d'autre. Défaut minimal et réversible, l'humain peut l'élargir.

1. **Le bilan d'une personne lui appartient.** Le destinataire par défaut d'un bilan (`[competence-privee]` ou tout bilan approfondi) est la personne qu'il décrit, établie par `[competence-privee]` avant tout travail.
2. **Demandé par un TIERS** (le bilan de quelqu'un d'autre que celui qui parle) : seul le volet professionnel adossé aux faits se sert (capacités, rigueur de travail, preuves traçables). Le profil psychologique, les bords à travailler et la synthèse intime ne se produisent pas sans l'accord exprès de la personne décrite, recueilli auprès d'elle et non supposé.
3. **Rien ne migre d'une personne vers une autre.** Un bilan ne s'écrit ni dans le profil, ni dans les notes, ni dans un livrable d'une AUTRE personne ; une déduction sur quelqu'un ne devient jamais un fait de son profil sans sa confirmation (règle « confirmable » de `[competence-privee]`).
4. **Le document personnel (le PDF souvenir et ses semblables)** se remet à la seule personne concernée. Il ne se verse pas dans le dépôt git ; il ne se range au `coffre-a-pieces` (canal chiffré) qu'à sa demande ; un fichier de travail intermédiaire qui en porte le contenu ne reste pas en clair sur un nœud partagé une fois la remise confirmée.
5. **Vers une IA hors liste blanche**, un bilan est un texte qui désigne une personne : la section précédente s'applique (anonymiser, sinon refus).

## Instance de RÉFÉRENCE : VLC (le patron à copier)
Premier cas concret livré le 24/07 : `mcp-server-agir/per-node/install-vlc.ps1` pose le MSI officiel PUIS durcit
`%APPDATA%\vlc\vlcrc` AVANT tout 1er lancement -- `metadata-network-access=0`, `album-art=0`, `qt-updates-notif=0`,
`qt-privacy-ask=0`, `qt-recentplay=0` -- en MERGE (préserve le reste), sur tous les profils, ENFORCE à chaque passe
de parité. Tout NOUVEAU logiciel ajouté au socle copie ce patron : install officiel vérifié + durcissement vie
privée juste après, réversible, idempotent. Détail = `state/parite-flotte-programme.md`.

## Gardes
- **Per-profil** : un proche/un proche = ultra-conservateur, ne RIEN casser ; noeud serveur fondateur = durcir fort ;
  l'humain = son daily driver garde les fonctions qu'il veut (soumettre les forks qui le concernent).
- **Honnêteté M2** : ne pas prétendre couper une "télémétrie" qui n'existe pas (VLC n'a ni analytics ni géoloc) --
  nommer ce qui est RÉELLEMENT coupé, ni plus ni moins.
- **Mesurer, pas supposer** : sonder l'état RÉEL (service Running ? clé présente ?) avant et après, jamais "ça
  devrait être coupé".

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « confidentialité par défaut », « durcis la vie privée », « coupe la télémétrie », « coupe la télé métrie », « désactive le superflu », « minimise la collecte », et « privacy by default » prononcé à la française (« privacy baille défaut »).
- **L'anonymisation tient en vocal.** Une conversation vocale est une surface Chat : aucun hook ne mord. Avant tout connecteur hors liste blanche, `anonymiser_texte` puis `restaurer_texte`, sans le commenter à voix haute.
- **Sortie parlée.** La voix dit ce qui a été coupé, en une phrase (« télémétrie et publicité coupées, réversible ») ; ni clé de registre, ni nom de service, ni manifeste ne se lisent.
- **Zéro autorisation.** Couper d'office une collecte réversible, jamais « je coupe la télémétrie ? ». Seul le vrai fork (perte de capacité voulue, poste familial, effet irréversible) se pose, en une question fermée.
- **Travail de fond.** Le script de durcissement réversible, son manifeste et son `-Restore` passent par un ouvrier côté machine (pont AGIR, `spawn-cli-autonome`), qui mesure l'état avant et après.
- **Limite de l'outil d'attente.** Jamais « j'attends l'installation puis je durcis » : après expiration, seule la lecture reste ; le durcissement est confié à l'ouvrier dans le même geste que l'installation.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
