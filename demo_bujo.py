
"""Petit exemple d'utilisation de la bibliothèque Bullet Journal."""

from datetime import date, timedelta

from bullet_journal.entrees import Evenement, Note, Tache
from bullet_journal.journal import Journal


def main() -> None:
    """Crée un journal, puis reporte une tâche au lendemain."""
    aujourd_hui = date.today()
    demain = aujourd_hui + timedelta(days=1)

    journal = Journal()

    tache = Tache("Réviser Python", "Revoir la POO", aujourd_hui)
    tache.ajouter_signifiant("*")
    journal.ajouter(tache)

    journal.ajouter(Note("Idée", "Revoir les tests", aujourd_hui))
    journal.ajouter(Evenement("Réunion", "Projet Python", aujourd_hui))

    journal.migrer(tache.id, demain)

    for jour in (aujourd_hui, demain):
        print(f"\nJournal du {jour.strftime('%d/%m/%Y')}")

        for entree in journal.afficher_jour(jour):
            print(f"{entree.symbole()} {entree.nom}")


if __name__ == "__main__":
    main()
