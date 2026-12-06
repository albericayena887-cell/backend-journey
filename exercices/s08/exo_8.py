"""donnees_recues = {
    "title": "Apprendre Python",
    "pages": 400,
    "year": 2026
}

# On met à jour ou ajoute toutes les informations d'un seul coup
for cle, valeur in donnees_recues.items():
    setattr(mon_livre, cle, valeur)

print(mon_livre.year)  # Affiche : 2026
"""