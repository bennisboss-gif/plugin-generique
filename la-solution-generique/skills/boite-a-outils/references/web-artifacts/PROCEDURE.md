---
name: web-artifacts
portee: ouverte
description: >-
  Fabrique d'artefacts WEB interactifs autonomes (dashboard, mini-application livrable, landing, thème/palette
  généré de zéro). Reprend web-artifacts-builder + theme-factory
  (palette/polices, 10 presets) + l'esprit canvas-design. PRINCIPE SOUVERAIN : un artefact livrable est AUTONOME
  = UN seul fichier .html ouvrable d'un double-clic ; moteur VANILLA par défaut (zéro dépendance, HORS LIGNE),
  moteur REACT en option (CDN, style claude.ai). QA OBLIGATOIRE par MESURE avant livraison (autonomie,
  structure, thème, interactif, encodage, rendu) : aucun artefact ne sort sans la passe. S'AUTO-DÉCLENCHE dès
  qu'on produit un dashboard, une mini-app web, une landing, un thème ou une palette web livrable. DÉCLENCHEURS
  EXPLICITES : 'fais un artefact web', 'un dashboard web', 'une mini-app', 'génère un thème', 'web artifact' (oral 'ouèbe artefact').
  COMPOSE : fabrique-de-document garde les docs PDF/Office ; verrou-de-coherence garde la cohérence
  multi-parties ; theme-factory = palettes web.
---

# Fabrique d'artefacts web

> **Frontière (22/12/2026).** Un site public de plusieurs pages, une refonte d'allure ou un choix de langue : `[competence-privee]`, qui porte les composants déjà faits et le contrôle avant de montrer. Ici : un seul fichier à ouvrir.

## Note de fondation
Greffe B6 (ordre 2026-06-27 : « go, on aura prochainement besoin »). Capacité de produire des **artefacts web interactifs** livrables : tableaux de bord, mini-applications, landings, et **thèmes/palettes générés de zéro**. Reprend la mécanique de trois skills Anthropic (web-artifacts-builder, theme-factory, canvas-design) et l'implémente sous **notre** standard, branchée sur l'existant sans le casser. Ne fabrique pas le contenu métier ; elle impose la **forme**, le **pipeline** et la **garde de qualité**.

## Principe souverain : un artefact livrable est AUTONOME
Un artefact qu'on livre tient dans **UN seul fichier `.html`**, ouvrable d'un **double-clic**, sans serveur, sans build, sans dossier d'assets à côté. Le thème est **inline** (variables CSS `:root`), aucun import relatif. C'est ce qui le rend portable : mail, claude.ai, navigateur nu, clé USB.

**Leçon gravée au test (2026-06-27).** Le premier jet copiait web-artifacts-builder à la lettre : React + Tailwind + Babel via 3 CDN, JSX transpilé **dans le navigateur**. C'est lourd (Babel standalone = 2.4 Mo) et **fragile** : exige le réseau à l'ouverture, peut geler le rendu, casse hors ligne ou si un antivirus bloque les CDN. Un **livrable** ne doit pas en dépendre. D'où les **deux moteurs** ci-dessous, le robuste par défaut.

## Les deux moteurs (le choix de robustesse)

| Moteur | Dépendances | Ouvrable hors ligne ? | Quand |
|---|---|---|---|
| **`vanilla`** (DÉFAUT) | **zéro** (JS pur, DOM à la main) | **OUI** | livraison robuste : dashboard/mini-app/landing à envoyer, ouvrir partout |
| `react` (option) | React + ReactDOM + Babel (3 CDN) | non (réseau requis) | embed riche style claude.ai, quand l'environnement a le réseau et qu'on veut l'écosystème React |

Le moteur `vanilla` est le défaut **non par pauvreté mais par robustesse** : même structure, même thème, même identité maison, mais il s'ouvre **toujours**. Le moteur `react` reste disponible pour l'embed claude.ai (terrain natif de web-artifacts-builder).

## Le pipeline (scaffolder)
`scripts/build_artifact.py` (Python `py -3`) génère un squelette **fonctionnel tel quel**, peuplable ensuite par Claude.

### Chemin des scripts, par surface (à poser avant toute commande)

Les commandes ci-dessous partent de la racine du dépôt (`delivered/web-artifacts/`, miroir régénéré du canon `skills/web-artifacts/`). Hors dépôt, le dossier de la compétence se lit ainsi (même modèle que la table d'`ui-ux-pro-max`, section « Chemin du moteur, par surface ») :

| Surface | Dossier de la compétence (il porte `scripts/build_artifact.py` et `scripts/qa_artifact.py`) |
|---|---|
| Claude Chat Claude.ai | le PREMIER montage présent : `/mnt/skills/plugins/la-solution-chat:web-artifacts` (convention de montage d'`ui-ux-pro-max`, non sondée depuis [noeud]), puis `~/.claude/plugins/synced/<id>/la-solution-chat/skills/web-artifacts` (application à harnais agent ; sondé sur [noeud] le 07/12/2026, les deux scripts présents) |
| Claude Code, plugin la-solution-claude-code | `${CLAUDE_PLUGIN_ROOT}/skills/web-artifacts` (sondé sur [noeud] le 07/12/2026 dans `~/.claude/plugins/cache/la-solution/la-solution-claude-code/<version>/skills/web-artifacts/scripts`) |
| Nœud, depuis le canon | `[racine-locale]` (sondé sur [noeud] le 07/12/2026) |

Interpréteur : les commandes ci-dessous écrivent `py -3` (lanceur Python de Windows, nœuds) ; ailleurs vaut la chaîne d'`ui-ux-pro-max` (section « Running the search tool ») : `python`, puis `python3`, puis `py -3`. Mesuré sur [noeud] le 07/12/2026 : `py -3`, `python` et `python3` répondent tous trois (Python 3.14).

```bash
py -3 delivered/web-artifacts/scripts/build_artifact.py \
   --kind dashboard --theme maison --engine vanilla \
   --title "Mon tableau de bord" --out chemin/artefact.html
```

- `--kind` : `dashboard` (KPIs + table filtrable + statuts), `miniapp` (liste de tâches live : ajout/coche/suppression), `landing` (hero + features).
- `--theme` : un des 10 presets (voir Fabrique de thèmes) ; défaut `maison`.
- `--engine` : `vanilla` (défaut) ou `react`.
- `--list-themes` : liste les thèmes disponibles.

Le scaffolder garantit la **forme** (autonomie, thème inline, identité maison, QA-ready). Le **contenu métier** (vraies données, vraie logique) reste à la charge de Claude qui édite le corps ensuite. C'est l'équivalent web du « render.py maison » de fabrique-de-document : un script de rendu plutôt que du HTML écrit à la main.

## Fabrique de thèmes (mécanique theme-factory)
`themes/themes.json` porte **10 thèmes presets** professionnels (palette cohérente + paire de polices, mode clair ou sombre). Un thème s'applique à **n'importe quel** artefact : le scaffolder l'injecte en variables CSS `:root`. Thèmes livrés : **maison** (Lignée, défaut, référence d'identité), ardoise, minuit, papier, neon, foret, corail, indigo, ambre, monochrome.

**Généré de zéro.** Un thème neuf = ajouter une entrée au schéma de `themes.json` (`bg/surface/surface2/text/textDim/accent/accent2/border` + 5 statuts + 3 polices avec repli système), ou composer une palette à la volée pour une marque donnée. Pour une marque [societe], la palette et la voix viennent de `[competence-privee]` ; ce skill ne porte que la **mécanique** d'application.

## Identité maison (on ne forke pas l'esthétique)
`assets/maison-tokens.css` est le **pont web** de l'identité « Lignée des compétences » : mêmes constantes que le `design.css` canonique et que son pont Office `delivered/fabrique-de-document/office/palette.py` (fer sombre `#13181C` + teal `#23A594`, palette de **statut à 5 états** harmonisée teal, polices **Manrope / Spectral / IBM Plex Mono** avec repli système). Le thème `maison` de la fabrique reprend exactement ces hex (vérifiables par diff avec `palette.py`). **Principe souverain de fabrique-de-document respecté** : si le `design.css` canonique change, on met à jour `maison-tokens.css` + l'entrée `maison` de `themes.json` en un seul endroit. [CORRIGÉ le 07/12/2026 : aucun `design.css` n'est versionné au dépôt (`git ls-files | grep -i design.css` vide le 07/12/2026) ; `fabrique-de-document`, section 1 « Ancrage visuel », le situe dans la base persistée de la Lignée, pointée par la note mémoire de persistance Lignée, non vérifiée ici ; le pont vérifiable au dépôt est `skills/fabrique-de-document/office/palette.py` ; forme d'avant dans `historique.md`]

## QA OBLIGATOIRE (la garde, par mesure)
`scripts/qa_artifact.py` est l'**équivalent web de la QA rastérisation** de fabrique-de-document (section 6) : aucun artefact ne sort sans cette passe. Un PDF se prouve par rastérisation ; un artefact web se prouve par **OUVRABILITÉ + AUTONOMIE**. On **MESURE, on ne juge pas à l'oeil** (esprit verrou-de-coherence).

```bash
py -3 delivered/web-artifacts/scripts/qa_artifact.py chemin/artefact.html [--shot capture.png]
```

Contrôles (échec **bruyant**, nomme le défaut, code de sortie 1) :
1. **Autonomie** : un seul fichier, aucun import LOCAL (relatif / `file://`). Distingue moteur vanilla (zéro CDN, hors ligne) vs react (CDN, réseau requis).
2. **Structure** : doctype + html/head/body + `#root`.
3. **Thème appliqué** : bloc `:root` avec au moins `--bg` / `--accent` / `--text`.
4. **Interactif** : un script qui peuple `#root` (vanilla ou React).
5. **Encodage** : meta utf-8, aucun caractère de remplacement (U+FFFD).
6. **Rendu (best-effort)** : si Playwright est installé, ouvre l'artefact headless, attend le montage, vérifie que `#root` est peuplé et zéro erreur console, capture optionnelle. **Absent = signale, pas bloquant** (fail-soft : la preuve structurelle tient).
7. **Graphique** : si l'artefact dessine un graphique, aucun trait en pointillés (section « Graphiques : une couleur pleine par série »).

La QA est un **vrai gate** : testée en négatif (un artefact à import local + sans thème + sans JS échoue avec ses trois défauts nommés et un code de sortie 1), pas un tampon.

**Vérification de rendu vivante (sans Playwright).** Playwright n'est pas installé sur ce poste (fail-soft). [CORRIGÉ le 07/12/2026 : « ce poste » n'était pas nommé ; mesuré sur [noeud] ([noeud]) le 07/12/2026 vers 18 h : `python -c "import playwright"` réussit (Playwright 1.62.0, Python 3.14), mais le navigateur sans tête que cette version attend n'y est pas téléchargé, et le contrôle 6 de `qa_artifact.py` rend une NOTE non bloquante, « Rendu : echec du harnais headless (BrowserType.launch: Executable doesn't exist ...) » ; sur [noeud] le module s'importe aussi (lecteur 3 de l'audit du lot 5) ; l'état d'un nœud se lit en relançant `qa_artifact.py`, dont le contrôle 6 dit lui-même si le rendu sans tête a tourné ; forme d'avant dans `historique.md`] Pour une preuve de rendu réelle : servir le dossier en HTTP local (`py -3 -m http.server <port> --bind 127.0.0.1`) puis ouvrir l'URL `http://127.0.0.1:<port>/...` dans le navigateur (le contrôle navigateur du harnais refuse `file://` mais accepte `http://`), lire le DOM rendu et tester une interaction. C'est ainsi que le test de cette greffe a été validé en vivant (cf section Test). Le navigateur à piloter est le Brave de [noeud] (ordre du 06/12/2026 ; `lessons/2026-12-07-le-navigateur-a-piloter-est-celui-de-ls.md` ; `skills/[competence-privee]/SKILL.md`, section « Chrome = Brave », paragraphe « Le navigateur à piloter est celui de [noeud] ») : le serveur HTTP local tourne alors sur [noeud], sinon `127.0.0.1` ne pointe pas sur lui.

## Test livré (preuve d'ouvrabilité réelle)
`work/greffe-web/` contient quatre artefacts de test, tous **QA-conformes** :
- `artefact-test-dashboard.html` (vanilla, thème maison),
- `artefact-test-miniapp.html` (vanilla, thème minuit),
- `artefact-test-landing.html` (vanilla, thème corail),
- `artefact-test-dashboard-react.html` (react, thème ambre).

**Ouvert et rendu en vivant** dans Chrome (via HTTP local) : le dashboard vanilla a monté instantanément (titre, 4 KPIs, 5 filtres, table de 5 chantiers avec statuts et avancement), et un **clic sur le filtre « En cours » a re-rendu la table aux 2 lignes correspondantes** -> le JS d'événement est live, l'artefact est interactif, pas une page statique. Le moteur vanilla s'ouvre aussi d'un simple double-clic (zéro CDN). (Test de la greffe, 27/06/2026. Chrome = Brave sur la flotte, et une vérification vivante se fait aujourd'hui dans le Brave de [noeud] : `skills/[competence-privee]/SKILL.md`, section « Chrome = Brave », et `lessons/2026-12-07-le-navigateur-a-piloter-est-celui-de-ls.md`.)

## Graphiques : une couleur pleine par série, jamais de pointillés (ordre du 13/12/2026)

Règle pour tout graphique qu'on dessine (radar, hexagone, courbes, barres), ici et dans toute compétence qui en fabrique :
- chaque série prend SA couleur, distincte des autres et en trait PLEIN ; un seuil, une cible ou un ancien jalon tracés sur le graphique sont des séries comme les autres : leur propre couleur, trait plein ;
- jamais une série en couleur et les autres en gris ou en pointillés : c'est exactement ce que l'humain refuse (13/12/2026 02:48, sur l'hexagone de la V1 : « utilise des couleurs différentes, pas une de couleur, et les deux autres en pointillés ça fou la rage je te l'ai déjà dis ») ;
- la légende reprend les MÊMES couleurs, une pastille par série, dans l'ordre du dessin.
Contrôle mécanique : quand l'artefact dessine un graphique, le contrôle 7 de `scripts/qa_artifact.py` échoue sur les marqueurs de pointillés des bibliothèques courantes (SVG et d3 `stroke-dasharray`, Chart.js `borderDash`, canvas `setLineDash`, ECharts `type: 'dashed'`, Highcharts `dashStyle`, Plotly `dash: 'dot'`, Vega `strokeDash`, matplotlib `linestyle='--'` ou `'r--'`) ; une valeur nulle (`none`, `0`, `solid`) passe ; un pointillé calculé à l'exécution lui échappe ; `--graphique-seul` l'applique à n'importe quel fichier qui dessine (html, js, svg, py). Banc à deux polarités : `scripts/test_series_pleines.py`. La différence des couleurs entre séries reste au regard sur la capture. Leçon : `lessons/2026-12-13-un-graphique-donne-a-chaque-serie-sa-couleur-pleine.md`.

## Composition (compose, ne double pas)
- **fabrique-de-document** garde les **documents** (PDF weasyprint, Office natifs) et porte l'**identité maison canonique** (`design.css`, non versionné au dépôt, voir « Identité maison » ; `palette.py`). Ce skill RÉFÉRENCE cette identité (ne l'édite pas) et la transcrit pour le web. Frontière : doc à consommer/imprimer/éditer -> fabrique-de-document ; artefact **interactif** dans un navigateur -> ici.
- **verrou-de-coherence** garde la cohérence **MESURÉE** d'un livrable multi-parties (volumes, decks). Ce skill RÉFÉRENCE son principe « mesurer jamais juger » (l'applique à la QA web) mais ne l'édite pas. Pour un ensemble d'artefacts qui doivent matcher une référence validée, le verrou s'applique.
- **[competence-privee]** garde les marques de luxe [societe] (palette, voix). Un artefact web à marque [societe] pipe sa palette de là, ce skill ne porte que la mécanique web.
- **canvas-design** (Anthropic) vise l'art statique PNG/PDF ; ici on vise l'**interactif** HTML. Pas de recouvrement.
- **theme-factory** (Anthropic) : sa mécanique (palette + paire de polices, presets) est REPRISE ici, section « Fabrique de thèmes », `themes/themes.json` (note de fondation) ; dans la description, « theme-factory = palettes web » désigne cette mécanique reprise, pas un corps tiers à appeler en plus. [CORRIGÉ le 07/12/2026 : la description la composait sans que cette liste la nomme ; source : note de fondation et section « Fabrique de thèmes » de ce corps]

## Déclencheurs
Auto : dès qu'on produit un dashboard, une mini-app web, une landing, un thème ou une palette web livrable. Explicites : « fais un artefact web », « un dashboard web », « une mini-app », « génère un thème », « web artifact ». Jamais si noyé dans un copier-coller.


## QA de RENDU RÉEL, en plus de la QA par mesure (gravé le 08/08/2026, défaut payé)

La passe QA existante mesure l'autonomie, la structure, le thème, l'interactif et l'encodage.
Elle ne mesure PAS ce que l'œil voit. Défaut payé sur `choixcatalogue` : cinq images en 200,
page en 200, écriture relue conforme, et une page inutilisable parce que les photos étaient
recouvertes par leur propre fond flou.

Ajout au banc, avant toute annonce de mise en ligne :

1. **re-sonder** après déploiement. La première passe ne conclut rien : elle attrape la
   propagation, pas l'état.
2. **rastériser le rendu réel** en navigateur sans tête, à la largeur ORDINATEUR et à la
   largeur MOBILE, et regarder les deux images. [SUPERSÉDÉ le 07/12/2026 pour « regarder les deux images » : ne plus juger les captures au seul regard ; règle en vigueur : point 3, la mesure d'abord, le regard après la mesure]
3. contrôler sur l'image ce qu'aucun code HTTP ne dit : le sujet est-il visible, quelque chose le recouvre-t-il, le contraste tient-il. [SUPERSÉDÉ le 07/12/2026 pour « contrôler sur l'image » au seul regard : ne plus juger à l'œil ce qui se mesure ; règle en vigueur : ce qui se mesure se MESURE d'abord sur les captures rastérisées, et le regard ne vient qu'après la mesure, seul juge de ce qu'aucune mesure ne dit (le sujet se lit-il) ; le contraste est un ratio WCAG AA (4.5:1 pour le texte courant, 3:1 pour le grand texte) calculé sur la luminance relative des pixels RÉELS du glyphe et du fond derrière lui, au PIRE point de la zone de texte, jamais sur la valeur CSS supposée (`verrou-de-finition`, sections « Mesurer, jamais juger à l'œil » et « Contraste (WCAG AA, mesuré jamais jugé) ») ; aucune sonde de contraste WCAG sur le RASTÈRE n'existe au dépôt (`verrou-de-finition`, même section, 07/12/2026) : la formule est codée dans `skills/[competence-privee]/engine/qa_abg.py`, fonctions `lum` et `contraste`, que l'[competence-privee] applique à ses deux couleurs déclarées (`skills/[competence-privee]/engine/entites.py`, `FOND` et `NOM`) et non au rastère ; ici on l'applique aux pixels échantillonnés sur la capture ; principe de ce corps, section « QA OBLIGATOIRE » ; forme d'avant dans `historique.md`]

Règle qui va avec : **l'empilement se tient par des `z-index` explicites, jamais par l'ordre
du DOM.** `element.firstChild` est souvent un nœud de TEXTE, donc `insertBefore(x,
firstChild.nextSibling)` ne pose pas où on croit. Préférer `appendChild` plus un `z-index`.
Leçons : `lessons/2026-08-08-un-200-n-est-pas-un-regard-une-surface-web-se-rasterise.md`, [CORRIGÉ le 07/12/2026 : nom aligné sur le fichier réel, la forme accentuée ne désignait aucun fichier ; source : `git ls-files lessons/` ; forme d'avant dans `historique.md`]
`lessons/2026-08-08-une-propriete-qui-compte-se-declare-elle-ne-se-derive-jamais.md`.

## Base de design interrogeable (greffe du 16/09/2026)

Avant de choisir une palette, un accord de polices ou un style pour un artefact HORS marque [societe], interroger `ui-ux-pro-max`, 1 commande en Python standard :

```bash
UUPM=$(ls -d /mnt/skills/plugins/la-solution-chat:ui-ux-pro-max ~/.claude/plugins/synced/*/la-solution-chat/skills/ui-ux-pro-max ~/.claude/plugins/cache/la-solution/la-solution-claude-code/*/skills/ui-ux-pro-max [racine-locale] 2>/dev/null | head -1)   # premier montage présent (table de ui-ux-pro-max)
python "$UUPM/scripts/search.py" "<produit> <secteur>" --design-system -p "<Projet>"   # interpréteur absent : python3, puis py -3 (ui-ux-pro-max, section « Running the search tool ») ; [CORRIGÉ le 07/12/2026 : `python3` seul aligné sur cette chaîne ; source : `ui-ux-pro-max`, section « Running the search tool » ; forme d'avant dans `historique.md`]
```

La base propose, la QA mesurée de cette compétence décide. Marque [societe] ou [societe] : [competence-privee] prime, la base ne sert qu'aux règles UX (`--domain ux`).

<!-- deplace-de-la-description-2026-09-16 -->
Précision déplacée de la description le 16/09/2026 (elle pesait 1030 octets, 6 au-dessus du plafond de 1024) : cette fabrique travaille au standard maison « Lignée des compétences ».

<!-- greffe-plancher-anti-generique-2026-12-07 -->

## Plancher anti-générique et relecture en contexte neuf (greffe du 07/12/2026)

Ordre du 07/12/2026 : aspirer les compétences de design du short YouTube WRq1p9MUYuU (Henri ExplorIA, 05/12/2026). Sources lues le 07/12/2026 : `Nutlope/hallmark` (MIT) et `pbakaus/impeccable` (Apache-2.0). Rien n'est installé : la méthode est réécrite dans `[competence-privee]`, annexe `references/design.md`. La QA de cette compétence mesure si l'artefact MARCHE ; cette greffe ajoute le contrôle qu'il n'a pas l'air d'un gabarit de machine.

S'applique quand l'artefact est une page ou une interface NEUVE, hors marque [societe] ou [societe] (pour ces marques, [competence-privee] prime et seuls les gestes 2 et 3 restent).

1. Avant de dessiner : jouer les sections 1 (cadrer) et 2 (plancher) de l'annexe. Critère : les 12 lignes du plancher contrôlées une par une sur le rendu, 0 ÉCHEC ouvert à la remise.
2. Après la QA par mesure et le rendu réel : jouer la section 8. La relecture part à un sous-agent qui reçoit les captures et la demande, jamais le récit de la construction ; son premier mot (« livrer » ou « corriger ») se rapporte tel quel. Sans sous-agent : relire à froid et écrire « relecture dans le fil ».
3. Avant la mise en ligne d'une interface interactive : jouer la section 9 (revue d'interface).

Sonde : `grep -n '^## ' references/design.md` dans le dossier de `[competence-privee]`.

<!-- greffe-python-sql-page-claude-ai-2026-12-23 -->
## Python ou SQL dans une page claude.ai (23/12/2026)

claude.ai refuse `fetch` vers un autre site. Une bibliothèque qui va chercher un .wasm, un .zip ou un .json s'y bloque, souvent sans message : Pyodide est resté sur « Je charge Python » plus d'une minute, alors qu'il marchait sur un serveur local.

1. Question fermée avant de choisir : la bibliothèque tient-elle entière dans des fichiers .js ? Non : en prendre une autre.
2. Python : Brython (`brython.min.js` et `brython_stdlib.js`). SQL : sql.js, fichier `sql-wasm-inline.js`. Les deux par `importScripts` depuis `cdn.jsdelivr.net/npm/`, version exacte, dans un Worker fait d'un blob : une boucle sans fin se coupe par `terminate()` sans figer la page.
3. Le chargement porte une limite de temps et un message en clair.
4. Avant de livrer, ouvrir la page sur claude.ai dans le Brave de [noeud] et y lancer un calcul. Un serveur local n'applique pas les règles de claude.ai.

Modèle qui tourne : `[racine-locale]` sur [noeud], bloc « Python et SQL ». Leçon : `lessons/2026-12-23-chat-39-pyodide-se-bloque-sans-rien-dire-dans-une-page-claude-ai.md`.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux** : « fais un artefact web » (« un artefact ouèbe »), « un dashboard web » (« un dache bord », « tableau de bord web »), « une mini-app » (« une mini appli »), « génère un thème », « web artifact » (« ouèbe artefact »).
- **Sortie indicible** : un fichier HTML ne se lit pas à voix haute ; jamais de code, de variables CSS, de hex ni de chemin dit. Le fichier part côté machine (Bureau du nœud par le pont AGIR, lien ouvrable en un clic) et la voix dit en une phrase ce que l'artefact montre et où l'ouvrir. Un artefact affiché dans l'interface se signale, il ne se décrit pas en entier.
- **Zéro autorisation** : moteur vanilla par défaut, thème maison, scaffolder et QA ne se demandent pas ; seul le fond (quelles données, quelle marque [societe] ou [societe]) se demande, et seulement s'il est vraiment inconnu. Avant de demander la marque, la trancher par `[competence-privee]` (geste 1, nommer l'émetteur ; geste 2, confirmer par la table) et, pour une référence passée de cette marque, par `canon-du-passe` ; ne se demande que ce qui reste inconnu après.
- **Travail de fond** : scaffolder, peupler, passer la QA par mesure et le rendu réel rastérisé (largeur ordinateur et mobile) part à un ouvrier côté machine (`spawn-cli-autonome`), qui livre le fichier conforme et notifie.
- **Limite de l'outil d'attente** : jamais « j'attends le rendu puis je corrige » ; l'ouvrier boucle QA et correction lui-même, la voix lit ensuite le verdict.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
