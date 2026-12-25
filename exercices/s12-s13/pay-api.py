import requests
import json

url = "https://api.restcountries.com/countries/v5"
entetes = {"Authorization": "Bearer rc_live_ec3a07d892c04771baa201f4a503f8d5"}

name = input("Entrez le nom de votre pays : ").lower().strip()

parametres = {
    "q": name,
    "response_fields": "names,capitals,languages,region,currencies"
}

try:
    response = requests.get(url, headers=entetes, params=parametres, timeout=5)
    response.raise_for_status()

    data = response.json()
    liste_pays = data["data"]["objects"]

    if not liste_pays:
        print(f"Aucun pays trouvé pour '{name}'.")
    else:
        pays = liste_pays[0]
        print(f"Le pays : {pays['names']['official']}")
        print(f"La capitale : {pays['capitals'][0]['name']}")
        print(f"La langue parlée : {pays['languages'][0]['name']}")
        print(f"La devise utilisée : {pays['currencies'][0]['name']} ({pays['currencies'][0]['symbol']})")

        fiche = {
            "pays": pays['names']['official'],
            "capitale": pays['capitals'][0]['name'],
            "langue": pays['languages'][0]['name'],
            "devise": pays['currencies'][0]['name']
        }

        with open("pays.json", "w", encoding="utf-8") as file:
            json.dump(fiche, file, indent=4, ensure_ascii=False)
            
        print("Sauvegarde réussie dans pays.json !")

except requests.exceptions.RequestException as erreur:
    print("Problème lors de l'appel à l'API :", erreur)
