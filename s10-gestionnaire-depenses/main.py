from depenses import Depense, GestionnaireDepenses, formater_montant

FICHIER_SAUVEGARDE = "depenses.json"


def afficher_menu():
    print("\n--- GESTIONNAIRE DE DÉPENSES ---")
    print("1. Ajouter une dépense")
    print("2. Lister toutes les dépenses")
    print("3. Filtrer par catégorie")
    print("4. Afficher le total général")
    print("5. Afficher le total par catégorie")
    print("6. Résumé de toutes les catégories")
    print("7. Supprimer une dépense")
    print("8. Sauvegarder et quitter")


def afficher_liste_numerotee(depenses):
    for numero, d in enumerate(depenses, start=1):
        print(f"{numero}. {d}")


def main():
    gestionnaire = GestionnaireDepenses()

    try:
        ignorees = gestionnaire.charger(FICHIER_SAUVEGARDE)
    except ValueError as erreur:
        print(f"Impossible de charger {FICHIER_SAUVEGARDE} : {erreur}.")
        print("Corrige ou supprime ce fichier, puis relance le programme.")
        return

    if ignorees:
        print(f"Attention : {ignorees} entrée(s) invalide(s) ignorée(s) dans {FICHIER_SAUVEGARDE}.")

    while True:
        afficher_menu()
        choix = input("Ton choix (1-8) : ").strip()

        if choix == "1":
            titre = input("Titre : ")
            montant = input("Montant : ")
            categorie = input("Catégorie : ")
            try:
                gestionnaire.ajouter(Depense(titre, montant, categorie))
                print("Dépense ajoutée avec succès.")
            except (TypeError, ValueError) as erreur:
                print(f"Erreur de saisie : {erreur}")

        elif choix == "2":
            depenses = gestionnaire.lister()
            if not depenses:
                print("Aucune dépense enregistrée.")
            else:
                afficher_liste_numerotee(depenses)

        elif choix == "3":
            cat = input("Catégorie recherchée : ")
            resultats = gestionnaire.filtrer_par_categorie(cat)
            if not resultats:
                print(f"Aucune dépense trouvée pour la catégorie '{cat}'.")
            else:
                for d in resultats:
                    print(f"- {d}")

        elif choix == "4":
            print(f"Total général : {formater_montant(gestionnaire.total())}")

        elif choix == "5":
            cat = input("Catégorie : ")
            total = gestionnaire.total_par_categorie(cat)
            print(f"Total pour '{cat}' : {formater_montant(total)}")

        elif choix == "6":
            resume = gestionnaire.resume_par_categorie()
            if not resume:
                print("Aucune dépense enregistrée.")
            else:
                for categorie, total in resume.items():
                    print(f"- {categorie.capitalize()} : {formater_montant(total)}")

        elif choix == "7":
            depenses = gestionnaire.lister()
            if not depenses:
                print("Aucune dépense à supprimer.")
            else:
                afficher_liste_numerotee(depenses)
                try:
                    position = int(input("Numéro de la dépense à supprimer : "))
                    supprimee = gestionnaire.supprimer(position)
                    print(f"Supprimée : {supprimee}")
                except (ValueError, IndexError) as erreur:
                    print(f"Suppression impossible : {erreur}")

        elif choix == "8":
            gestionnaire.sauvegarder(FICHIER_SAUVEGARDE)
            print("Données sauvegardées. À bientôt !")
            break

        else:
            print("Choix inconnu. Entre un chiffre entre 1 et 8.")


if __name__ == "__main__":
    main()