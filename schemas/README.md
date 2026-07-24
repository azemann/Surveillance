# Schémas — module conditionnel

Conserver ici les schémas exécutables ou formels : JSON Schema, SQL, OpenAPI, formats de configuration, événements ou fichiers d’échange.

Chaque schéma précise version, propriétaire, producteurs, consommateurs, compatibilité et procédure de migration. Les exemples ne remplacent pas la validation.

`project.schema.json` valide le manifeste technologique et, depuis la version 2, son cycle de livraison optionnel. Le schéma accepte encore les manifestes v1 ; passer à v2 seulement lorsqu'un projet adopte les objets `artifacts`, `pipelines`, `environments` ou `secrets`.
