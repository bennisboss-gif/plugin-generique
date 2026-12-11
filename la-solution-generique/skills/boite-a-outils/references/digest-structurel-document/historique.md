# digest-structurel-document : historique

Lignes retirées ou réécrites du corps `skills/digest-structurel-document/SKILL.md`, gardées mot pour mot pour le retour arrière. La règle en vigueur reste dans le corps ; ouvrir ce fichier seulement pour retrouver une forme antérieure.

## Délimiteurs des déclencheurs et accents (07/12/2026, corrections du lot 5)

Constat E de l'audit du lot 5 (`handoffs/audit-ecosysteme-competences/annexes/constats-lecture-lot5-2026-12-07.md`, section 3.14 : « délimiteurs de déclencheurs mixtes, quotes simples puis guillemets français ») : dans la description, les deux premiers déclencheurs passent des quotes simples aux guillemets « », comme le troisième l'était déjà ; aucun déclencheur retiré ni changé (commit `af9e8f00e`). Dans la même passe, deux commentaires du bloc de code reçoivent leurs accents, par diacritiques seuls (même section, l. 49). Lignes d'origine (`git show 87eab278b:skills/digest-structurel-document/SKILL.md`, l. 3, puis l. 49-50) :

```text
description: "Digest structurel : réduire un document LOURD (PDF, deck, classeur, page web) en un artefact TEXTE léger qui porte le contenu ET son contexte de mise en forme (position, taille, couleur, police, géométrie et sujet des images), pour le distribuer à N agents ou N sessions sans leur faire avaler les mégaoctets. CONTRADICTOIRE avec le résumé : il ne condense pas le sens, il retire le POIDS en gardant le TOUT. Deux gains mesurés : le coût s'effondre (17 Mo devenus 18 Ko sur la brochure [societe] du 14/08/2026, de l'ordre de 1000 pour 1) et la MESURE remplace l'œil, ce qui sort des défauts qu'aucune lecture n'aurait vus (chapeaux inversés entre deux pages, texte tronqué, deux gris pour une même fonction). S'AUTO-DÉCLENCHE dès qu'un document lourd doit alimenter un essaim, un council, N auditeurs en lecture seule, ou une session à contexte contraint. DÉCLENCHEURS : 'digest structurel', 'extrais-leur le texte', «passe ce document à l'essaim»."
```

```text
            pass                         # b["bbox"] donne le cadre reel
    p.get_images(full=True)              # xref + resolution de la SOURCE
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
