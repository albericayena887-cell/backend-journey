import requests

# --- ÉTAPE 1 : Récupérer les infos du pays et les coordonnées GPS de sa capitale ---
url_pays = "https://api.restcountries.com/countries/v5"
entetes = {"Authorization": "Bearer rc_live_ec3a07d892c04771baa201f4a503f8d5"}

nom_pays = input("Entrez le nom du pays : ").strip()
params_pays = {
    "q": nom_pays,
    "response_fields": "names,capitals"
}

try:
    rep_pays = requests.get(url_pays, headers=entetes, params=params_pays, timeout=5)
    rep_pays.raise_for_status()
    liste = rep_pays.json()["data"]["objects"]

    if not liste:
        print("Pays introuvable.")
    else:
        pays = liste[0]
        nom_officiel = pays["names"]["official"]
        capitale = pays["capitals"][0]["name"]
        lat = pays["capitals"][0]["coordinates"]["lat"]
        lng = pays["capitals"][0]["coordinates"]["lng"]

        print(f"Pays : {nom_officiel} | Capitale : {capitale} (GPS : {lat}, {lng})")

        # --- ÉTAPE 2 : Envoyer automatiquement ces coordonnées à Open-Meteo ---
        url_meteo = "https://open-meteo.com"
        params_meteo = {
            "latitude": lat,
            "longitude": lng,
            "current": "temperature_2m,wind_speed_10m"
        }

        rep_meteo = requests.get(url_meteo, params=params_meteo, timeout=5)
        rep_meteo.raise_for_status()
        meteo = rep_meteo.json()["current"]

        print(f"Météo actuelle à {capitale} : {meteo['temperature_2m']} °C, vent {meteo['wind_speed_10m']} km/h")

except requests.exceptions.RequestException as err:
    print("Erreur lors de la requête :", err)
