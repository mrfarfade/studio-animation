# Mon Studio d'Animation

App Windows 11 minimaliste pour animer une série de dessins scannés. Pensée pour les enfants : importer, ordonner, lire. Rien d'autre.

## Utiliser l'app

1. Ouvre l'onglet **Actions** du dépôt, choisis **Compiler et publier l'installateur Windows**, clique sur **Run workflow**.
2. Attends la fin (~10 min la première fois).
3. Dans **Releases**, télécharge le `.exe` (installateur NSIS) et installe-le.

## Compiler soi-même (optionnel)

Prérequis : Node.js (nodejs.org) et Rust (rustup.rs).

```
npm install
npm run tauri build
```

L'installateur sort dans `src-tauri/target/release/bundle/nsis/`.

## Fonctionnalités

- Import multiple de dessins scannés (clic ou glisser-déposer)
- Image fantôme (onion skin) pour aligner la frame suivante
- Lecture en boucle, 1 à 24 images/seconde
- Pellicule : réordonner, supprimer, naviguer
- Raccourcis : Espace (lecture/pause), flèches (image par image)
