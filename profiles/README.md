# Profils de projet

Un profil est une extension conditionnelle du template. Il ne devient actif que lorsqu’il est choisi dans `README.md` et adapté au projet.

## Profils disponibles

- `software` : application ou bibliothèque logicielle générale ;
- `android` : application Android, téléphone, tablette et Fold ;
- `linux-service` : application Linux installée ou exécutée comme service ;
- `web-pwa` : interface web installable, responsive et potentiellement hors ligne ;
- `game` : jeu, moteur, niveaux, assets et boucles de gameplay ;
- `research-simulation` : recherche, données, protocoles et simulation reproductible ;
- `dr-engineering` : usage explicite du canon DR avec Ω, Atlas, Forge A/B et DR-Dev séparés.

Le sous-dossier `technology/` n'est pas un profil de projet supplémentaire : c'est un registre déclaratif de références technologiques utilisable par les profils ci-dessus.

## Activation

1. choisir uniquement les profils nécessaires ;
2. copier leurs exigences utiles dans les sources de vérité du projet ;
3. supprimer les placeholders ou sections non applicables ;
4. enregistrer les compromis structurants par ADR ;
5. ne jamais considérer un profil comme une preuve de conformité automatique.

## Composition

Plusieurs profils peuvent être combinés, par exemple :

```text
Flux Explorer Linux = software + linux-service
Application Fold = software + android
Jeu PWA = game + web-pwa
Simulation DR = research-simulation + dr-engineering
```
