
"""Tests de la gestion du journal et des migrations."""

from datetime import date

import pytest

from bullet_journal.entrees import Note, Tache
from bullet_journal.exceptions import TransitionEtatInvalide
from bullet_journal.journal import DailyLog, Journal, MonthlyLog


def test_ajouter_et_retrouver_une_entree():
    """Une entrée ajoutée peut être retrouvée par son identifiant."""
    journal = Journal()
    note = Note(
        "Idée", "Ajouter une fonctionnalité",
        date_log=date(2026, 11, 15)
    )

    journal.ajouter(note)

    assert journal.retrouver(note.id) is note


def test_supprimer_une_entree():
    """Une entrée supprimée ne figure plus dans le journal."""
    journal = Journal()
    note = Note("Idée", "Ajouter une fonctionnalité")
    journal.ajouter(note)

    entree_supprimee = journal.supprimer(note.id)

    assert entree_supprimee is note

    with pytest.raises(KeyError):
        journal.retrouver(note.id)


def test_filtrer_les_entrees_par_jour_et_par_mois():
    """Le journal filtre les entrées selon leur date de journal."""
    journal = Journal()

    entree_du_jour = Note(
        "Aujourd'hui", "Travail",
        date_log=date(2026, 11, 15)
    )
    entree_du_meme_mois = Note(
        "Demain", "Travail",
        date_log=date(2026, 11, 16)
    )
    entree_d_un_autre_mois = Note(
        "Plus tard", "Travail",
        date_log=date(2026, 12, 1)
    )

    for entree in (
        entree_du_jour,
        entree_du_meme_mois,
        entree_d_un_autre_mois
    ):
        journal.ajouter(entree)

    assert journal.afficher_jour(date(2026, 11, 15)) == [
        entree_du_jour
    ]
    assert journal.afficher_mois(2026, 11) == [
        entree_du_jour,
        entree_du_meme_mois,
    ]


def test_migrer_une_entree_vers_un_autre_jour():
    """L'ancienne tâche est migrée et une nouvelle est créée."""
    journal = Journal()
    tache = Tache(
        "Réviser", "Python",
        date_log=date(2026, 11, 15)
    )
    journal.ajouter(tache)

    nouvelle = journal.migrer(tache.id, date(2026, 11, 20))

    assert journal.retrouver(tache.id) is tache
    assert tache.date_log == date(2026, 11, 15)
    assert tache.etat == "migree"
    assert nouvelle.id != tache.id
    assert nouvelle.etat == "a_faire"
    assert nouvelle.date_log == date(2026, 11, 20)
    assert journal.afficher_jour(date(2026, 11, 15)) == [tache]
    assert journal.afficher_jour(date(2026, 11, 20)) == [nouvelle]


def test_daily_log_et_monthly_log():
    """Les vues quotidienne et mensuelle exposent les bons éléments."""
    journal = Journal()
    entree = Note(
        "Idée", "Travail",
        date_log=date(2026, 11, 15)
    )
    journal.ajouter(entree)

    daily_log = DailyLog(journal, date(2026, 11, 15))
    monthly_log = MonthlyLog(journal, 2026, 11)

    assert daily_log.entrees == [entree]
    assert monthly_log.entrees == [entree]


def test_ajouter_refuse_un_objet_qui_n_est_pas_une_entree():
    """Le journal n'accepte que des objets Entree."""
    with pytest.raises(TypeError):
        Journal().ajouter("pas une entrée")


def test_ajouter_refuse_un_doublon():
    """Une même entrée ne peut pas être ajoutée deux fois."""
    journal = Journal()
    note = Note("Idée", "Travail")
    journal.ajouter(note)

    with pytest.raises(ValueError):
        journal.ajouter(note)


def test_retrouver_une_entree_absente():
    """La recherche d'une entrée absente lève une erreur explicite."""
    with pytest.raises(KeyError):
        Journal().retrouver("id-inexistant")


def test_supprimer_une_entree_absente():
    """La suppression d'une entrée absente lève une erreur explicite."""
    with pytest.raises(KeyError):
        Journal().supprimer("id-inexistant")


def test_migrer_une_entree_absente():
    """La migration d'une entrée absente lève une erreur explicite."""
    with pytest.raises(KeyError):
        Journal().migrer("id-inexistant", date(2026, 11, 20))


def test_dates_invalides_du_journal():
    """Les filtres et la migration refusent des dates invalides."""
    journal = Journal()

    with pytest.raises(TypeError):
        journal.afficher_jour("demain")

    with pytest.raises(TypeError):
        journal.migrer("id-inexistant", "demain")


def test_mois_invalide():
    """Le filtre mensuel refuse un mois en dehors de 1 à 12."""
    with pytest.raises(ValueError):
        Journal().afficher_mois(2026, 13)


def test_migration_entre_deux_mois():
    """Une tâche de novembre peut réapparaître en décembre."""
    journal = Journal()
    tache = Tache(
        "Réviser", "Python",
        date_log=date(2026, 11, 30)
    )
    journal.ajouter(tache)

    nouvelle = journal.migrer(tache.id, date(2026, 12, 1))

    assert tache in journal.afficher_mois(2026, 11)
    assert nouvelle in journal.afficher_mois(2026, 12)


def test_migration_conserve_les_signifiants():
    """La nouvelle tâche reprend les signifiants de l'ancienne."""
    journal = Journal()
    tache = Tache(
        "Réviser", "Python",
        date_log=date(2026, 11, 15)
    )
    tache.ajouter_signifiant("*")
    journal.ajouter(tache)

    nouvelle = journal.migrer(tache.id, date(2026, 11, 16))

    assert nouvelle.signifiants == ["*"]
    assert nouvelle.id != tache.id


def test_migration_refuse_une_note():
    """Une note ne peut pas être migrée comme une tâche."""
    journal = Journal()
    note = Note(
        "Idée", "Python",
        date_log=date(2026, 11, 15)
    )
    journal.ajouter(note)

    with pytest.raises(TransitionEtatInvalide):
        journal.migrer(note.id, date(2026, 11, 16))


def test_migration_refuse_une_tache_terminee():
    """Une tâche terminée ne peut pas être migrée."""
    journal = Journal()
    tache = Tache(
        "Réviser", "Python",
        date_log=date(2026, 11, 15)
    )
    tache.terminer()
    journal.ajouter(tache)

    with pytest.raises(TransitionEtatInvalide):
        journal.migrer(tache.id, date(2026, 11, 16))

    assert len(journal.afficher_jour(date(2026, 11, 16))) == 0


def test_migration_refuse_une_date_passee():
    """Une tâche ne peut pas être reportée dans le passé."""
    journal = Journal()
    tache = Tache(
        "Réviser", "Python",
        date_log=date(2026, 11, 15)
    )
    journal.ajouter(tache)

    with pytest.raises(ValueError):
        journal.migrer(tache.id, date(2026, 11, 14))

    assert tache.etat == "a_faire"


def test_migration_refuse_le_meme_jour():
    """La tâche ne peut pas être migrée vers sa journée d'origine."""
    journal = Journal()
    tache = Tache(
        "Réviser", "Python",
        date_log=date(2026, 11, 15)
    )
    journal.ajouter(tache)

    with pytest.raises(ValueError):
        journal.migrer(tache.id, date(2026, 11, 15))


def test_deux_taches_avec_le_meme_nom():
    """Deux tâches de même nom ont des identifiants différents."""
    journal = Journal()
    jour = date(2026, 12, 3)

    tache1 = Tache("Réviser Python", "Chapitre 1", jour)
    tache2 = Tache("Réviser Python", "Chapitre 2", jour)

    journal.ajouter(tache1)
    journal.ajouter(tache2)

    assert tache1.id != tache2.id
    assert len(journal.afficher_jour(jour)) == 2


def test_migrations_successives():
    """Une tâche peut être migrée plusieurs fois."""
    journal = Journal()

    tache = Tache("Faire le projet", "Python", date(2026, 12, 3))
    journal.ajouter(tache)

    deuxieme = journal.migrer(tache.id, date(2026, 12, 4))
    troisieme = journal.migrer(deuxieme.id, date(2026, 12, 5))

    assert tache.etat == "migree"
    assert deuxieme.etat == "migree"
    assert troisieme.etat == "a_faire"

    assert len(journal.afficher_jour(date(2026, 12, 3))) == 1
    assert len(journal.afficher_jour(date(2026, 12, 4))) == 1
    assert len(journal.afficher_jour(date(2026, 12, 5))) == 1


def test_suppression_apres_migration():
    """Supprimer l'ancienne tâche ne supprime pas la nouvelle."""
    journal = Journal()

    tache = Tache("Réviser", "Python", date(2026, 12, 3))
    journal.ajouter(tache)

    nouvelle = journal.migrer(tache.id, date(2026, 12, 4))
    journal.supprimer(tache.id)

    assert journal.retrouver(nouvelle.id) is nouvelle
    assert len(journal.afficher_jour(date(2026, 12, 3))) == 0


def test_impossible_de_migrer_une_tache_abandonnee():
    """Une tâche abandonnée ne peut pas être migrée."""
    journal = Journal()

    tache = Tache("Ancien projet", "Python", date(2026, 12, 3))
    journal.ajouter(tache)
    tache.abandonner()

    with pytest.raises(TransitionEtatInvalide):
        journal.migrer(tache.id, date(2026, 12, 4))

    assert len(journal.afficher_jour(date(2026, 12, 4))) == 0


def test_migration_avec_plusieurs_signifiants():
    """Une migration conserve les deux signifiants."""
    journal = Journal()

    tache = Tache("Projet urgent", "Python", date(2026, 12, 3))
    tache.ajouter_signifiant("*")
    tache.ajouter_signifiant("!")

    journal.ajouter(tache)

    nouvelle = journal.migrer(tache.id, date(2026, 12, 4))

    assert "*" in nouvelle.signifiants
    assert "!" in nouvelle.signifiants
    assert len(nouvelle.signifiants) == 2
