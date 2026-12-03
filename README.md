# Bullet Journal Bibliothèque Python

## Présentation du projet

Ce projet est réalisé dans le cadre de notre formation en école d'ingénieur à CY Tech.

L'objectif est de développer une bibliothèque Python permettant de gérer un **Bullet Journal**, un outil d'organisation personnelle qui permet de suivre ses tâches, ses événements et ses notes.

Contrairement à une simple To-Do List, le Bullet Journal permet également de gérer l'évolution des tâches : les terminer, les reporter à une autre date, les planifier ou les abandonner.

La bibliothèque a pour objectif d'être réutilisable dans différentes applications Python.

## Fonctionnalités du projet

Le projet est organisé en trois niveaux de développement.

**Niveau 1 : Fonctionnalités de base**

- Ajouter, terminer et supprimer des tâches.
- Afficher les tâches en cours.
- Gérer les différents états d'une tâche.
- Gérer les tâches, événements et notes.

**Niveau 2 : Organisation du Bullet Journal**

- Organiser les entrées dans des journaux quotidiens et mensuels.
- Reporter les tâches non terminées vers une autre date.
- Gérer les signifiants de priorité et d'idée.
- Afficher les symboles du Bullet Journal.

**Niveau 3 : Fonctionnalités supplémentaires**

- Planifier des tâches dans un Future Log.
- Gérer des collections personnalisées et un index.
- Sauvegarder et recharger les données au format JSON.
- Exporter les journaux au format Markdown.
- Rechercher des entrées selon différents critères.

Les niveaux 1 et 2 constituent notre objectif principal. Le niveau 3 pourra être développé en fonction de l'avancement du projet.

## Technologies et outils

- **Python** : développement de la bibliothèque.
- **Git et GitHub** : gestion des versions du projet.
- **pytest** : réalisation des tests unitaires.
- **logging** : journalisation des actions et des erreurs.
- **GitHub Actions** : automatisation des vérifications du code.
- **Sphinx** : génération possible de la documentation.

Le développement est réalisé avec Visual Studio Code.

## Prérequis

Pour installer et utiliser le projet, il faut disposer de :

- Python 3.10 ou une version plus récente compatible.
- Git.
- Un gestionnaire d'environnement Python (`venv` ou Anaconda).
- Un terminal pour exécuter les commandes.

## Installation

**1. Cloner le dépôt GitHub**

```bash
git clone https://github.com/rania212/bullet-journal-python.git
cd bullet-journal-python
```

**2. Créer un environnement virtuel**

```bash
python -m venv .venv
```

**3. Installer les dépendances**

Sous Windows :

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Sous Linux ou macOS :

```bash
.venv/bin/python -m pip install -r requirements.txt
```

## Démonstration

Un programme de démonstration permet de visualiser le fonctionnement de la bibliothèque à travers un exemple concret.

Il présente la création d'un journal, l'ajout de tâches, d'événements et de notes, ainsi que la migration d'une tâche vers une autre journée.

Pour lancer la démonstration depuis le dossier du projet :

```bash
python demo_bujo.py
```

Un guide plus détaillé est disponible dans le fichier [Guide d'utilisation](docs/guide_utilisation.md).

## Tests

Le projet utilise **pytest** pour vérifier le bon fonctionnement des différentes fonctionnalités.

Pour exécuter les tests :

```bash
python -m pytest -v
```

Pour mesurer la couverture des tests :

```bash
python -m pytest --cov=bullet_journal --cov-report=term-missing
```

Le projet utilise également des outils de vérification des bonnes pratiques Python.

Vérification PEP 8 :

```bash
python -m pycodestyle bullet_journal tests
```

Vérification des docstrings :

```bash
python -m pydocstyle --convention=google bullet_journal
```

Ces vérifications sont également intégrées au pipeline GitHub Actions.

## Fichiers de logs

La bibliothèque utilise le module logging pour
enregistrer les actions et les erreurs.

Des fichiers d'exemple sont disponibles dans
le dossier `exemples_logs` :

## Organisation du projet

Le code est organisé en plusieurs modules afin de séparer les responsabilités : gestion des entrées, organisation du journal, affichage, exceptions et tests.

Le projet utilise la programmation orientée objet, notamment les classes, l'héritage, les classes abstraites et l'encapsulation.

L'architecture détaillée et des exemples d'utilisation sont présentés dans le guide d'utilisation.



## Documentation Sphinx

La documentation des classes et des méthodes est générée
automatiquement avec Sphinx.

Pour la générer :

```bash
python -m sphinx -b html docs docs/_build/html
```

La documentation est ensuite consultable dans
`docs/_build/html/index.html`.



## Équipe du projet

- **BOUSFIHA Rania**
- **HALIL Kenza**
- **NALOUFI Hidaya**
