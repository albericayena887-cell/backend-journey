import requests
import json

name = input("Entre ton pseudo GitHub : ").strip()

url = f"https://api.github.com/users/{name}"

entetes = {"User-Agent": "MonScriptPython"}



try:
    response = requests.get(url, headers=entetes, timeout=10)
    response.raise_for_status()


    donnes = response.json()
    print(donnes.keys())

    print(f"Le nom complet: {donnes["name"]}")
    print(f"La bio: {donnes["bio"]}")
    print(f"Son mail complet: {donnes["email"]}")
    print(f"Son pays: {donnes["location"]}")
    print(f"Le nombre d'abonnées': {donnes["followers"]}")
    print(f"Le nombre de dépôts publics: {donnes["public_repos"]}")



    fiche = {
        "pseudo": donnes["login"],
        "nom": donnes["name"],
        "bio": donnes["bio"],
        "email": donnes["email"],
        "pays": donnes["location"],
        "abonnes": donnes["followers"],
        "depots_publics": donnes["public_repos"]
    }

    # 2. Lire l'historique existant dans github_users.json (ou partir d'une liste vide)
    try:
        with open("github_users.json", "r", encoding="utf-8") as fichier:
            historique = json.load(fichier)
    except (FileNotFoundError, json.JSONDecodeError):
        historique = []

    # 3. Ajouter le nouvel utilisateur et réécrire tout le fichier proprement
    historique.append(fiche)

    with open("github_users.json", "w", encoding="utf-8") as fichier:
        json.dump(historique, fichier, indent=4, ensure_ascii=False)

    print("Profil sauvegardé avec succès dans github_users.json !")

except requests.exceptions.RequestException as erreur:
    print("Utilisateur introuvable :", erreur)
