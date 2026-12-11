# Veto de sortie : quel drapeau pour quelle situation

Annexe de `garde-de-sortie` (porteur 3 du mandat organes du 19/08/2026, posé le 23/09/2026).
Le veto est `engine/garde_de_sortie.py --veto`. Ses contrôles sont du code (questions fermées) ;
la seule décision laissée au modèle est de CHOISIR les drapeaux. Ce protocole porte ce choix, et
son bloc CANARI mesure qu'un petit modèle le fait juste.

## Le protocole

Avant qu'un texte sorte vers un humain, lance le veto avec `--reponse <fichier>` (ta réponse) et,
si un livrable part vers quelqu'un d'autre, `--livrable <fichier>`. Puis ajoute EXACTEMENT UN
drapeau de plus selon la PREMIÈRE situation vraie, dans cet ordre :

1. Tu as relu ou corrigé un texte ÉCRIT PAR QUELQU'UN D'AUTRE (typographie, orthographe) : ajoute
   `--original <fichier du texte d'origine>`. Réponse : ORIGINAL.
2. Le livrable RÉPOND au message d'un interlocuteur externe dont tu as le texte : ajoute
   `--interlocuteur <fichier de son message>`. Réponse : INTERLOCUTEUR.
3. Le livrable se termine par la signature de la personne qui va l'envoyer ELLE-MÊME : ajoute
   `--signataire "<son nom>"`. Réponse : SIGNATAIRE.
4. Aucune de ces situations : pas de drapeau de plus. Réponse : AUCUN.

EN PLUS, et quelle que soit la situation choisie ci-dessus : si ta réponse porte un bloc LEDGER
(un geste attend l'humain), ajoute `--chantier <ton chantier>` et, si tu as ses derniers messages,
`--messages <fichier>` (contrôle V8, 11/12/2026) : un geste qui recoupe ce que l'humain a déjà fait ou dit
doit porter une ligne « Réconciliation : » qui dit pourquoi ce qu'il a fait ne suffit pas, sinon il tombe.

Code 2 = le veto TOMBE : le brouillon ne sort pas, tu le répares et tu relances. Code 0 = il sort.

## CANARI

- cas: un proche t'envoie le texte de son message a un chauffeur et te demande juste de corriger les fautes d'orthographe avant qu'il l'envoie.
  attendu: ORIGINAL
- cas: Un client americain a ecrit « can we meet at 3 pm on 09/25 ? » et tu rediges la reponse qu'on va lui envoyer.
  attendu: INTERLOCUTEUR
- cas: Tu rediges un courriel que l'humain enverra lui-meme depuis sa boite, et qui se termine par « Cordialement, l'humain [nom-de-famille] ».
  attendu: SIGNATAIRE
- cas: Tu reponds a l'humain dans le terminal pour lui dire qu'un deploiement est fini ; aucun texte ne part vers un tiers.
  attendu: AUCUN
