
# Guide d'utilisation - Bullet Journal

Ce projet est une bibliothèque Python permettant de créer et
d'organiser des tâches, des événements et des notes.

## Installation

Depuis le dossier du projet :

```bash
python -m pip install -r requirements.txt
```

## Classes principales

- `Entree` : classe abstraite contenant les informations communes.
- `Tache` : représente une tâche avec un état.
- `Evenement` : représente un événement avec une date et une heure.
- `Note` : permet d'enregistrer une information.
- `Journal` : ajoute, supprime et retrouve les entrées.
- `DailyLog` : affiche les entrées d'une journée.
- `MonthlyLog` : affiche les entrées d'un mois.

## Organisation des classes

```text
              Entree
         (classe abstraite)
                |
       +--------+--------+
       |        |        |
     Tache  Evenement   Note

                Journal
               /       \
          DailyLog    MonthlyLog
```

## Exemple d'utilisation

```python
from datetime import date
from bullet_journal.entrees import Tache
from bullet_journal.journal import Journal

journal = Journal()

tache = Tache(
    "Réviser Python",
    "Revoir la POO",
    date(2026, 11, 28)
)

journal.ajouter(tache)

nouvelle_tache = journal.migrer(
    tache.id,
    date(2026, 11, 29)
)

print(tache.etat)
print(nouvelle_tache.etat)
```

Résultat :

```text
migree
a_faire
```

Lorsqu'une tâche est migrée, l'ancienne reste dans son
journal avec l'état "migree".

Une nouvelle tâche est créée pour la nouvelle date,
avec un identifiant différent.

## Symboles

| Symbole | Signification |
|---|---|
| • | Tâche à faire |
| × | Tâche terminée |
| > | Tâche migrée |
| < | Tâche planifiée |
| ○ | Événement |
| – | Note |
| * | Priorité |
| ! | Idée |

Une tâche abandonnée est représentée par un texte barré
dans la méthode Bullet Journal.

## Exécuter la démonstration

```bash
python demo_bujo.py
```

## Tests

Pour vérifier le fonctionnement du projet :

```bash
python -m pytest -v
```

Pour vérifier PEP 8 et les docstrings :

```bash
python -m pycodestyle bullet_journal tests
python -m pydocstyle --convention=google bullet_journal
```

## Logs

Le projet utilise le module `logging`.

La fonction `configurer_logs()` permet de créer :

- `debug.log` : messages à partir du niveau DEBUG.
- `erreurs.log` : messages ERROR et CRITICAL.
