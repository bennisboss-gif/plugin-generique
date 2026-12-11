# fabrique-de-document : historique

Lignes retirées ou réécrites du corps `skills/fabrique-de-document/SKILL.md`, gardées mot pour mot pour le retour arrière. La règle en vigueur reste dans le corps ; ouvrir ce fichier seulement pour retrouver une forme antérieure.

## Finition jugée à l'œil (07/12/2026, corrections du lot 5)

Constat A de l'audit du lot 5 (section 3.8, l. 48 et 75 au commit `d8dc60a`) : « l'inspecter à l'œil » et « inspecté à l'œil », contre `verrou-de-finition`, section « Mesurer, jamais juger à l'œil » (aucune position, taille ou coupure ne se juge à l'œil, on l'extrait par outil ; bloc coupé et titre largué mesurés par `get_text("dict")`). Les deux lignes gardent leur texte et reçoivent un jeton SUPERSÉDÉ. Lignes d'origine (base `87eab278b`) :

```text
Avant toute livraison : **rastériser chaque page** (pymupdf, scale 2.0) et l'inspecter à l'œil. Les scans automatiques ratent structurellement les débordements de mise en page, les orphelins, et les chaînes `content:` du CSS. Contrôler page par page, en particulier : aucun **titre orphelin** (un titre de section ou son intro lâché en bas de page, séparé du corps qui le suit), aucune ligne seule larguée, aucun bloc coupé en deux, accents et caractères spéciaux rendus, zéro tiret cadratin. Corriger, re-rendre, re-vérifier. Aucune livraison sans ce passage.
```

```text
- **QA Office** : la rastérisation pymupdf (section 6) vise le PDF. Pour Office, la garde équivalente est la **re-ouverture** (re-parse) du fichier produit comme preuve d'ouvrabilité, + une relecture des formules `.xlsx` comme chaîne `=...` (preuve de nativité). Harnais de référence : `work/greffe-office/test_office.py` (produit les 3 fichiers et les re-parse). Quand un fichier Office doit aussi être inspecté à l'œil, l'ouvrir dans l'app Office ou le convertir en PDF pour rastériser.
```

## Bibliothèques Office « déjà installées » (07/12/2026, corrections du lot 5)

Constat C (section 3.8, l. 74) : fait au présent sans date ni nœud, écrit le 27/06/2026 (`b5d6535da`). Mesure sur [noeud] ([noeud]) du 07/12/2026 : les trois bibliothèques sont absentes des deux interpréteurs. La ligne garde son texte et reçoit un jeton CORRIGÉ. Ligne d'origine :

```text
- **Installation des moteurs** : `py -3 -m pip install python-docx openpyxl python-pptx` (déjà installées sur le poste : python-docx 1.2.0, openpyxl 3.1.5, python-pptx 1.0.2 ; Python `py -3`).
```

## Renvois vers design.css et render.py (07/12/2026, corrections du lot 5)

Constat D (section 3.8, l. 26, 32 et 66) : ni `design.css` ni `render.py` ne sont suivis en clair au dépôt (`git ls-files`) ; `state/flush-lignee-v016.md` l. 30 et 103 les liste dans le bundle chiffré `lignee/`. Les lignes gardent leur texte et reçoivent un jeton CORRIGÉ. Lignes d'origine :

```text
La source de vérité visuelle est le `design.css` de la base persistée Lignée (pointeur dans la note mémoire de persistance Lignée), pas un CSS réécrit de tête.
```

```text
weasyprint, calqué sur le render.py maison : `<link rel="stylesheet" href="design.css">` dans le HTML, `HTML(string=DOC, base_url=HERE).write_pdf(...)`, fonts en relatif `fonts/X.ttf`. Un script de rendu (helpers + f-strings) plutôt que du HTML écrit à la main quand le contenu se répète.
```

```text
| `.pdf` | weasyprint (existant) | render.py maison | défaut : état, rapport, note à *consommer* |
```

## Déclencheur explicite ajouté à la liste du corps (07/12/2026, corrections du lot 5)

Constat E (section 3.8) : « fabrique un dock », déclencheur explicite de la description, manquait à la liste du corps ; ajouté par union. Ligne d'origine :

```text
Auto : dès qu'on produit un document interne livrable. Explicites : « fabrique un doc », « rends-moi ça en PDF propre », « au standard maison ».
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
