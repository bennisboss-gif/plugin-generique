---
name: niche-research-disambiguator
portee: ouverte
description: "Recherche fiable sur un jeu, app, outil ou œuvre PEU CONNU à fort risque d'homonymie. Identifier le bon objet AVANT de répondre, signaler le doute DÈS [noeud] 1re LIGNE, hiérarchiser les sources selon le fait, dater méta/version, ne JAMAIS inventer, donner les noms dans la LANGUE de l'utilisateur. S'AUTO-DÉCLENCHE sur toute demande de faits (méta, tier-list, prix, sortie, comparatif) sur un objet obscur, récent ou au nom proche d'un autre, MÊME sans mot-clé ; MÉTA-SIGNAUX confirmateurs en cours de route : récence, résultats maigres, fait localisé invérifiable. Nuance JEUX détaillée. DÉCLENCHEURS EXPLICITES : 'check this game', 'tchèque ce jeu', 'vérifie ce jeu', «c'est quel X», «c'est quel jeu», «c'est quelle appli», 'désambiguïse ça', 'disambig this'. Jamais si noyé dans un copier-coller, ni sur un produit grand public sans ambiguïté. Si l'objet n'est pas identifiable de façon fiable, le dire plutôt que combler le vide."
---

# Niche Research Disambiguator

Compétence de discipline pour répondre juste sur les objets peu connus. Son rôle : empêcher l'erreur la plus coûteuse, répondre avec assurance sur le *mauvais* produit parce qu'un homonyme plus célèbre a contaminé la recherche, et empêcher la seconde plus coûteuse : combler un trou d'information par de l'invention plausible.

Elle ne remplace pas le réflexe de recherche web (déjà acquis). Elle encode les **garde-fous précis qu'on néglige** : identifier avant de répondre, signaler le doute d'emblée, hiérarchiser les sources, dater l'info, ne rien inventer.

## Règle souveraine : identité d'abord, doute affiché, jamais d'invention

Avant toute affirmation de fond, l'objet doit être identifié avec une fiabilité raisonnable. Trois interdits absolus :

1. **Ne jamais inventer** un objet, une caractéristique, une attribution, un chiffre. En l'absence d'information fiable, le dire (« je ne trouve pas de source fiable sur ce point ») plutôt que de produire du plausible.
2. **Ne jamais fondre deux objets homonymes** en un seul sans le signaler. Si deux jeux/apps/œuvres portent un nom identique ou très proche, c'est dit explicitement.
3. **Ne jamais présenter un méta/tier/prix comme intemporel.** Ces données périment ; elles sont datées.

Si l'identité reste incertaine après recherche : exposer les candidats plausibles et demander à l'utilisateur de trancher, plutôt que de parier.

## Méta-signaux de déclenchement (escalateurs)

Certains signaux n'apparaissent qu'*en cours de recherche*, ils confirment que cette discipline s'applique et doivent **escalader la posture**, même si rien ne l'avait déclenchée au départ :

- **(a)** On réalise en route que l'objet est **récent ou de niche** (sortie récente, faible empreinte web).
- **(b)** Les résultats sont **maigres, contradictoires ou de faible qualité**.
- **(c)** Un **fait localisé basique** (ex. le nom traduit d'une unité) reste **invérifiable** alors que la localisation existe pourtant.

Ces signaux n'autorisent jamais à combler le vide : ils imposent le doute affiché dès la première ligne et le renvoi à la source faisant autorité (le produit lui-même). Le réflexe à graver : *si je galère à vérifier un fait simple, c'est le signal que niche s'applique, pas une invitation à deviner.*

## Langue des noms propres

Une fois l'objet identifié, donner ses noms (unités, objets, versions, lieux) dans la **LANGUE où l'utilisateur s'adresse à Claude / utilise le produit**, pas dans celle des sources. Sources dans une autre langue → faire le pont : nom dans la langue de l'utilisateur, nom-source entre parenthèses uniquement si utile au recoupement. Si le nom localisé n'est **pas vérifiable** (localisation existante mais non documentée) → le dire franchement et renvoyer à la source faisant autorité, **JAMAIS inventer une traduction**. Prolonge directement la règle souveraine « ne pas combler le vide ».

## Ancres de pertinence (ce qui compte) + non-faire (les impasses connues)

**Ce qui compte :**
- L'**identité exacte** de l'objet : éditeur/développeur, plateforme, date de sortie/version, genre, identifiant de store ou d'éditeur quand il existe.
- La **fiabilité de chaque source**, pas seulement son existence.
- La **fraîcheur** de l'information (un méta de jeu service change à chaque patch).

**Non-faire (gravés à partir d'erreurs réelles) :**
- Répondre sur la foi du premier résultat sans vérifier qu'il s'agit du bon objet. *(Cas réel : une recherche « Draft Showdown » ramène en parasite des « draft strategies » de Mobile Legends et de Clash Royale, produits sans aucun rapport.)*
- Traiter **un guide communautaire mono-auteur** comme une vérité établie. C'est une source utile, mais à pondérer et à annoncer comme telle.
- Donner une tier-list / un classement sans préciser sa **date** et sa **dépendance au patch / à l'arène / au niveau**.
- Lisser un désaccord entre sources au lieu de l'exposer.
- Combler une lacune par déduction « logique » présentée comme un fait.
- **Subir les méta-signaux sans les nommer** : faire tout le travail de niche (vérifier, dater, refuser d'inventer) sans reconnaître que c'est elle qui s'applique. *(Cas réel 06/2026 : jeu mobile récent identifié en cours de route, nom FR d'une unité introuvable, discipline appliquée mais compétence jamais nommée.)*

## Étape de divergence obligatoire (la largeur garantie par construction)

Avant de converger vers une réponse, toujours passer en revue ces axes, c'est ce qui empêche le tunnel vers le mauvais objet :

1. **Axe homonymie.** Lister les produits au nom identique ou proche qui pourraient être confondus. S'il existe un doute réel, l'annoncer **en première ligne** de la réponse, avant tout le reste.
2. **Axe identification.** Croiser au moins deux marqueurs d'identité (éditeur, plateforme, date, genre, ID) pour verrouiller le bon objet.
3. **Axe typologie des sources.** Distinguer : source officielle (store, site éditeur) / wiki ou base établie / consensus communautaire multi-voix (Reddit, Discord) / guide mono-auteur. Pondérer en conséquence.
4. **Axe fraîcheur.** Déterminer à quelle date / version / saison l'information se rapporte, et si elle est susceptible d'avoir changé depuis.

## Workflow

1. **Identifier avant de répondre.** Rechercher d'abord l'identité de l'objet, pas directement la réponse de fond. Verrouiller éditeur + plateforme + date/version (+ ID de store si disponible).
2. **Diverger (étape ci-dessus).** Énumérer les homonymes plausibles ; si doute réel, le signaler dès la première ligne.
3. **Hiérarchiser les sources.** Privilégier l'officiel pour les faits durs (existence, éditeur, dates, fonctionnalités), le consensus communautaire multi-voix pour le ressenti/méta, le mono-auteur en appoint annoncé. Recouper dès qu'un point compte.
4. **Dater.** Estampiller toute donnée volatile (méta, tier, prix, version) de sa date et de ses conditions de validité.
5. **Répondre avec un en-tête d'identité.** Commencer la réponse par une ligne courte : *objet identifié + niveau de doute + qualité des sources*. Puis le fond, noms dans la langue de l'utilisateur.

## Format de sortie

En-tête systématique (une à trois lignes), puis la réponse :

> **Objet :** [nom], [éditeur], [plateforme], [date/version].
> **Doute d'homonymie :** [aucun / faible / réel, préciser le ou les objets confondables].
> **Sources :** [officiel / communautaire multi-voix / mono-auteur daté, niveau de confiance].

Le fond suit, avec les données volatiles datées. Si l'objet n'a pas pu être identifié de façon fiable : pas de réponse de fond, exposer les candidats et demander à l'utilisateur de choisir.

## Nuances (élargir sans rétrécir)

Le tronc ci-dessus s'applique à **tout objet de niche** à risque d'homonymie. On sélectionne la nuance la plus pertinente sans amputer les autres.

### Nuance JEUX (la plus pertinente pour cet usage)
- Marqueurs d'identité prioritaires : développeur/éditeur, plateforme (iOS/Android/PC/console), date de sortie, ID App Store / package Google Play, genre précis (auto-battler, gacha, roguelike…).
- Pièges fréquents : titres génériques réutilisés (« Showdown », « Clash », « Legends »…) ; confusion entre un jeu et un *mode de draft* d'un autre jeu ; clones et reskins.
- Données volatiles à toujours dater : tier-list, méta, équilibrage (patch), événements/saisons, prix des passes.
- Noms d'unités/objets : les donner dans la langue du client de l'utilisateur (souvent traduits in-game même quand la fiche store garde l'anglais) ; ne jamais inventer une traduction non vérifiée.
- Sources : store officiel pour les faits durs ; Reddit/Discord/wikis dédiés pour le méta ; un guide mono-auteur est utile mais annoncé comme tel.

### Autres nuances (même tronc)
- **Apps / outils :** identité par éditeur + plateforme + n° de version ; volatil = prix, fonctionnalités, disponibilité régionale.
- **Œuvres (films, livres, musique obscurs) :** identité par auteur/réalisateur + année + pays/éditeur ; piège = remakes, traductions, titres réemployés.

## Consolidation

Si un échange révèle un nouveau type de piège d'homonymie ou une règle de pondération de source qui se généralise, proposer (via skill-check) de la graver ici [SUPERSÉDÉ le 07/12/2026 pour « proposer (via skill-check) de la graver ici » : ne plus proposer la gravure ni attendre un go ; règle en vigueur : la graver ici soi-même, via skill-check, le travail sur les compétences, leçons et skill-checks étant sous procuration pleine ; source : CLAUDE.md du dépôt, l. 44, PROCURATION, « ÉLARGISSEMENT 2026-07-22 », ordre du 22/07/2026, et lessons/2026-07-22-procuration-elargie-chef-absolu.md], uniquement si le gain est net et réutilisable, jamais pour un cas isolé.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)
- **Déclencheurs oraux.** « check this game » arrive en « tchèque ce jeu », « chèque ce jeu », « tchèque this game » ; « disambig this » en « désambig », « désambiguïse ça » ; « c'est quel X » passe tel quel.
- **Le nom de l'objet est lui aussi déformé.** Un titre anglais prononcé à la française se transcrit mal : l'orthographe reçue est un INDICE, jamais une identité. Chercher les graphies plausibles avant de conclure à l'absence d'objet, et dire laquelle on a retenue.
- **Sortie parlée.** L'en-tête Objet / Doute d'homonymie / Sources se dit en UNE phrase, doute en premier comme à l'écrit (« attention, deux jeux portent ce nom ; je parle de celui de tel éditeur, sorti en telle année, sources communautaires, confiance moyenne »). Tier-list, tableau comparatif et liens ne se lisent pas : ils partent côté machine, et la voix dit où.
- **Pas d'autorisation.** Chercher, recouper, dater se fait sans « je cherche ? ». Seule question admise, déjà prévue : des homonymes indiscernables, nommés à l'oral (deux ou trois au plus) pour que l'utilisateur choisisse.
- **Travail de fond.** Une recherche courte reste dans la voix (ce sont des outils de lecture). Un comparatif lourd multi-sources part à un ouvrier côté machine (`spawn-cli-autonome`) qui livre le fichier daté.
- **Attente.** Les recherches survivent à l'expiration de l'outil d'attente (lecture) ; tout fichier à écrire doit partir avant, ou par l'ouvrier.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
