---
name: digest-structurel-document
description: "Digest structurel : réduire un document LOURD (PDF, deck, classeur, page web) en un artefact TEXTE léger qui porte le contenu ET son contexte de mise en forme (position, taille, couleur, police, géométrie et sujet des images), pour le distribuer à N agents ou N sessions sans leur faire avaler les mégaoctets. CONTRADICTOIRE avec le résumé : il ne condense pas le sens, il retire le POIDS en gardant le TOUT. Deux gains mesurés : le coût s'effondre (17 Mo devenus 18 Ko sur la brochure [societe] du 14/08/2026, de l'ordre de 1000 pour 1) et la MESURE remplace l'œil, ce qui sort des défauts qu'aucune lecture n'aurait vus (chapeaux inversés entre deux pages, texte tronqué, deux gris pour une même fonction). S'AUTO-DÉCLENCHE dès qu'un document lourd doit alimenter un essaim, un council, N auditeurs en lecture seule, ou une session à contexte contraint. DÉCLENCHEURS : «digest structurel», «extrais-leur le texte», «passe ce document à l'essaim»."
---

# Digest structurel de document

Un document lourd qui doit nourrir dix agents ne se lit pas dix fois. Il se REDUIT une fois,
en gardant tout, puis se distribue.

## 1. La distinction souveraine : digest n'est pas résumé

Un **résumé** condense le SENS et jette le reste. Il fait perdre exactement ce dont un
conseiller a besoin pour juger : les mots exacts, leur place, leur taille, leur voisinage.

Un **digest structurel** retire le POIDS et garde le TOUT. Le texte est verbatim, la mise en
forme devient de la donnée, les images deviennent leur géométrie et leur sujet décrit.
Personne ne peut dire, en lisant un digest, ce que le document ne disait pas.

Test binaire avant de livrer un digest : **est-ce qu'un lecteur pourrait, à partir de ce seul
digest, réécrire chaque page à sa place exacte ?** Si non, ce n'est pas un digest.

## 2. Ce qu'un digest porte, dans cet ordre

1. **L'identité** : nom du fichier, nombre de pages ou d'onglets, format en unités réelles.
2. **Le système relevé à la MESURE** : couleurs en hexadécimal avec leur FONCTION, polices avec
   leur emploi, tailles, points d'ancrage de la grille, positions récurrentes.
3. **Le contenu, unité par unité**, avec pour chaque bloc : le texte exact, sa position, sa
   taille, sa couleur, sa police, son rôle dans la page.
4. **Les images** : géométrie du cadre, résolution de la source, et **le SUJET décrit en une
   phrase**. C'est le point que tout le monde oublie et sans lequel un conseiller ne peut pas
   juger la cohérence texte-image.
5. **Les défauts que la mesure a sortis**, à part, nommés comme des faits et pas comme des avis.

## 3. La recette qui marche

```python
import pymupdf
doc = pymupdf.open(chemin)
for i, p in enumerate(doc):
    d = p.get_text("dict")
    for b in d["blocks"]:
        if b["type"] == 0:              # texte
            for l in b["lines"]:
                txt = "".join(s["text"] for s in l["spans"])
                s0 = l["spans"][0]
                # txt, l["bbox"], s0["font"], s0["size"], "#%06x" % s0["color"]
        else:                            # image
            pass                         # b["bbox"] donne le cadre réel
    p.get_images(full=True)              # xref + résolution de la SOURCE
```

Deux pièges payés :
- **Le cadre de pose et la résolution de la source sont deux choses différentes.** `b["bbox"]`
  donne le pavé où l'image est posée, `get_images` donne les pixels du fichier derrière. Une
  source de 4005 x 2250 posée dans un cadre de 860 x 788 pt n'a pas le même problème qu'une
  source de 796 x 1169.
- **La couleur se lit sur le span, jamais sur le bloc.** Deux fonctions qui se ressemblent
  peuvent porter deux couleurs différentes, et c'est justement ce qu'on cherche.

## 4. La mesure sort ce que l'œil ne voit pas

Ce n'est pas un effet de bord, c'est la deuxième raison de faire un digest. Sur la brochure
[societe] du 14/08/2026, la seule extraction a sorti, sans aucune lecture attentive :

- deux chapeaux INVERSÉS entre la page 7 et la page 8, chacun décrivant l'autre page ;
- un texte TRONQUÉ en plein milieu d'une phrase sur la deuxième page du document ;
- deux gris différents pour la même fonction de puce, `#6E6E6E` puis `#808080` ;
- un sous-titre présent sur une seule page, qui recopiait la baseline de couverture.

Le document avait été relu par plusieurs personnes. **Aligner les faits en colonnes les rend
visibles ; les lire dans leur mise en page les rend invisibles.**

## 5. Ce que le digest ne fait PAS

- Il ne remplace pas **le regard** sur un objet visuel. Un arbitrage sur des images se livre en
  images, voir `[competence-privee]` section 9. Le digest décrit le sujet d'une photo,
  il ne dit pas si elle est belle.
- Il ne remplace pas **l'original**. L'original va au coffre à pièces, avec son empreinte, à la
  seconde où il arrive. Le digest est un dérivé, donc il PÉRIME : si l'original bouge, le
  digest est faux et personne ne le voit. Le regénérer, jamais le rafistoler.
- Il ne se **résume pas lui-même**. Un digest de digest est un résumé qui ne dit pas son nom.
- Il n'est pas **MarkItDown**. Un fichier dont le sens tient à la mise en page, aux images, aux couleurs,
  aux positions, à l'écriture manuscrite ou à des cellules fusionnées est REFUSÉ par la porte des 100 %
  (`save-tokens-prevalidation-intelligente`, outil `porte_markitdown.py`) et revient ICI ; un fichier
  qui passe la porte peut se convertir, le contrôle chiffré avant/après faisant foi (13/12/2026).

## 6. Le contrat de distribution

Le digest part avec le contexte métier, pas seul. Un conseiller reçoit, dans cet ordre :
qui commande et dans quel milieu, la doctrine qui fait autorité, **le digest**, les défauts
mesurés, les ordres du commanditaire, puis sa lentille et sa consigne de rendu.

Le digest est la SEULE partie qui se fabrique par outil. Tout le reste est du jugement.

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs oraux.** « digest structurel » arrive transcrit « dige structurel », « digeste structurel », « daïdjest structurel » ; « passe ce document à l'essaim » et « extrais-leur le texte » passent tels quels. Ne pas confondre à l'oral avec « résume-moi ce document » : un résumé demandé à la voix n'est pas un digest.
- **Sortie indicible.** Le digest est un artefact de positions, couleurs hexadécimales et polices : il ne se lit JAMAIS à voix haute. Il est fabriqué et posé côté machine ; la voix dit seulement le nombre de pages, le gain de poids, et les défauts que la mesure a sortis, en mots (« deux chapeaux inversés entre les pages sept et huit »).
- **Pas de demande.** Un document lourd destiné à un essaim, un council ou plusieurs auditeurs se digère d'office, sans « je fais un digest d'abord ? ».
- **Travail de fond.** L'extraction et la distribution aux agents, avec leur contrat, partent à un ouvrier côté machine (`spawn-cli-autonome`) qui écrit le digest, le distribue et notifie.
- **Attente.** Après expiration de l'outil d'attente, la conversation vocale ne peut plus écrire : rien ne se prévoit « après l'attente », l'ouvrier écrit et la voix lit ensuite le verdict.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
