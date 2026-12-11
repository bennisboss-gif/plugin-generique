# web-artifacts : historique

Lignes retirées ou réécrites du corps `skills/web-artifacts/SKILL.md`, gardées mot pour mot pour le retour arrière. La règle en vigueur reste dans le corps ; ouvrir ce fichier seulement pour retrouver une forme antérieure. Lignes d'origine : `git show 87eab278b:skills/web-artifacts/SKILL.md`.

## Contrôle du rendu réel jugé à l'œil (07/12/2026, corrections du lot 5)

Constat A de l'audit du lot 5 (`handoffs/audit-ecosysteme-competences/annexes/constats-lecture-lot5-2026-12-07.md`, section 3.7) : les points 2 et 3 de la section « QA de RENDU RÉEL » faisaient regarder les captures et juger le contraste à l'œil, contre `verrou-de-finition` (« Mesurer, jamais juger à l'œil » ; contraste en ratio WCAG au pire point) et contre ce corps lui-même (« On MESURE, on ne juge pas a l'oeil », section « QA OBLIGATOIRE »). Le point 2 garde son texte avec un jeton SUPERSÉDÉ ; le point 3 est remis sur une ligne et reçoit le jeton qui dit la règle en vigueur. Lignes d'origine :

```text
2. **rastériser le rendu réel** en navigateur sans tête, à la largeur ORDINATEUR et à la
   largeur MOBILE, et regarder les deux images.
3. contrôler sur l'image ce qu'aucun code HTTP ne dit : le sujet est-il visible, quelque chose
   le recouvre-t-il, le contraste tient-il.
```

## Statut périmé, renvois morts et manques (07/12/2026, corrections du lot 5)

Constat C : « ce poste » sans nœud ; mesuré sur [noeud] le 07/12/2026 (module Playwright 1.62.0 présent, navigateur sans tête absent). Ligne d'origine, accentuée depuis par diacritiques seuls et complétée d'un jeton CORRIGÉ et du renvoi au Brave de [noeud] (constat F) :

```text
**Verification de rendu vivante (sans Playwright).** Playwright n'est pas installe sur ce poste (fail-soft). Pour une preuve de rendu reelle : servir le dossier en HTTP local (`py -3 -m http.server <port> --bind 127.0.0.1`) puis ouvrir l'URL `http://127.0.0.1:<port>/...` dans le navigateur (le controle navigateur du harnais refuse `file://` mais accepte `http://`), lire le DOM rendu et tester une interaction. C'est ainsi que le test de cette greffe a ete valide en vivant (cf section Test).
```

Constat D : `design.css` canonique, aucun fichier de ce nom versionné. Ligne d'origine, accentuée depuis et complétée d'un jeton CORRIGÉ ; même précision portée dans la liste Composition :

```text
`assets/maison-tokens.css` est le **pont web** de l'identite « Lignee des competences » : memes constantes que le `design.css` canonique et que son pont Office `delivered/fabrique-de-document/office/palette.py` (fer sombre `#13181C` + teal `#23A594`, palette de **statut a 5 etats** harmonisee teal, polices **Manrope / Spectral / IBM Plex Mono** avec repli systeme). Le theme `maison` de la fabrique reprend exactement ces hex (verifiables par diff avec `palette.py`). **Principe souverain de fabrique-de-document respecte** : si le `design.css` canonique change, on met a jour `maison-tokens.css` + l'entree `maison` de `themes.json` en un seul endroit.
- **fabrique-de-document** garde les **documents** (PDF weasyprint, Office natifs) et porte l'**identite maison canonique** (`design.css`, `palette.py`). Ce skill REFERENCE cette identite (ne l'edite pas) et la transcrit pour le web. Frontiere : doc a consommer/imprimer/editer -> fabrique-de-document ; artefact **interactif** dans un navigateur -> ici.
```

Constat D : renvoi vers une leçon au nom accentué ; le fichier réel s'appelle `...-se-rasterise.md`. Ligne d'origine :

```text
Leçons : `lessons/2026-08-08-un-200-n-est-pas-un-regard-une-surface-web-se-rastérise.md`,
```

Constat F : test du 27/06/2026 « dans Chrome », sans nommer le nœud ; complété du renvoi au Brave de [noeud]. Ligne d'origine :

```text
**Ouvert et rendu en vivant** dans Chrome (via HTTP local) : le dashboard vanilla a monte instantanement (titre, 4 KPIs, 5 filtres, table de 5 chantiers avec statuts et avancement), et un **clic sur le filtre « En cours » a re-rendu la table aux 2 lignes correspondantes** -> le JS d'evenement est live, l'artefact est interactif, pas une page statique. Le moteur vanilla s'ouvre aussi d'un simple double-clic (zero CDN).
```

Constat F : la marque [societe] ou [societe] se demandait sans renvoi à `[competence-privee]` ni à `canon-du-passe` ; renvoi ajouté en fin de ligne. Ligne d'origine :

```text
- **Zéro autorisation** : moteur vanilla par défaut, thème maison, scaffolder et QA ne se demandent pas ; seul le fond (quelles données, quelle marque [societe] ou [societe]) se demande, et seulement s'il est vraiment inconnu.
```

## Formes alignées (07/12/2026, corrections du lot 5)

Constat B : `python3` seul contre `py -3` ailleurs au corps ; aligné sur la chaîne d'`ui-ux-pro-max` (section « Running the search tool »). Ligne d'origine :

```text
python3 "$UUPM/scripts/search.py" "<produit> <secteur>" --design-system -p "<Projet>"
```

Constat E : section des déclencheurs sans accents, « `genere un theme` » contre le déclencheur 'génère un thème' de la description ; accentuée par diacritiques seuls. Lignes d'origine :

```text
## Declencheurs
Auto : des qu'on produit un dashboard, une mini-app web, une landing, un theme ou une palette web livrable. Explicites : « fais un artefact web », « un dashboard web », « une mini-app », « genere un theme », « web artifact ». Jamais si noye dans un copier-coller.
```

## Relecture adverse du lot 5 (07/12/2026, corrections du lot 5)

Constats de la relecture adverse : (1) « aucune sonde de contraste WCAG n'existe au dépôt » précisé en « sur le RASTÈRE » (`skills/[competence-privee]/engine/qa_abg.py` calcule le ratio sur deux couleurs déclarées) ; (2) deux lignes réécrites dans ce lot sans jeton (nom de leçon corrigé, `python3` aligné sur `python`) reçoivent un jeton CORRIGÉ ; leurs formes de `87eab278b` sont plus haut (sections « Statut périmé, renvois morts et manques » et « Formes alignées »). Formes d'avant (HEAD du worktree) :

```text
3. contrôler sur l'image ce qu'aucun code HTTP ne dit : le sujet est-il visible, quelque chose le recouvre-t-il, le contraste tient-il. [SUPERSÉDÉ le 07/12/2026 pour « contrôler sur l'image » au seul regard : ne plus juger à l'œil ce qui se mesure ; règle en vigueur : ce qui se mesure se MESURE d'abord sur les captures rastérisées, et le regard ne vient qu'après la mesure, seul juge de ce qu'aucune mesure ne dit (le sujet se lit-il) ; le contraste est un ratio WCAG AA (4.5:1 pour le texte courant, 3:1 pour le grand texte) calculé sur la luminance relative des pixels RÉELS du glyphe et du fond derrière lui, au PIRE point de la zone de texte, jamais sur la valeur CSS supposée (`verrou-de-finition`, sections « Mesurer, jamais juger à l'œil » et « Contraste (WCAG AA, mesuré jamais jugé) ») ; aucune sonde de contraste WCAG n'existe au dépôt (`verrou-de-finition`, même section, 07/12/2026) : la formule est codée dans `skills/[competence-privee]/engine/qa_abg.py`, fonctions `lum` et `contraste`, que l'[competence-privee] applique à ses deux couleurs déclarées (`skills/[competence-privee]/engine/entites.py`, `FOND` et `NOM`) et non au rastère ; ici on l'applique aux pixels échantillonnés sur la capture ; principe de ce corps, section « QA OBLIGATOIRE » ; forme d'avant dans `historique.md`]
Leçons : `lessons/2026-08-08-un-200-n-est-pas-un-regard-une-surface-web-se-rasterise.md`,
python "$UUPM/scripts/search.py" "<produit> <secteur>" --design-system -p "<Projet>"   # interpréteur absent : python3, puis py -3 (ui-ux-pro-max, section « Running the search tool »)
```

Constat E (section 3.7), reste laissé : la prose et les listes des sections « Note de fondation » à « Test livré » (au corps du 07/12/2026, l. 19 à 96, hors l. 39-55, 70 et 89 déjà accentuées) et trois puces de « Composition » (l. 102-104) restent sans accents. Raison : une passe d'accents complète du corps dépasse ce lot (consigne commune, classe E : accentuer au moins les lignes touchées et dire ce qui reste) ; ces lignes n'ont pas été touchées, `engine/accents_gate.py` ne lit que les lignes ajoutées, elles ne le font donc pas rougir. À reprendre par une passe dédiée, diacritiques seuls, preuve NFD.

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```

## Passe d'accents (08/12/2026, ouvrier signaux-canon-vocal)

Restitution des accents seule (aucun mot changé, ajouté ni retiré ; preuve : texte sans diacritiques identique ligne à ligne). 31 lignes réécrites (20, 23, 25, 29, 31, 32, 34, 37, 57, 58, 59, 60, 62, 64, 65, 67, 69, 73, 79, 80, 82, 84, 85, 87, 91, 93, 94, 95, 96, 102, 103) ; forme d'origine ci-dessous, mot pour mot, une ligne d'origine par ligne, dans l'ordre.

```text
Greffe B6 (ordre 2026-06-27 : « go, on aura prochainement besoin »). Capacite de produire des **artefacts web interactifs** livrables : tableaux de bord, mini-applications, landings, et **themes/palettes generes de zero**. Reprend la mecanique de trois skills Anthropic (web-artifacts-builder, theme-factory, canvas-design) et l'implemente sous **notre** standard, branchee sur l'existant sans le casser. Ne fabrique pas le contenu metier ; elle impose la **forme**, le **pipeline** et la **garde de qualite**.
Un artefact qu'on livre tient dans **UN seul fichier `.html`**, ouvrable d'un **double-clic**, sans serveur, sans build, sans dossier d'assets a cote. Le theme est **inline** (variables CSS `:root`), aucun import relatif. C'est ce qui le rend portable : mail, claude.ai, navigateur nu, cle USB.
**Lecon gravee au test (2026-06-27).** Le premier jet copiait web-artifacts-builder a la lettre : React + Tailwind + Babel via 3 CDN, JSX transpile **dans le navigateur**. C'est lourd (Babel standalone = 2.4 Mo) et **fragile** : exige le reseau a l'ouverture, peut geler le rendu, casse hors ligne ou si un antivirus bloque les CDN. Un **livrable** ne doit pas en dependre. D'ou les **deux moteurs** ci-dessous, le robuste par defaut.
| Moteur | Dependances | Ouvrable hors ligne ? | Quand |
| **`vanilla`** (DEFAUT) | **zero** (JS pur, DOM a la main) | **OUI** | livraison robuste : dashboard/mini-app/landing a envoyer, ouvrir partout |
| `react` (option) | React + ReactDOM + Babel (3 CDN) | non (reseau requis) | embed riche style claude.ai, quand l'environnement a le reseau et qu'on veut l'ecosysteme React |
Le moteur `vanilla` est le defaut **non par pauvrete mais par robustesse** : meme structure, meme theme, meme identite maison, mais il s'ouvre **toujours**. Le moteur `react` reste disponible pour l'embed claude.ai (terrain natif de web-artifacts-builder).
`scripts/build_artifact.py` (Python `py -3`) genere un squelette **fonctionnel tel quel**, peuplable ensuite par Claude.
- `--kind` : `dashboard` (KPIs + table filtrable + statuts), `miniapp` (liste de taches live : ajout/coche/suppression), `landing` (hero + features).
- `--theme` : un des 10 presets (voir Fabrique de themes) ; defaut `maison`.
- `--engine` : `vanilla` (defaut) ou `react`.
- `--list-themes` : liste les themes disponibles.
Le scaffolder garantit la **forme** (autonomie, theme inline, identite maison, QA-ready). Le **contenu metier** (vraies donnees, vraie logique) reste a la charge de Claude qui edite le corps ensuite. C'est l'equivalent web du « render.py maison » de fabrique-de-document : un script de rendu plutot que du HTML ecrit a la main.
## Fabrique de themes (mecanique theme-factory)
`themes/themes.json` porte **10 themes presets** professionnels (palette coherente + paire de polices, mode clair ou sombre). Un theme s'applique a **n'importe quel** artefact : le scaffolder l'injecte en variables CSS `:root`. Themes livres : **maison** (Lignee, defaut, reference d'identite), ardoise, minuit, papier, neon, foret, corail, indigo, ambre, monochrome.
**Genere de zero.** Un theme neuf = ajouter une entree au schema de `themes.json` (`bg/surface/surface2/text/textDim/accent/accent2/border` + 5 statuts + 3 polices avec repli systeme), ou composer une palette a la volee pour une marque donnee. Pour une marque [societe], la palette et la voix viennent de `[competence-privee]` ; ce skill ne porte que la **mecanique** d'application.
## Identite maison (on ne forke pas l'esthetique)
`scripts/qa_artifact.py` est l'**equivalent web de la QA rastérisation** de fabrique-de-document (section 6) : aucun artefact ne sort sans cette passe. Un PDF se prouve par rastérisation ; un artefact web se prouve par **OUVRABILITE + AUTONOMIE**. On **MESURE, on ne juge pas a l'oeil** (esprit verrou-de-coherence).
Controles (echec **bruyant**, nomme le defaut, code de sortie 1) :
1. **Autonomie** : un seul fichier, aucun import LOCAL (relatif / `file://`). Distingue moteur vanilla (zero CDN, hors ligne) vs react (CDN, reseau requis).
3. **Theme applique** : bloc `:root` avec au moins `--bg` / `--accent` / `--text`.
5. **Encodage** : meta utf-8, aucun caractere de remplacement (U+FFFD).
6. **Rendu (best-effort)** : si Playwright est installe, ouvre l'artefact headless, attend le montage, verifie que `#root` est peuple et zero erreur console, capture optionnelle. **Absent = signale, pas bloquant** (fail-soft : la preuve structurelle tient).
La QA est un **vrai gate** : testee en negatif (un artefact a import local + sans theme + sans JS echoue avec ses trois defauts nommes et un code de sortie 1), pas un tampon.
## Test livre (preuve d'ouvrabilite reelle)
- `artefact-test-dashboard.html` (vanilla, theme maison),
- `artefact-test-miniapp.html` (vanilla, theme minuit),
- `artefact-test-landing.html` (vanilla, theme corail),
- `artefact-test-dashboard-react.html` (react, theme ambre).
- **verrou-de-coherence** garde la coherence **MESUREE** d'un livrable multi-parties (volumes, decks). Ce skill REFERENCE son principe « mesurer jamais juger » (l'applique a la QA web) mais ne l'edite pas. Pour un ensemble d'artefacts qui doivent matcher une reference validee, le verrou s'applique.
- **[competence-privee]** garde les marques de luxe [societe] (palette, voix). Un artefact web a marque [societe] pipe sa palette de la, ce skill ne porte que la mecanique web.
```
