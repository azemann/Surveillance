# Guide d’utilisation du template

## 1. Créer le projet

Copier ce dépôt, le renommer, puis rechercher toutes les variables :

```bash
rg '\{\{[A-Z0-9_]+\}\}'
```

Une variable doit être remplacée, déclarée non applicable ou conservée comme question ouverte. Ne pas laisser un texte inventé uniquement pour remplir une case.

Choisir ensuite les profils dans `profiles/README.md`. Supprimer les profils non utilisés et les documents conditionnels sans pertinence ; leur présence implique qu’ils doivent être personnalisés.

## 2. Ordre de cadrage

### Socle obligatoire

1. vision ;
2. glossaire ;
3. principes ;
4. périmètre ;
5. sources et niveau de preuve ;
6. exigences fonctionnelles et qualités mesurables ;
7. risques ;
8. premier cas d’usage ;
9. modèle métier et données minimaux ;
10. intention d’expérience et parcours principal ;
11. charte graphique et tokens ;
12. `PROJECT_STATE.md` et première tranche verticale.
13. `project.yaml` avec les composants et commandes réellement présents pour tout projet logiciel.

### À compléter lorsque pertinent

- choix techniques : avant l’implémentation ;
- sécurité et données : dès qu’une donnée réelle ou une action sensible existe ;
- système de design : dès que deux écrans ou plusieurs états d’un composant existent ;
- flux et boucles : système réactif, automatisé, agentique, temps réel, simulé ou ludique ;
- échelles et frontières : plusieurs niveaux d’observation ou de responsabilité ;
- rôles et permissions : plusieurs catégories d’acteurs ;
- métriques : pilotage par données ou décision automatisée ;
- modèle de menace : réseau, comptes, privilèges ou données sensibles ;
- exploitation : avant toute distribution ou mise en production ;
- cycle de vie : dès qu’un projet s’installe, se met à jour, fonctionne en arrière-plan ou conserve des données ;
- runbooks et reprise : service ou données dont la perte a un impact réel ;
- assets : images, sons, animations, polices ou génération IA ;
- ADR : à chaque décision structurante ou difficile à inverser.

## 3. Adapter sans alourdir

- supprimer une section réellement non applicable ;
- conserver les numéros de documents pour une navigation stable ;
- préférer un document court et vrai à un document long et spéculatif ;
- ne pas dupliquer la même règle dans plusieurs sources de vérité ;
- relier les détails d’implémentation au code plutôt que de recopier le code dans les documents.
- supprimer un profil non utilisé au lieu de remplir ses cases artificiellement.

## 4. Types de projets

### Logiciel

Conserver l’ensemble de la structure, les tests, les règles d’agents et l’exploitation.

Pour une interface, partir des tokens de `design/tokens.css`, puis remplacer uniquement les tokens de marque. Ne pas copier des valeurs visuelles à la main dans chaque composant.

### Recherche ou simulation

Renforcer hypothèses, protocoles, données, reproductibilité, incertitudes et conditions de réfutation.

### Produit ou service

Renforcer utilisateurs, proposition de valeur, parcours, métriques, risques et modèle opérationnel.

### Projet non logiciel

Interpréter `src/` comme les productions principales et `tests/` comme les protocoles de vérification ou de recette.

## 5. Passage à l’exécution

Le projet peut commencer sa première tranche lorsque :

- le problème et le résultat attendu sont compréhensibles ;
- le vocabulaire du parcours est défini ;
- le périmètre est borné ;
- les invariants essentiels sont connus ;
- le cas d’usage possède des critères d’acceptation ;
- les questions bloquantes sont tranchées ou explicitement assumées ;
- le parcours principal fonctionne sur les formats d’écran cibles ;
- les états d’attente, d’erreur et d’absence de données sont définis ;
- `./scripts/check-project.sh` réussit.

`PROJECT_STATE.md` doit alors décrire la tranche en cours, même si aucune capacité ne fonctionne encore.

## 6. Entretien

À chaque jalon :

1. comparer le résultat à la vision ;
2. mettre à jour les questions ouvertes ;
3. vérifier les termes nouveaux ;
4. archiver les décisions structurantes ;
5. retirer les documents ou règles devenus faux ;
6. vérifier que l’interface réelle correspond toujours aux tokens et composants documentés.
7. mettre à jour l’état réel et tirer une rétrospective au jalon.

## 8. Fichiers modèles

Les variables sont autorisées dans les modèles réutilisables, notamment `ADR-0000-modele.md`. Dans un projet instancié, toutes les autres variables doivent être remplacées ou transformées en questions ouvertes identifiées.

## 9. Mémoire opératoire

- `README.md` : identité durable ;
- `PROJECT_STATE.md` : présent réel et reprise ;
- `050_Roadmap.md` : futur envisagé ;
- `CHANGELOG.md` : changements publiés ;
- `RETROSPECTIVE.md` : apprentissage sur la manière de construire.

Ne pas dupliquer la même information dans ces cinq fichiers.

## 10. Retour vers le template

Une amélioration observée dans un projet ne remonte au template que si elle est générique, répétée ou protège un invariant commun. Une particularité métier reste dans son projet ou son profil.

## Décrire la livraison

Pour un projet logiciel livré, passer `project.yaml` à `schema_version: 2` puis déclarer seulement les artefacts, pipelines, environnements et références de secrets effectivement utilisés. Commencer par le résultat attendu et les preuves exigées, puis relier les opérations par `needs`. Vérifier le graphe avec `python scripts/validate-manifest.py`.

Le workflow fournisseur traduit le manifeste ; il ne remplace pas sa sémantique. Conserver les protections administrées hors dépôt dans la documentation d'exploitation.

## 11. Décrire la technologie sans la confondre avec la méthode

Pour un projet logiciel, `project.yaml` déclare la pile réelle et `docs/040_Choix_Techniques.md` en justifie les choix. Les profils de `profiles/technology/` servent de références extensibles : ils ne sont pas tous copiés ni complétés.

La détection automatique, lorsqu'un outil externe la réalise, produit des indices à confirmer. Elle ne remplace jamais une décision humaine et ne doit pas conclure « TypeScript » à partir du seul `package.json`. Le template demeure utilisable sans moteur d'exécution.

## 7. Niveaux de personnalisation visuelle

- **Fondations communes :** lisibilité, espacement, cibles tactiles, focus, mouvement réduit, états et responsive. Elles ne sont pas supprimées.
- **Signature de gamme :** surfaces sombres professionnelles, profondeur douce, panneaux superposés et accents contrôlés. Elle constitue le défaut du template.
- **Identité du projet :** couleurs de marque, tonalité, illustration, densité et caractère. Elle doit être décidée pour chaque produit.

Un projet clair, éditorial, ludique ou destiné aux enfants peut remplacer la signature sombre, mais conserve les fondations communes.
