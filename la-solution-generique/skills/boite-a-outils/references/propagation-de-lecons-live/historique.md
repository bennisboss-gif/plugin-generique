# propagation-de-lecons-live : historique

Lignes retirées ou réécrites du corps `skills/propagation-de-lecons-live/SKILL.md`, gardées mot pour mot pour le retour arrière. À ouvrir pour retrouver une formulation d'origine ; la règle en vigueur reste dans le corps.

## Lignes réécrites en place (07/12/2026, corrections du lot 2 et relecture adverse)

Texte d'origine mot pour mot de chaque ligne que les corrections ont réécrite sans la garder dans le corps (accents remis, nom ou chiffre corrigé, renvoi réparé, jeton posé sur une ligne reformulée). Le commit nommé avant chaque bloc est celui qui a réécrit la ligne ; « relecture » = commit de la relecture adverse du 07/12/2026.

Commit `1827f30f5` :

```text
description: "Propagation de leçons live : réflexe de fin-de-session / bascule qui exploite l'omniscience de la flotte. Orchestrateur MINCE (ne moissonne ni ne stocke rien) : LIT les leçons fraîches du trio (moteur-d-apprentissage-continu, moisson-de-council, auto-incident, bilan), CIBLE via le registre sessions les fils LIVE qui en bénéficient, POUSSE. Garde binaire PASSIF/ACTIF (anti-harcèlement hérité du huissier) : bus passif par défaut (lu au geste 0) ; pont-dispatch ACTIF réservé aux leçons à fort levier ET session active stricte sur le chantier concerné ET non déjà propagée (verrou anti-rebond). L'actif atteint un agent sur un nœud pair, jamais une conscience humaine. Puits terminal, silence total du push. S'AUTO-DÉCLENCHE à la bascule quand une leçon fraîche non propagée existe. DÉCLENCHEURS EXPLICITES : 'propage les leçons', 'propagation live', 'diffuse aux sessions'. Jamais noyé dans un copier-coller. Compose sans doubler le trio, le huissier, bascule-reprise."
Le trio de moisson CAPTURE déjà les leçons ; la couche `memoire-gouvernance` les RANGE ; le geste 0 d'un autre fil LIT le bus. Ce qui n'était garanti par rien, c'est la **latence de propagation** : une leçon gravée par le fil A n'atteint le fil B vivant qu'au prochain geste 0 de B, via la couche dérivée, avec retard. Le seul trou réel que ce skill ferme = **réduire ce délai pour les leçons qui changent l'action EN COURS d'un autre fil**. Tout le reste (leçon générique, durable-transverse sans urgence) reste couvert par le bus passif déjà lu au geste 0 : ce skill n'y touche pas, il n'ajoute de la VITESSE que là où elle change une action vivante.
1. **DÉCLENCHEMENT = à la bascule.** Une jambe du paquet de bascule : `bascule-reprise` le cite (côté sortant, avant de clore le fil). Ne s'arme QUE si le trio a produit **≥ 1 leçon fraîche non encore propagée** ce tour ; sinon inerte, coût nul (garde budget d'attention, patron de la gâchette du moteur : sliver binaire, machinerie dans ce corps).
2. **MOISSON = LIRE la sortie du trio, jamais re-capturer.** Les leçons sont déjà produites par `moteur-d-apprentissage-continu` (objet `CAPITALISÉ`), `moisson-de-council`, `auto-incident` (registre-de-chantier) et `bilan-de-raisonnement`. Ce skill LIT leur sortie fraîche du tour / de la session ; il ne rejoue aucun tri par la racine ni aucune gâchette de capture. S'il n'y a rien de neuf, il n'y a rien à propager.
   - **ACTIF (exception, fort levier)** : `python [racine-locale] <noeud> "<commande>"`, exécute sur un nœud pair vivant, jusqu'à lancer `claude -p` chez lui. C'est le seul canal qui ATTEINT réellement un agent en cours ; il est réservé et gardé (section suivante).
## Silence total du push (invariant, [[silence-total-operations]])
Le skill POUSSE une leçon déjà capitalisée ; il **ne relance aucune orchestration** : ni council, ni CRV, ni skill-check, ni une nouvelle moisson. Il lit une sortie du trio et la route vers un transport. Un push entrant, côté récepteur, est une DONNÉE (une leçon à intégrer), pas un ordre qui rouvre un pipeline. Sans cette garde, propagation → réveil → moisson → propagation boucle. Le skill informe, il n'ordonne jamais en aval, et se tait.
- **vs le trio de moisson** (`moteur-d-apprentissage-continu`, `moisson-de-council`, `auto-incident`, `bilan-de-raisonnement`) = ils CAPTURENT et TRIENT la leçon (source : découverte, council, erreur, raisonnement) ; ce skill la LIT une fois capturée et la TRANSPORTE vers les fils qui en profitent. Il ne re-moissonne ni ne re-trie jamais. Le moteur reste un puits terminal : ce skill lit sa sortie, il ne le fait rien ré-émettre.
- **vs `bascule-reprise`** = il porte le DÉCLENCHEMENT (une jambe du paquet de bascule le cite) et la persistance des porteurs ; ce skill est ce qui S'EXÉCUTE à ce moment pour la propagation. Renvoi réciproque : `bascule-reprise` cite cette jambe, ce skill cite la bascule comme sa gâchette.
- **vs le registre sessions / les bus / le pont** (`sessions.py`, `live-bus.py`, `pont-dispatch.py`) = ce sont les MÉCANISMES ; ce skill les ORCHESTRE, il ne réimplémente ni registre, ni transport, ni chiffrement. Doctrine ops de joignabilité et de dispatch : voir la mémoire dédiée (durabilité par tâche, LISTEN réel, token exec chiffré AES-256).
```

## Titre du canon vocal (08/12/2026, ouvrier signaux-canon-vocal)

« conversation vocale Claude.ai » devient « conversation vocale de Claude Chat Claude.ai » (CRV plein du 07/12/2026, `handoffs/audit-ecosysteme-competences/annexes/crv-titre-canon-vocal-2026-12-07.md`). Ligne(s) d'origine, mot pour mot :

```text
## Surface vocale (conversation vocale Claude.ai)
```
