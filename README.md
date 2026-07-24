# {{PROJECT_NAME}}

> {{ONE_SENTENCE_PURPOSE}}

La version du template source est déclarée uniquement dans `VERSION`.

## État du projet

- **Phase :** cadrage
- **Statut :** brouillon
- **Responsable :** {{OWNER}}
- **Dernière mise à jour :** {{YYYY-MM-DD}}

## Problème traité

{{PROBLEM_SUMMARY}}

## Résultat recherché

{{EXPECTED_OUTCOME}}

## Profils actifs

- {{ACTIVE_PROFILE_OR_NONE}}

## Démarrage

1. Remplacer toutes les variables `{{...}}`.
2. Choisir les profils nécessaires et supprimer ceux qui ne s’appliquent pas.
3. Compléter les documents `000` à `008` avant les choix techniques.
4. Définir les exigences mesurables dans `docs/005_Exigences.md`.
5. Décrire au moins un cas d’usage et le modèle métier.
6. Initialiser `PROJECT_STATE.md` avec la réalité présente.
7. Consigner les décisions structurantes dans `docs/090_Decisions/`.
8. Exécuter `./scripts/check-project.sh`.
9. Ne commencer le code que lorsque la première tranche verticale est définie.

## Sources de vérité

- vision : `docs/000_Vision.md` ;
- vocabulaire : `docs/001_Glossaire.md` ;
- principes : `docs/002_Principes.md` ;
- périmètre : `docs/003_Perimetre.md` ;
- sources et preuves : `docs/004_Sources_Et_Preuve.md` ;
- exigences : `docs/005_Exigences.md` ;
- risques : `docs/008_Registre_Risques.md` ;
- modèle métier : `docs/020_Modele_Metier.md` ;
- expérience utilisateur : `docs/025_Experience_Utilisateur.md` ;
- architecture : `docs/030_Architecture.md` ;
- charte graphique : `docs/035_Charte_Graphique.md` ;
- système de design : `docs/036_Systeme_Design.md` ;
- données et schémas : `docs/045_Donnees_Et_Schemas.md` ;
- contrats et erreurs : `docs/075_Contrats_Et_Erreurs.md` ;
- exploitation : `docs/080_Exploitation.md` ;
- cycle de vie : `docs/081_Cycle_De_Vie.md` ;
- cycle universel de livraison : `docs/042_Cycle_Livraison_Universel.md` ;
- registre d’audit : `docs/095_Registre_Audit.md` ;
- décisions : `docs/090_Decisions/`.
- état opérationnel présent : `PROJECT_STATE.md` ;
- apprentissage de méthode : `RETROSPECTIVE.md`.

## Structure

- `docs/` : cadrage, spécifications et décisions ;
- `design/` : tokens visuels et ressources de référence ;
- `assets/` : registre et pipeline des ressources visuelles ou sonores ;
- `profiles/` : extensions conditionnelles par type de projet ;
- `profiles/technology/` : descriptions déclaratives et extensibles des technologies ;
- `profiles/delivery/` : orchestrateurs, formats d'artefacts et cibles de livraison ;
- `project.yaml` : pile technologique explicite du projet, par composant ;
- `schemas/`, `migrations/`, `fixtures/` : contrats et données reproductibles ;
- `examples/`, `benchmarks/` : exemples et mesures conditionnels ;
- `src/` : code ou contenu principal ;
- `tests/` : validations automatisées ou protocoles de recette ;
- `scripts/` : tâches reproductibles ;
- `.github/` : modèles de contribution si GitHub est utilisé.

## Validation du projet

```bash
./scripts/check-project.sh
```

Le contrôle échoue si des variables de template subsistent hors des fichiers servant explicitement de modèles.

Dans le dépôt modèle, utiliser `TEMPLATE_MODE=1`. Dans un projet créé depuis ce modèle, retirer ce mode du workflow et supprimer les modules/profils non applicables avant le premier contrôle normal.

Le registre technologique décrit la réalité du projet ; il n'est ni un moteur d'exécution ni une encyclopédie à remplir. Conserver uniquement les composants et capacités effectivement utilisés, puis consulter `docs/041_Registre_Technologique.md`.

Le cycle de livraison décrit ce qui arrive aux sources et aux artefacts. Un pipeline n'en automatise qu'un sous-graphe ; consulter `docs/042_Cycle_Livraison_Universel.md`.
