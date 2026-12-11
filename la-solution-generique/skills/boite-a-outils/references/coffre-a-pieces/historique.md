# coffre-a-pieces : historique

Lignes retirées ou réécrites du corps `skills/coffre-a-pieces/SKILL.md`, gardées mot pour mot pour le retour arrière. La règle en vigueur reste dans le corps ; ouvrir ce fichier seulement pour retrouver une forme antérieure.

## Noms d'application réécrits (07/12/2026, corrections des lots 3 et 4)

Constat A de l'audit du lot 3 (section 3.2) : « Chat claude.ai » devient « Claude Chat Claude.ai » (CLAUDE.md, section « Nommage officiel des applications », 10/08/2026). Ligne d'origine, tableau de la règle de choix des voies :

```text
| l'humain ou une surface **hors flotte** (Chat claude.ai, mobile, autre compte) | 3, HORS FLOTTE | R2 + **URL signée** | **implémentée + vérifiée**, mais l'URL **expire** (voir plus bas) |
```

## Lignes réécrites en place (07/12/2026, corrections des lots 3 et 4)

Renvoi mort vers « La jambe finale » (section posée le 19/09/2026 par `0b795c11e` dans `delivered/[competence-privee]/SKILL.md`, écrasée le même jour par la régénération `5d3cae701`, absente de `skills/[competence-privee]/SKILL.md`), phrase de renvoi vers `spawn-cli-autonome` ajoutée en fin de ligne, apostrophe doublée dans la chaîne PowerShell entre quotes simples :

```text
seulement pour SERVIR un lien à un humain hors flotte). Voir `delivered/[competence-privee]/
SKILL.md` §« La jambe finale » et `engine/hooks/canal_possede_gate.py`.
[noeud] / [noeud] / [noeud]).
powershell.exe -NoProfile -File $p -Nouvelle 'mon-chantier' -Titre 'Ce qu'il faut reprendre'
```

Section « Une piece jointe se PERSISTE a la reception » (26/08/2026, `f75c60d9a`), écrite sans accents dès sa naissance, accentuée par diacritiques seuls (preuve : le texte sans diacritiques est identique, contrôle `unicodedata`) ; la dernière ligne a reçu en plus le jeton CORRIGÉ « bug brochures » :

```text
## Une piece jointe se PERSISTE a la reception, elle ne se REDEMANDE jamais (26/08/2026)
Ordre, verbatim : « on n'est pas cense dependre du cloud ou du local, on a les deux, il y
a un vrai souci dans ta reflexion ».
FAUTE MESUREE, session Chat 2026-08-26#6. l'humain depose une photo dans une conversation Chat. Le pont
local AGIR cesse de repondre. J'ecris au ledger que la piece « ne survivra pas a la bascule » et je
lui demande de la REDEPOSER dans la conversation suivante. Dans le MEME tour, j'appelle
`sessions_view` et j'obtiens une reponse : le canal cloud etait donc VIVANT pendant que je declarais
ne pas pouvoir transporter le fichier. J'ai utilise le canal vivant pour me plaindre du canal mort.
Le geste correct a pris trois appels et zero geste humain : `transit_r2.py presign`, `curl -T` depuis
le bac a sable, `pull` avec sha256 verifie. 163 688 octets, HTTP 200, empreinte identique.
DECLENCHEUR, au moment ou la faute se commet et pas ailleurs : **des qu'une piece jointe binaire
arrive dans une conversation, elle est INGEREE avant tout autre geste**, sans attendre qu'on
jetable. Le pointeur de surface est deja nomme « bug brochures » dans la description de cette
competence, et il vient d'etre repaye : une regle deja ecrite qui ne se declenche pas ne protege
de rien.
INTERDIT DE FORMULATION, verifiable mecaniquement : les phrases « redepose-le », « renvoie-moi le
fichier », « il faudra le re-uploader » sont INTERDITES tant que la file d'ingestion n'a pas ete
tentee sur TOUS les canaux et que chacun n'a pas echoue par une mesure. Demander a un humain de
refaire un geste qu'un canal encore vivant permet d'eviter est une faute, pas une precaution.
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
