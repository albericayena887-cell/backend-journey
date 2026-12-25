import requests

url = "https://api.open-meteo.com/v1/forecast"
parametres = {
    "latitude": 6.37,
    "longitude": 2.42,
    "current_weather": "true"
}

try:
    reponse = requests.get(url, params=parametres, timeout=5)
    reponse.raise_for_status()
    donnees = reponse.json()

    # Accéder au sous-dictionnaire "current_weather"
    meteo_actuelle = donnees["current_weather"]
    temperature = meteo_actuelle["temperature"]
    vitesse_vent = meteo_actuelle["windspeed"]

    print(donnees)
    print(f"Température actuelle : {temperature} °C")
    print(f"Vitesse du vent : {vitesse_vent} km/h")

except requests.exceptions.RequestException as erreur:
    print("Impossible de récupérer la météo :", erreur)
