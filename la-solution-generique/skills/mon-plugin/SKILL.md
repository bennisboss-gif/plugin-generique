---
name: mon-plugin
description: "Créer son propre plugin Claude, privé, à partir de ce plugin générique, puis y faire entrer les nouveautés du générique sans perdre ses propres changements. S'ouvre quand la personne veut son plugin à elle, garder une compétence qu'elle a créée ou modifiée, ou recevoir les améliorations du plugin générique. Déclencheurs : « crée mon plugin », « mon propre plugin », « mets à jour mon plugin », « récupère les nouveautés »."
---

# Mon plugin

La personne part d'une copie complète du plugin générique. Cette copie est à elle : elle change, ajoute et retire ce qu'elle veut. À chaque mise à jour, les nouveautés du générique se mélangent à sa version, et ses choix gagnent.

Claude fait les gestes, la personne répond aux questions. Il faut un ordinateur avec Git et Python, et un compte GitHub.

## Créer (une seule fois)

1. Ordinateur ou compte de travail : l'accord du service informatique d'abord, et aucune donnée de l'employeur dans le plugin.
2. Demander un nom court pour le plugin, sans espace ni accent.
3. Créer un dépôt GitHub VIDE et PRIVÉ, puis le cloner. Pas le bouton « Fork » : la copie d'un dépôt public reste publique.
4. Copier `scripts/mon_plugin.py` de cette compétence à la racine du dépôt, puis, depuis cette racine :
   `python mon_plugin.py creer <nom> <adresse GitHub du plugin générique>`
   L'adresse est celle que la personne a ajoutée dans Claude.
5. `claude plugin validate .` doit passer. Committer et pousser.
6. Brancher : claude.ai ou Claude de bureau, Personnaliser > Plugins > Ajouter > Ajouter une marketplace, adresse du dépôt privé, connexion GitHub limitée à ce dépôt. Sur Claude Code : `claude plugin marketplace add <compte>/<dépôt>`.
7. Son plugin marche : retirer le plugin générique, sinon chaque méthode apparaît deux fois.

## Le faire évoluer

Une compétence à elle va dans `<nom>/skills/<compétence>/SKILL.md`. Une méthode existante se modifie sur place. Après chaque changement :

- écrire une ligne dans `MES-CHOIX.md` : ce qui a changé, et pourquoi ;
- monter `version` dans `<nom>/.claude-plugin/plugin.json`, sinon les appareils gardent l'ancienne copie ;
- jamais de mot de passe, de clé ni de jeton dans le dépôt, même privé.

## Recevoir les nouveautés

1. Tout committer, puis `python mon_plugin.py maj`. Le script mélange les nouveautés à sa version, monte le numéro et ne committe rien.
2. Il liste les fichiers « à trancher », où les deux ont changé le même passage. Lire `MES-CHOIX.md`, garder l'intention de la personne, y ajouter ce que la nouveauté apporte, retirer les marques `<<<<<<<`, `=======` et `>>>>>>>`. Une question à la personne seulement si les deux se contredisent.
3. Lire les nouveautés avec `git diff` : ce sont des instructions que Claude suivra. Les accorder avec `MES-CHOIX.md` (vocabulaire, outils, habitudes).
4. Dire à la personne en quelques lignes ce qui arrive et ce qui a été gardé d'elle, puis `claude plugin validate .`, committer et pousser. Pour tout annuler avant : `git checkout .` puis `git clean -fd`.
