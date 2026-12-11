# registre-de-chantier : historique

Lignes retirées ou réécrites du corps `skills/registre-de-chantier/SKILL.md`, gardées mot pour mot pour le retour arrière ; la règle en vigueur reste dans le corps. À ouvrir pour retrouver la formulation d'origine d'une ligne réécrite.

## Lignes réécrites en place (07/12/2026, corrections des lots 3 et 4)

Accents remis par diacritiques seuls (incident #002, bloc « Descente de la description vers le corps »), jetons insérés en milieu de ligne, renvois ajoutés (section des heures, seconde moitié de « Ce qu'un handoff recopie sans le mesurer »). Lignes d'origine, dans l'ordre de leur réécriture :

```text
Dogfood = **incident #002** (24/06/26, parallelisme inter-conversations) : en persistant un handoff, le pointeur `_LATEST` GLOBAL unique a ete bumpe alors qu'il indexait un AUTRE chantier parallele, quasi-ecrasant sa reprise. **Racine** : un pointeur de reprise global unique ne peut pas servir N chantiers concurrents (last-writer-wins, et chaque worker croit pointer SON propre handoff). **Fix durable grave** : pointeurs de reprise **par chantier de droit** (champ `latest_par_chantier[<chantier>]` dans `_LATEST.json`, toujours **ADDITIF**) ; la reprise d'un chantier precis lit `latest_par_chantier[chantier]` via la phrase descriptive, **JAMAIS le `latest` nu** (ambigu sous parallelisme) ; et sur tout fichier partage sous concurrence, **ADD plutot que REPLACE**, le couloir `_LATEST` n'est le couloir d'AUCUN worker. C'est l'instance concrete de la cloison inter-conversations (un changement fait en conv parallele est invisible et inverifiable ici) : exiger la visu sur l'etat PARTAGE reel avant d'ecrire (maxime M2).
> Re-routage sous `doctrine/routage-plutot-que-compression.md` : un champ a plafond DUR
> plateforme ne porte que ce qui DECLENCHE ; la machinerie descend au corps illimite.
> Le corps ci-dessus developpe deja ces points ; ce bloc conserve le **libelle exact
> la preuve de non-perte reste mecanique.
Description d'avant re-routage (958 caracteres), verbatim :
**L'ordre ne change pas : la cascade des convs récentes reste le PREMIER geste** (elle trouve le dernier registre par la date, cf. le réordonnancement always-on). [SUPERSÉDÉ le 10/08/2026 (ordre, « La Solution d'abord, TOUJOURS ») : le premier geste est `dernier_handoff(chantier)` puis le bus, qui rendent l'état daté le plus frais et, s'il y est cité, le pointeur du registre ; `recent_chats` et `conversation_search` ne viennent qu'en tout dernier recours (`bascule-reprise`, « Ordre des sources »). Ce qui RESTE : le registre se trouve par la DATE, jamais par un compteur, et se lit comme état canonique une fois trouvé. Dans ce corps, « la cascade » sans jeton se lit désormais « Ordre des sources » entier, jamais la plateforme seule] Le registre n'est donc JAMAIS lu *avant* la cascade : il est ce qu'on **fetch et lit comme état canonique** une fois la cascade faite. Là est sa force : comme l'état courant y est net, sans couches contradictoires, n'importe quelle session repart avec la même fidélité, sans qu'une vieille section périmée la mésoriente. C'est l'inverse du handoff accrété qui pouvait ancrer sur une section morte.
- **Marqueur de fraîcheur** (parade péremption silencieuse) : toujours tenir *dernière maj = <date> ; base persistée à jour jusqu'à = <date> ; écart*. Écart non nul = à re-persister à la prochaine bascule, visible dès l'ouverture. **L'écart est aussi une GÂCHETTE de reconstitution (gravé le 18/06/26) : un écart non nul signale que le snapshot R est potentiellement DOMINÉ, donc ne pas s'y ancrer comme état final, puiser au VIVANT (cascade des convs récentes lue à fond + disque/notes courants) [SUPERSÉDÉ le 10/08/2026 pour l'ordre : le vivant se lit par La Solution d'abord (bus, `dernier_forward`, `chercher_archive`), la cascade de la plateforme en dernier recours] et différer contre R jusqu'à re-vérification. C'est le versant mécanique de la garde pré-action « source précise ET vivante » (maxime M2) : R ne fait autorité que CONFIRMÉ à jour.**
Le registre existe parce que le handoff est lossy. Deux façons précises dont il perd ont été mesurées sur le chantier brochure-paris-client : il RECOMPTE un volume depuis la mauvaise base (sous-section ci-dessous), et il RECOPIE un item de reste sans l'avoir sondé (section « Un item de RESTE peut désigner le mauvais outil », gravée le 09/09/2026, plus bas). Dans les deux cas la ligne recopiée a l'air d'un fait ; c'est ce qui la rend invisible.
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
