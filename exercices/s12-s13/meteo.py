import requests
import time 
import json

url = "https://api.open-meteo.com/v1/forecast"

para = {

    "latitude": 6.37,
    "longitude": 2.42,
    "current": "temperature_2m,wind_speed_10m"
}

try:
    reponse = requests.get(url, params=para, timeout= 10)
    reponse.raise_for_status()

    donnees = (reponse.json())
    #print(f"Structure Complète: {donnees}")
    print(f"La vitesse du vent est de {donnees["current"]["wind_speed_10m"]} Km/h")
    print(f"La Température est de {donnees["current"]["temperature_2m"]} °C")

except requests.exceptions.RequestException as erreur:
    print("Problème lors de l'appel à l'API :", erreur)   