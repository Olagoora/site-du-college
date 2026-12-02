# Site du collège Albert Camus

[![Repo](https://img.shields.io/badge/github-repo-blue?style=plastic&logo=github
+)](https://github.com/Olagoora/site-du-college.git)
[![Feature Requests](https://img.shields.io/github/issues/Olagoora/site-du-college/feature-request.svg)](https://github.com/Olagoora/site-du-college/issues?q=is%3Aopen+is%3Aissue+label%3Afeature-request+sort%3Areactions-%2B1-desc)
[![Bugs](https://img.shields.io/github/issues/Olagoora/site-du-college/bug.svg)](https://github.com/Olagoora/site-du-college/issues?utf8=✓&q=is%3Aissue+is%3Aopen+label%3Abug)
[![GitHub Discussions](https://img.shields.io/github/discussions/Olagoora/site-du-college)](https://github.com/Olagoora/site-du-college/discussions)

Projet de site web avec une partie Django pour le site du collège et un petit front React/Vite présent à la racine du dépôt.

## Organisation

- `app/` : projet Django. Le point d’entrée des commandes Django est `app/manage.py`.
- `app/application/` : pages, modèles, templates, styles et scripts du site principal.
- `app/form/` : formulaires et vues de gestion des contenus.
- `app/uploads/` : fichiers envoyés par les utilisateurs (médias).
- `src/`, `index.html` : application React/TypeScript démarrée par Vite. Elle est actuellement indépendante des pages rendues par Django.
- `public/` : fichiers statiques copiés tels quels dans la version Vite construite.

Les styles Django sont écrits en SCSS et leurs CSS générés sont servis depuis les dossiers `static/` des applications Django. Les scripts TypeScript sous `src/<application>/` peuvent être compilés vers les fichiers JavaScript statiques correspondants.

## Démarrer Django

Depuis la racine du dépôt, active l’environnement Python du projet s’il est installé, puis lance :

```powershell
python app\manage.py runserver
```

Django doit pouvoir accéder aux bases de données configurées dans `app/app/settings.py`. Les paramètres locaux et identifiants restent propres à chaque installation et ne doivent pas être copiés dans ce README.

## Démarrer l’application Vite

Installe les dépendances Node une première fois, puis démarre le serveur de développement :

```powershell
npm install
npm run dev
```

Pour créer la version de production :

```powershell
npm run build
```

Pour vérifier le code avec ESLint :

```powershell
npm run lint
```

Pour prévisualiser localement la version construite :

```powershell
npm run preview
```

## Fichiers de configuration Vite et TypeScript

- `package.json` décrit le projet Node, ses dépendances et les commandes `npm run ...`.
- `package-lock.json` enregistre les versions exactes des dépendances installées pour rendre les installations reproductibles.
- `vite.config.ts` configure Vite et son intégration React. `vite.config.js` est aussi présent avec une configuration équivalente.
- `index.html` est le document d’entrée de Vite ; il charge `src/main.tsx`.
- `src/main.tsx` démarre React et affiche `src/App.tsx`.
- `tsconfig.json` regroupe les configurations TypeScript spécialisées.
- `tsconfig.app.json` configure TypeScript pour le code de l’application React (`src/`).
- `tsconfig.node.json` configure TypeScript pour les fichiers exécutés par Node, notamment la configuration Vite.
- `eslint.config.js` définit les règles de qualité et de cohérence vérifiées par `npm run lint` (JavaScript, TypeScript, React Hooks et rechargement rapide React).
- `node_modules/` contient les dépendances installées par npm ; ce dossier est généré et ne se modifie généralement pas à la main.
- `dist/` contient la sortie générée par `npm run build` ; il est régénéré à chaque build.

`npm run build` combine la vérification TypeScript et la compilation Vite. Le front React à la racine et les pages Django sont pour l’instant deux points d’entrée distincts.

## Scripts PowerShell `practical`

Les scripts ne supposent pas que le projet utilise Django. Au premier lancement, ils demandent les zones du projet et les dossiers sources/sorties, puis enregistrent ces choix dans `config.json` à la racine du projet. La racine est repérée depuis l’emplacement des scripts. Les chemins de configuration sont relatifs à cette racine. `-` désactive un dossier ou une compilation facultative.

- `practical all` compile les zones SCSS et TypeScript configurées. Une compilation peut être désactivée en laissant sa sortie vide dans `config.json`.
- `practical --config --change` redemande toutes les informations et met à jour `config.json`.
- `practical configure` permet de modifier une zone, par exemple désactiver la compilation SCSS ou TypeScript, ou utiliser des fichiers CSS écrits directement.
- `practical create "application/exemple/test.html"` crée les fichiers configurés ayant le même nom, sans remplacer ceux qui existent. Les extensions `.html`, `.scss`, `.css`, `.ts` et `.tsx` sont prises en charge.
- `practical create "exemple/test"` demande la zone du projet, puis crée les types de fichiers configurés pour cette zone.
- `practical\create.ps1 "*"` demande une zone, parcourt ses fichiers sources et crée les compagnons manquants sans écraser les fichiers existants.
- `practical create "*" --html` ne prend que les templates HTML existants comme sources et crée leurs fichiers `.scss` et `.ts` manquants. Il ne génère pas de HTML depuis des fichiers SCSS ou TypeScript.
- `practical scss` et `practical ts` lancent chaque compilateur configuré séparément.
- `practical git` détecte le dépôt et accepte des chemins relatifs à sa racine.

La commande courte `practical` est disponible dans Windows PowerShell et PowerShell 7 après le chargement du profil. On peut aussi lancer le répartiteur directement avec `.\practical.ps1` depuis la racine du projet.
