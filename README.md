# Plugin generique, version 2026.1226.2

LSPG : reponses nettes sur toute tache courante (exactes, completes, rien de non demande) et une boite a outils de 68 methodes de travail de La Solution, ouvertes a la demande ; modeles MCP du compte. Un seul plugin pour toutes les surfaces, sans donnees personnelles.

## Ajouter la marketplace

- claude.ai ou Claude de bureau : Personnaliser > Plugins > Ajouter une marketplace, puis coller l'adresse
  de ce depot. Une organisation peut avoir a autoriser le depot avant.
- Claude Code : `claude plugin marketplace add <adresse de ce depot>` puis
  `claude plugin install la-solution-generique@la-solution-generique`

## Faire le sien

La competence `mon-plugin` cree un plugin prive a partir de celui-ci, puis y fait entrer les nouveautes d'ici sans perdre
les changements de la personne. Il suffit de demander a Claude : « cree mon plugin ».

## Modeles MCP

`la-solution-generique/modeles-mcp/modeles-mcp.json` porte des modeles INACTIFS : chaque `<A_REMPLIR ...>`
se remplace par une valeur de la machine cible. Aucune valeur secrete n'y figure.
