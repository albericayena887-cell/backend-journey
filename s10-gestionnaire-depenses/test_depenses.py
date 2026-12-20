import json

import pytest

from depenses import Depense, GestionnaireDepenses, formater_montant


# 1. Création valide d'une dépense
def test_creation_depense_valide():
    d = Depense("Déjeuner", 2500, "Nourriture")
    assert d.titre == "Déjeuner"
    assert d.montant == 2500.0
    assert d.categorie == "Nourriture"


# 2. Refus d'un titre vide
def test_depense_titre_vide():
    with pytest.raises(ValueError):
        Depense("   ", 1000, "Transport")


# 3. Refus d'un montant négatif ou nul
def test_depense_montant_negatif_ou_nul():
    with pytest.raises(ValueError):
        Depense("Taxi", 0, "Transport")
    with pytest.raises(ValueError):
        Depense("Taxi", -500, "Transport")


# 4. Refus d'un montant non numérique
def test_depense_montant_invalide():
    with pytest.raises(ValueError):
        Depense("Internet", "abc", "Factures")


# 5. Conversion vers et depuis un dictionnaire
def test_conversion_dict():
    d1 = Depense("Livre Python", 15000, "Éducation")
    donnees = d1.vers_dict()
    d2 = Depense.depuis_dict(donnees)
    assert d2.titre == d1.titre
    assert d2.montant == d1.montant
    assert d2.categorie == d1.categorie


# 6. Ajout et liste des dépenses
def test_ajouter_et_lister():
    g = GestionnaireDepenses()
    d = Depense("Café", 500, "Nourriture")
    g.ajouter(d)
    assert len(g.lister()) == 1
    assert g.lister()[0] == d


# 7. Filtrage par catégorie (insensible aux majuscules/minuscules)
def test_filtrer_par_categorie():
    g = GestionnaireDepenses()
    g.ajouter(Depense("Pain", 300, "Nourriture"))
    g.ajouter(Depense("Essence", 5000, "Transport"))
    g.ajouter(Depense("Jus", 1000, "nourriture"))

    resultat = g.filtrer_par_categorie("NOURRITURE")
    assert len(resultat) == 2


# 8. Calcul du total général
def test_total_general():
    g = GestionnaireDepenses()
    g.ajouter(Depense("Pain", 300, "Nourriture"))
    g.ajouter(Depense("Essence", 5000, "Transport"))
    assert g.total() == 5300.0


# 9. Calcul du total par catégorie
def test_total_par_categorie():
    g = GestionnaireDepenses()
    g.ajouter(Depense("Pain", 300, "Nourriture"))
    g.ajouter(Depense("Essence", 5000, "Transport"))
    g.ajouter(Depense("Riz", 2000, "Nourriture"))
    assert g.total_par_categorie("Nourriture") == 2300.0


# 10. Sauvegarde et chargement JSON (et gestion du fichier inexistant)
def test_sauvegarde_et_chargement_json(tmp_path):
    fichier_test = tmp_path / "test_depenses.json"

    # Premier lancement sans fichier existant
    g1 = GestionnaireDepenses()
    g1.charger(fichier_test)
    assert g1.lister() == []

    # Sauvegarde puis rechargement dans un nouveau gestionnaire
    g1.ajouter(Depense("Cinéma", 3500, "Loisirs"))
    g1.sauvegarder(fichier_test)

    g2 = GestionnaireDepenses()
    g2.charger(fichier_test)
    assert len(g2.lister()) == 1
    assert g2.lister()[0].titre == "Cinéma"


# 11. Fichier JSON illisible : erreur claire, pas de plantage brut
def test_charger_json_corrompu(tmp_path):
    fichier = tmp_path / "abime.json"
    fichier.write_text("{oups", encoding="utf-8")

    g = GestionnaireDepenses()
    with pytest.raises(ValueError):
        g.charger(fichier)


# 12. Entrées invalides ignorées, entrées valides conservées
def test_charger_ignore_les_entrees_invalides(tmp_path):
    fichier = tmp_path / "melange.json"
    contenu = [
        {"titre": "Pain", "montant": 300, "categorie": "Nourriture"},
        {"titre": "", "montant": 100, "categorie": "X"},          # titre vide
        {"titre": "Taxi", "montant": -5, "categorie": "Transport"},  # montant négatif
        {"montant": 100, "categorie": "X"},                       # titre absent
        "pas un dictionnaire",
    ]
    fichier.write_text(json.dumps(contenu), encoding="utf-8")

    g = GestionnaireDepenses()
    ignorees = g.charger(fichier)
    assert ignorees == 4
    assert len(g.lister()) == 1
    assert g.lister()[0].titre == "Pain"


# 13. Catégorie absente ou null : "Général" par défaut
def test_categorie_par_defaut():
    assert Depense("Pain", 300, None).categorie == "Général"
    assert Depense("Pain", 300, "   ").categorie == "Général"
    assert Depense.depuis_dict({"titre": "Pain", "montant": 300}).categorie == "Général"


# 14. Montants impossibles refusés (None, infini, pas un nombre)
def test_montants_impossibles():
    for mauvais in (None, float("inf"), float("nan"), "abc"):
        with pytest.raises(ValueError):
            Depense("Pain", mauvais, "Nourriture")


# 15. Suppression par position
def test_supprimer():
    g = GestionnaireDepenses()
    g.ajouter(Depense("Pain", 300, "Nourriture"))
    g.ajouter(Depense("Essence", 5000, "Transport"))

    supprimee = g.supprimer(1)
    assert supprimee.titre == "Pain"
    assert len(g.lister()) == 1
    with pytest.raises(IndexError):
        g.supprimer(5)
    with pytest.raises(IndexError):
        g.supprimer(0)


# 16. Résumé par catégorie (regroupe sans tenir compte des majuscules)
def test_resume_par_categorie():
    g = GestionnaireDepenses()
    g.ajouter(Depense("Pain", 300, "Nourriture"))
    g.ajouter(Depense("Riz", 2000, "nourriture"))
    g.ajouter(Depense("Essence", 5000, "Transport"))
    assert g.resume_par_categorie() == {"nourriture": 2300.0, "transport": 5000.0}


# 17. Formatage des montants
def test_formater_montant():
    assert formater_montant(134567.0) == "134 567 FCFA"
    assert formater_montant(250.5) == "250.50 FCFA"