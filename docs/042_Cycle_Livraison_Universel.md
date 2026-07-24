# Cycle universel de livraison logicielle

## Décision

Le registre technologique décrit **avec quoi** un projet est construit. Le cycle de livraison décrit **ce qui arrive** aux sources, preuves, artefacts, releases et systèmes en service. Un pipeline automatise seulement une partie de ce cycle ; GitHub Actions, GitLab CI, Jenkins ou Unity Build Automation n'en sont que des orchestrateurs.

Le modèle est un graphe déclaratif, jamais une liste rigide d'étapes obligatoires.

## Ontologie minimale

| Objet | Définition | Ne pas confondre avec |
| --- | --- | --- |
| opération | action universelle ayant entrées, sorties et résultat | commande propre à un outil |
| pipeline | graphe d'opérations automatisées | fournisseur CI/CD |
| orchestrateur | système exécutant un pipeline | cycle de vie lui-même |
| politique | règle qui autorise, bloque ou qualifie | commande d'exécution |
| preuve | résultat vérifiable : rapport, checksum, SBOM, attestation | simple journal |
| artefact | sortie immuable et identifiée d'une production | dossier temporaire mutable |
| release | ensemble versionné d'artefacts et de métadonnées | publication ou déploiement |
| registre | destination de publication d'un artefact | environnement d'exécution |
| environnement | contexte nommé avec règles et configuration | plateforme cible |
| déploiement | matérialisation d'une release dans un environnement | téléchargement/publication |
| promotion | autorisation de faire avancer la même release | reconstruction de cette release |

## Phases et opérations canoniques

Les identifiants suivants sont stables. Un projet n'active que ce qui lui est applicable.

| Phase | Opérations |
| --- | --- |
| `verify` | `resolve-dependencies`, `format-check`, `lint`, `type-check`, `test`, `quality`, `security-scan`, `license-check` |
| `produce` | `build`, `package`, `checksum`, `generate-sbom`, `attest`, `sign` |
| `deliver` | `create-release`, `publish`, `promote`, `deploy`, `verify-deployment` |
| `operate` | `monitor`, `backup`, `restore`, `update`, `rollback`, `retire` |

Définitions qui ferment les ambiguïtés :

- `build` transforme des sources en sorties exécutables ou distribuables ;
- `package` assemble une sortie dans un format de distribution ;
- `create-release` fige une version, ses artefacts et ses preuves ;
- `publish` rend un artefact disponible dans un registre ou canal ;
- `deploy` installe ou active une release dans un environnement ;
- `promote` fait avancer **la même release immuable** après satisfaction d'une politique.

## Graphe d'opérations

Chaque opération déclare : `id`, `uses`, phase, dépendances `needs`, commande ou adaptateur, entrées, sorties, conditions, timeout, reprise et politique d'échec. `needs` forme un graphe orienté acyclique. Les branches indépendantes peuvent s'exécuter en parallèle ; une dépendance interdit l'exécution avant succès de ses prédécesseurs.

Une condition ne doit pas contenir de code arbitraire portable. Elle utilise des faits déclarés tels que l'événement, la branche, le tag, l'environnement ou le statut d'une opération.

États de résultat : `pending`, `running`, `succeeded`, `failed`, `skipped`, `cancelled`, `blocked`. Politiques d'échec : `stop`, `continue`, `retry`, `rollback`. Une reprise déclare un nombre maximal, un délai et les erreurs éligibles ; elle n'est sûre que pour une opération idempotente.

## Artefacts et preuves

Un artefact déclaré possède au minimum un identifiant, un type, un chemin ou une référence, le producteur et une politique de rétention. En livraison réelle, enregistrer aussi version, plateforme, architecture, taille, digest cryptographique, SBOM, provenance, signature et relation avec la source (`commit`, tag, dépendances verrouillées).

Un artefact promu n'est pas reconstruit entre staging et production. Le digest relie exactement ce qui a été testé, signé, publié et déployé.

## Environnements et promotion

Un environnement déclare son type (`development`, `test`, `staging`, `production` ou nom métier), ses cibles, protections, approbations, variables non sensibles, références de secrets, stratégie de déploiement et rollback.

Les règles de promotion peuvent exiger : opérations réussies, branche ou tag autorisé, approbation humaine, signature valide, seuil qualité, fenêtre temporelle ou absence d'incident. La configuration organisationnelle peut renforcer ces règles sans que le projet puisse les affaiblir.

## Secrets et frontières de responsabilité

`project.yaml` ne contient jamais une valeur secrète. Il ne contient qu'une référence opaque :

```yaml
secrets:
  registry-token:
    provider: github-actions
    reference: REGISTRY_TOKEN
    required_by: [publish-web]
```

Le projet déclare le besoin ; l'organisation définit la politique ; l'orchestrateur résout la référence au dernier moment ; la commande ne journalise pas la valeur.

## Échecs, reprise et rollback

Le rollback est une opération explicite, conditionnelle et testée. Il précise le déclencheur, la cible précédente, les données compatibles, les migrations réversibles ou compensatoires, le responsable et la preuve de succès. Si le retour arrière est impossible, la stratégie de reprise en avant doit être documentée.

Un échec de monitoring n'équivaut pas automatiquement à un échec de déploiement. Le système distingue état désiré, état observé, santé et résultat de l'opération.

## Portabilité et adaptateurs

Le manifeste universel n'utilise pas la syntaxe `${{ ... }}` de GitHub, les stages GitLab ou un Jenkinsfile. Un profil d'orchestrateur documente la traduction et ses pertes éventuelles. La portabilité signifie que l'intention et les contrats survivent au changement d'orchestrateur, pas que chaque fonctionnalité fournisseur possède un équivalent parfait.

Ordre de résolution d'une opération : remplacement explicite du projet, commande du composant, script natif vérifié, profil de framework, capacité de l'outil, puis diagnostic `unresolved`. Aucune commande n'est improvisée silencieusement.

## Périmètre de la v1.5

La v1.5 fournit le vocabulaire, le schéma, un profil GitHub Actions et un exemple éprouvant le modèle. Elle ne fournit ni moteur `./project`, ni générateur multi-fournisseurs, ni catalogue exhaustif. Ces capacités ne seront envisagées qu'après plusieurs projets réels et des écarts de traduction documentés.
