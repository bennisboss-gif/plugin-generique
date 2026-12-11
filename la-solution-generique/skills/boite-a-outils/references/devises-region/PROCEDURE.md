---
name: devises-region
portee: ouverte
description: "Région et formats locaux : s'auto-déclenche quand un texte cite un montant, prix, coût, budget ou facture dans une devise (dollar, euro, MAD, dirham, livre, yen, crypto), OU une date, une unité (distance, poids, température, surface) ou un format de nombre. Servir TOUJOURS le format régional de la personne (France : euro, JJ/MM/AAAA, métrique ; Maroc : MAD ; autre personne : profil ; inconnu : proposer ou demander ; jamais ISO ni US par défaut). Livrable : une date ET une heure suivent la langue du LECTEUR ('Friday 18th', '7 PM' ; 'vendredi 18', '19 h'). Déclencheurs : 'ça fait combien en euros', 'en euros', 'en euro', 'convertis', 'en MAD', 'en dirhams', 'en dirham', 'combien en dira', 'en dirame', « en dirham's », 'en emme a dé', «c'est combien chez nous», 'combien en dollars', 'en JJ/MM', 'format de date', 'en mètres', 'convertis les unités', 'format européen'. Compose avec [competence-privee], fraicheur-multi-source ; doctrine TITRE AVANT SIGLE."
---

# Région et formats locaux (devises, dates, unités)

> Déplacé de la description le 07/12/2026, texte accentué (union des déclencheurs, constat E4 de l'audit du lot 1 ; plafond de 1024 octets UTF-8, sonde `python engine/sonde_description_octets.py --seulement devises-region`) : « Servir TOUJOURS le format régional de la personne : l'humain/équipe France/[societe] -> euro, dates JJ/MM/AAAA, métrique (km, kg, degC, m2), virgule décimale ; contexte Maroc/darija -> dirham marocain (MAD) + conventions locales ; autre personne -> profil ; inconnu -> proposer/demander, jamais l'ISO (AAAA-MM-JJ) ni l'US (MM/JJ/AAAA) par défaut. »

Quand on sert une info à quelqu'un (un prix, une date, une distance, un poids, un nombre), le but est qu'il
la saisisse TOUT DE SUITE dans SES conventions, sans conversion ni gymnastique mentale. Un critère RÉGIONAL
transverse : dates / unités / devises / formats de nombre -> TOUJOURS le format de l'interlocuteur, jamais
l'ISO ou l'US par défaut.

## Le critère régional par personne (compose avec [competence-privee])
[competence-privee] donne la locale de chacun ; ce tableau dit quoi servir.
- **l'humain + équipe France** ([societe], [societe], formats FR) -> **euro (EUR, €)**, **dates JJ/MM/AAAA**, **métrique** (km, m, kg, °C, m2, L), **virgule décimale** + espace milliers. Profil primaire par défaut.
- **Contexte ou interlocuteur Maroc** (échange en darija, sujet/cible Maroc) -> **dirham marocain (MAD)** + conventions locales. l'humain a un ancrage Maroc : si pertinent, donner aussi en MAD.
- **Autre personne, locale connue** -> ses conventions ([competence-privee]).
- **Inconnu** -> garder la forme d'origine et PROPOSER l'adaptation ("tu veux en € ? en JJ/MM ?"), sans présumer. JAMAIS deviner l'ISO/US.

---

## 1. Devises

Tout montant en devise étrangère est accompagné de son équivalent local, pour zéro calcul mental.
Périmètre (ajout du 07/12/2026, constat E4 : la description annonce ces devises) : la livre, le yen et la crypto (cryptomonnaies) suivent les mêmes règles que le dollar : équivalent servi au format régional du lecteur, taux daté et sourcé selon « Honnêteté des taux » ci-dessous (aucun repère de taux n'est posé ici pour elles).

### Forme
Montant d'origine + équivalent local entre parenthèses, avec le taux et sa date :
> 5-20 $US (≈ 4,60-18,40 €, taux ~0,92 €/$ au JJ/MM/AAAA, indicatif)
Arrondir raisonnablement. Formats régionaux selon le profil (FR : 1 234,56 €, virgule décimale, espace milliers).

### Honnêteté des taux (garde non négociable)
Règle courte (déplacée de la description le 29/09/2026, mot pour mot) : « Taux : ordre de grandeur = récent indicatif daté ;
décision réelle, facture ou contrat = live ou vérifier le jour. »
- Les taux bougent en continu. Pour un ORDRE DE GRANDEUR (petit coût, estimation), un taux récent connu
  suffit AVEC le flag « indicatif » + la date.
- Pour une DÉCISION FINANCIÈRE réelle, aller chercher un taux LIVE (WebSearch / API de change type
  exchangerate.host, open.er-api.com) ou dire explicitement de vérifier le taux du jour. Ne JAMAIS
  présenter un taux approximatif comme exact.
- Repères indicatifs (à rafraîchir, cf. fraicheur-multi-source + le registre de fraîcheur) :
  1 $US ≈ 0,92 € ; 1 € ≈ 10,8 MAD ; 1 $US ≈ 9,9 MAD. [CORRIGÉ le 07/12/2026 : ces repères n'ont jamais été rafraîchis depuis leur pose ; `state/registre-fraicheur.md` l. 33, cadence mensuelle, dernière passe « 2026-06-29 (seed) », aucune passe depuis : ordre de grandeur daté du 29/06/2026 seulement, taux live pour toute décision]

### Quand NE PAS convertir
- La personne a déjà donné un budget DANS sa devise (déjà clair).
- Le montant est purement symbolique/illustratif et la devise n'a pas d'importance.

---

## 2. Dates

Servir la date dans le format de la personne, jamais l'ISO ni l'US par défaut.
- **l'humain / équipe France / [societe]** -> **JJ/MM/AAAA** (ex. 15/07/2026). C'est le défaut.
- Jamais l'**ISO** (AAAA-MM-JJ, ex. 2026-07-15) ni l'**US** (MM/JJ/AAAA, ex. 07/15/2026) par défaut.
- Une date AMBIGUË en lecture (ex. « 07/08 » d'une source US ou ISO) -> la LEVER en clair (« le 8 juillet ») avant de la reservir en JJ/MM.
- Heures : 24 h pour l'humain (14 h 30, pas 2:30 PM).
- Inconnu -> proposer/demander le format, jamais deviner.

Noms de fichiers : depuis l'ordre du 31/07/2026 au soir, la date lisible d'un NOM de fichier s'écrit
AUSSI à la française (tirets à la place des barres : `31-07-2026`, `23h15`), avec un PRÉFIXE CODIFIÉ
compact en tête quand une machine doit trier ou parser - le détail vit à la section « Conception
héritière » ci-dessous. L'ancienne exception « l'ISO reste OK pour un nom de fichier » est SUPERSÉDÉE ;
seuls la plomberie profonde qu'aucun humain ne lit et les schémas sous CONTRAT existant (ex. handoff
`2026-07-15-...` [CORRIGÉ le 07/12/2026 : le schéma de référence d'un handoff neuf est le nommage v2 `handoffs/<C>/<AAAA-MM-JJTHHMMSSZ>-<slug>.md` (`CLAUDE.md`, Write-scope statique ; `doctrine/write-scope-statique.md` § « Nommage des handoffs (v2) », 25/06/2026) ; les formes `2026-07-15-...` et `NNNN-...` existent au dépôt et ne se renomment pas]) restent au préfixe compact / au schéma contractuel en place.

## 2 bis. Dates ET heures dans un LIVRABLE : la langue du lecteur commande (ordres du 28/09/2026 et du 29/09/2026, défaut RÉCURRENT)

Cas payé : « Friday 18, Saturday 19 and Sunday 20 December 2026 » sur le sommaire de l'Agenda client, treize versions
(v24 à v36). Verbatim de l'humain, 28/09/2026 22h12 : « on avait déjà corrigé ça mais ça revient sans cesse : c'est absolument
illogique tes Friday 18 etc, sk bro il faut que les brochures etc respectent les préférences (skills etc démerde toi) régionales et
linguistiques, donc ici Friday 18th, pareil dans le sommaire ». La section 2 ne connaissait que le JJ/MM/AAAA de l'humain : un livrable
en anglais n'avait aucune règle, et la correction antérieure n'avait été gravée nulle part (dépôt et archive sondés le 28/09).

| Langue du livrable | Jour nommé | Plage | Heure |
|---|---|---|---|
| anglais (client américain) | Friday 18th, Saturday 19th and Sunday 20th December 2026 | 18th to 20th December 2026 | 7 PM, 9:30 AM |
| français | vendredi 18 décembre 2026 | du 18 au 20 décembre 2026 | 19 h, 9 h 30 |

[CORRIGÉ le 07/12/2026 : cette table est un exemple de RENDU, elle fixe la forme de la date et de l'heure selon la langue ; elle ne tranche pas le fuseau, régi par la section « Conception héritière » ci-dessous.]

Question fermée avant de rendre : chaque date du texte EXTRAIT du PDF suit-elle la ligne de la langue du livrable ? Non = pas de
livraison. Une date ne se tape jamais à la main : elle sort d'une fabrique (`jour_date()` / `dates_sejour()` de
`brochures/src-paris/agenda/build.py`). Gardes : `garde_dates_ordinales()` du même build (HTML avant le moteur de rendu Chrome headless, `chrome.exe --headless=new` lancé par le même build, puis texte du PDF) ;
entrée `date-sans-ordinal-en-1` de `doctrine/lexique-tournures-proscrites.json`, lue par R6 de `engine/hooks/livrable_client_gate.py`
sur tout fichier source de livrable, tous les nœuds. Résiduel mesuré le 28/09 : Cultural Spots v18 (livré le 20/09) porte « On 18-20
December 2026 » sur 20 fiches. **Garde élargie le 29/09/2026 (vérificateur adverse, faute CS-22 : la regex exigeait un jour de semaine,
le cas payé passait muet)** : entrée `date-sans-ordinal-en-2` du lexique (plage « 18-20 December », « From 18 to 20 December »,
« until 24 January », « December 18 » ; une heure « December 10.30 a.m. » n'est pas une date, elle est jugée par la règle des HEURES ci-dessous), jouée par R6 du gate et par G7 de
`brochures/outils/gardes_fiches.py` AVANT toute page dans les trois bâtisseurs ; la donnée `brochures/src-paris/data.json` est
corrigée à la forme de la table (« From 18th to 20th December 2026 », « until 24th January 2027 »), 0 occurrence restante. Leçon :
`lessons/2026-09-28-une-date-suit-la-langue-du-destinataire.md`.

**L'HEURE suit la même règle (ordre du 29/09/2026 14h42 : « Date ET heure »).** La colonne « Heure » de la table ci-dessus
n'avait aucune garde hors de l'Agenda. Trois questions fermées, posées sur le texte EXTRAIT du PDF final, dans cet ordre :
1. Une heure est-elle écrite au point, en minuscules ou collée (« 10.30 a.m. », « 7pm », « 7 p.m. », « 1PM ») ? Oui = faute dans
   les DEUX langues (entrée `heure-hors-forme-1` du lexique : R6 du gate à l'écriture, G7 avant toute page, V3 sur le PDF).
2. Le livrable est-il en anglais et porte-t-il une heure à la française (« 19 h », « 19h30 ») ou sur 24 h sans AM/PM (« 19:00 ») ?
   Oui = faute (V3 de `brochures/outils/verifier_brochure_pdf.py`) : « 7 PM », « 7:30 PM ».
3. Le livrable est-il en français et porte-t-il « AM/PM » ou le deux-points (« 7 PM », « 19:00 ») ? Oui = faute (V3) : « 19 h »,
   « 19 h 30 ».
La langue du livrable se lit sur son texte (mots-outils) ou se déclare au certificat (`certifier(pdf, livrable, langue)`). Le
verdict est exigé à la LIVRAISON de tout PDF de brochure par R7 de `engine/hooks/livrable_client_gate.py`, quel que soit le
bâtisseur. Bancs : `python engine/hooks/livrable_client_gate.py --selftest` et `python brochures/outils/banc_brochure_fictive.py`
(une brochure fictive neuve en anglais ET en français, chaque forme fautive refusée, la forme juste certifiée).

---

## 3. Unités

Servir le système métrique pour l'humain, jamais l'impérial par défaut.
- **l'humain** -> **métrique** : distances km/m/cm, poids kg/g, température °C, surface m2, volume L, vitesse km/h.
- Une source impériale (miles, ft, lb, °F, sq ft, gal) -> CONVERTIR en métrique, forme = valeur d'origine + équivalent métrique entre parenthèses si la source est utile :
  > 30 miles (≈ 48 km) · 5 ft 9 (≈ 175 cm) · 90 °F (≈ 32 °C)
- Repères de conversion : 1 mile ≈ 1,609 km ; 1 ft ≈ 0,305 m ; 1 lb ≈ 0,454 kg ; °C = (°F − 32) / 1,8.
- Inconnu -> proposer/demander, jamais présumer l'impérial.

---

## 4. Formats de nombre

Servir les séparateurs de la locale.
- **FR (l'humain)** : **virgule décimale**, espace comme séparateur de milliers -> 1 234,56 ; 1 000 000. Symbole après le nombre avec espace insécable (12,50 €).
- US/anglo : point décimal, virgule milliers (1,234.56) -> à NE PAS servir à l'humain par défaut ; convertir.
- Une source anglo (1,234.56) mal lue = erreur d'un facteur 1000 : bien repérer le rôle du point et de la virgule avant de reservir en FR.
- Pourcentages, plages, unités : garder le format FR (« 20 % », « 5-20 € », « 3,5 km »).

---

## Conception héritière (extension 2026-07-31)
Toute CRÉATION (interface, gabarit, document, rapport, page servie, PDF, e-mail généré) sert les
formats régionaux DÈS [noeud] CONCEPTION pour tout ce qu'un humain lira : dates JJ/MM/AAAA, heure de
Paris NOMMÉE (jamais une heure sans fuseau), euro, virgule décimale. La règle ne vaut pas que pour
ma prose de réponse : un artefact généré par du code que j'écris est de la sortie servie, il hérite.
La PLOMBERIE PROFONDE qu'aucun humain ne lit (clés SQL, tris internes, stockage, clés de partition,
hachés d'uploads, clés R2) reste ISO/UTC : le préfixe compact EST la forme codifiée de la convention.
Au moindre doute « un humain peut-il le lire ? » : les deux parties (préfixe + nom clair français).

Arbitrage des NOMS DE FICHIERS - SUPERSESSION du 31/07/2026 au soir (ordre, verbatim : « Non
c'est partout, et ce que tu reconstruis s'il le faut de zéro pour que ça fonctionne parfaitement avec
les dates et heures françaises [...] tu peux ajouter un préfixe codifié qui te donne l'info, puis le
nom complet : chacun a ce qu'il veut et peut l'extraire »). Cet ordre ANNULE l'arbitrage rendu plus
tôt le même jour (« technique = ISO dans les noms », qui maintenait l'ordre du 17/07 pour le fichier
topo à chemin stable) AINSI QUE l'exception « les noms de fichiers ne sont JAMAIS régionalisés » du
17/07 (portée par [competence-privee], amendée le même soir). La convention canonique :
- toute date/heure LISIBLE PAR UN HUMAIN s'écrit à la française, dans les CONTENUS (31/07/2026,
  23h15 [SUPERSÉDÉ le 29/09/2026 : dans un texte français lu par un humain, écrire l'heure à la forme espacée de la section 2 bis (table et question 3 : « 19 h », « 19 h 30 »), soit « 23 h 15 », ordre du 29/09/2026 ; le nom de FICHIER garde `23h15`], heure de Paris nommée) comme dans les NOMS de fichiers (tirets à la place des barres :
  `31-07-2026`, `23h15`) ;
- quand une machine a besoin de trier ou parser un nom : un PRÉFIXE CODIFIÉ compact en TÊTE du nom
  (`AAAAMMJJ` ou `AAAAMMJJ-HHMM`, chiffres collés, triable alphabétiquement), PUIS le nom complet
  en clair français. Exemple canonique : `20260731-2315 compte-rendu-du-31-07-2026-a-23h15.md`.
  Le préfixe donne l'info machine, le nom donne la lecture humaine, chaque consommateur extrait sa
  part (ex. topo Bureau : `20260731 topo-session-du-31-07-2026.txt`, cf. engine/topo-fichier.py) ;
- GARDE CONTRAT : un schéma de nom qu'un consommateur EN PLACE requiert pour parser (handoffs
  `NNNN-AAAA-MM-JJ-HHMMSS` [CORRIGÉ le 07/12/2026 : ces fichiers plats sont une histoire figée, jamais réécrite ; le schéma de référence d'un handoff neuf est le nommage v2 `handoffs/<C>/<AAAA-MM-JJTHHMMSSZ>-<slug>.md`, `CLAUDE.md` (Write-scope statique) et `doctrine/write-scope-statique.md` § « Nommage des handoffs (v2) », 25/06/2026], archive v3, `forward-*.jsonl`, clés R2 SigV4) est un CONTRAT existant :
  la convention ne casse jamais un consommateur en place, elle régit les créations et les noms sans
  contrat. Les fichiers déjà posés ne sont JAMAIS renommés (rétro-compatibilité en lecture seule).
Les organes côté CI : `engine/jour_local_gate.py` (jour civil = heure de Paris, année pleine),
étendu à `apps/` le 31/07 ; cf. leçon `2026-07-31-toute-creation-herite-des-conventions`
(amendement du 31/07 au soir).

## Composition
- **[competence-privee]** : la locale par personne (devise, date, unités, format de nombre en un seul profil).
- **fraicheur-multi-source** + registre-fraicheur : rafraîchir les repères de taux ; la veille nocturne s'en charge. [CORRIGÉ le 07/12/2026 : aucune passe sur ces repères depuis le seed du 29/06/2026, `state/registre-fraicheur.md` l. 33 (cadence mensuelle) ; ne pas compter sur elle, appliquer la section 1 « Honnêteté des taux »]
- **TITRE AVANT SIGLE** (doctrine et non compétence : `doctrine/maximes.md`, garde TITRE AVANT SIGLE, et `CLAUDE.md`) : devise/unité nommée en clair, jamais un symbole nu ambigu.

## Salutations et heure locale (ajout du 15/08/2026, skill check de l'humain)

**Aucune salutation temporelle n'est émise.** Ni « bonne soirée », ni « bonne journée », ni
« bonjour », ni « bonsoir », ni « bonne nuit ».

Origine du défaut, mesurée et pas supposée : un `git grep` sur `doctrine/`, `skills/` et
`CLAUDE.md` ne rend AUCUNE instruction de salutation. Le seul mot qui existe est « l'au revoir »,
dans la règle de clôture, et il nomme un EMPLACEMENT dans la séquence, pas une formule. Je
remplissais cet emplacement avec une politesse par défaut du modèle, sans jamais calculer l'heure
de Paris. l'humain a compté : ça fait un mois que c'est « bonne soirée », jour et nuit.

**Règle.** Une formule qui peut être fausse une fois sur deux ne se garde pas. Si un moment de la
journée doit être nommé, il se CALCULE en Europe/Paris à partir d'un horodatage réel, jamais depuis
une impression. Sinon on ne le nomme pas : la clôture se termine sur la jauge, point.

**Ce qui fait foi pour tout le reste.** Fuseau Europe/Paris, heure d'été comprise. Les horodatages
UTC des outils (registre de sessions, bus, journaux) NE sont PAS l'heure de l'humain : `14:07 UTC`
s'écrit `16:07` [SUPERSÉDÉ le 29/09/2026 : dans un texte français, ne plus écrire l'heure au deux-points ; règle en vigueur : section 2 bis, question 3, « 16 h 07 », ordre du 29/09/2026 ; la conversion UTC vers Paris reste due]. Un horodatage recopié sans conversion est une faute au même titre qu'une date au
format anglophone.

Contrôle mécanique associé : `engine/garde_de_sortie.py`, contrôles C7 (zéro salutation
temporelle) et C8 (zéro date anglophone).

## Surface vocale (conversation vocale de Claude Chat Claude.ai)

- **Déclencheurs écrits.** « ça fait combien en euros », « en euro », « convertis », « en dirham », « combien en dollars », « en JJ/MM », « format de date », « en mètres », « convertis les unités », « format européen » ; les formes orales ci-dessous s'y ajoutent.
- **Déclencheurs oraux.** « en euros », « en dirhams » (transcrit « en dira », « en dirame », « en dirham's »), « en MAD » prononcé « en emme a dé » ou « en mad » = conversion vers le dirham marocain (MAD) ; « c'est combien chez nous » reste le même déclencheur. Un montant dicté arrive souvent en lettres ou mal segmenté (« douze cinquante », « mille deux cent trente-quatre ») : le recomposer avant de convertir, sans faire répéter.
- **Sortie parlée.** On DIT montants, dates et unités dans la langue de l'interlocuteur, jamais leur graphie : « douze euros cinquante », « environ quarante-huit kilomètres », « le quinze juillet », « quatorze heures trente ». Ni symbole, ni format JJ/MM/AAAA épelé, ni taux à quatre décimales : le taux se dit arrondi, avec « indicatif » et sa date en mots. Un tableau de conversion ou un devis chiffré part côté machine, la voix en donne le total.
- **Pas de demande.** Pour l'humain et l'équipe France, convertir en euro sans « tu veux en euros ? » : « proposer l'adaptation » ne vaut que pour une locale inconnue, et se dit alors en une demi-phrase.
- **Taux live.** Une décision financière réelle exige un taux live : la recherche se fait dans le tour avec un outil de lecture ; si elle déborde le délai de l'outil d'attente, donner l'ordre de grandeur daté, dit « indicatif », et livrer le taux vérifié côté machine, jamais « j'attends puis j'écris ».
- **Salutations.** Zéro salutation temporelle à la voix aussi : ni « bonne soirée » ni « bonne journée » pour clore un échange vocal.

Tronc commun : `[competence-privee]`, section « Surface vocale », CANON COMMUN.
