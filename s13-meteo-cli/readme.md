# Semaine 13 (S13) — Consommer des API publiques avec Python (`requests`)

Ce récapitulatif rassemble les notions essentielles vues lors de cette session sur la communication HTTP, l'utilisation de la bibliothèque `requests`, l'interaction avec des API publiques (Open-Meteo et REST Countries) et la sauvegarde des données en JSON.

---

## 1. Concepts Réseau & Architecture Backend
* **Serveur Web (*Web Server*)** : Distribue rapidement des fichiers statiques déjà prêts (HTML, CSS, images). *Exemples : `python -m http.server`, Nginx, Apache.*
* **Serveur d'Applications (*App Server*)** : Exécute du code dynamique (Python) pour traiter des règles métier, interroger une base de données ou générer du JSON. *Exemples : Gunicorn, Uvicorn (Django/FastAPI).*
* **API Gateway** : Point d'entrée unique placé devant plusieurs serveurs qui gère le routage des requêtes, l'authentification (tokens/clés API) et la limitation de débit (*Rate Limiting*).
* **Chaînage d'API (Orchestration)** : Lorsqu'une seule API ne fournit pas toutes les informations, le script backend interroge une première API pour obtenir une donnée clé (ex. coordonnées GPS), puis la transmet automatiquement à une seconde API (ex. météo).

---

## 2. Les bases de la bibliothèque `requests`
Installation :
```powershell
pip install requests
```

### Anatomie d'une requête complète
* **`requests.get(url, ...)`** : Récupère des données depuis un endpoint.
* **`requests.post(url, json=...)`** : Envoie des données (ex. un dictionnaire converti en JSON) vers un serveur.
* **`params={...}`** : Ajoute proprement des paramètres de recherche dans l'URL après le `?` (ex. `?q=Benin`).
* **`headers={...}`** : Transmet des métadonnées ou une clé d'authentification (ex. `{"Authorization": "Bearer ma_cle"}`).
* **`timeout=5`** : Fixe une limite en secondes pour éviter que le script ne bloque indéfiniment si le serveur ne répond pas.
* **`reponse.raise_for_status()`** : Déclenche une exception Python si le serveur renvoie un code d'erreur HTTP (`400`, `401`, `404`, `500`).
* **`reponse.json()`** : Convertit la réponse JSON reçue en dictionnaire ou liste Python.

---

## 3. Gestion des erreurs et robustesse (`try / except`)
Un script backend professionnel protège toujours ses appels réseau :

```python
import time
import requests

for tentative in range(1, 4):
    try:
        reponse = requests.get("https://httpbin.org/get", timeout=5)
        reponse.raise_for_status()
        donnees = reponse.json()
        break  # Succès : on quitte la boucle de retry

    except requests.exceptions.Timeout:
        print(f"Délai dépassé (tentative {tentative}/3)...")
        time.sleep(2)
    except requests.exceptions.JSONDecodeError:
        print("Erreur : le serveur a renvoyé du HTML ou un texte non-JSON.")
        break
    except requests.exceptions.HTTPError as err:
        print("Erreur HTTP (4xx ou 5xx) :", err)
        break
    except requests.exceptions.RequestException as err:
        print("Erreur réseau :", err)
        time.sleep(2)
```

---

## 4. Règles pratiques pour lire une API publique
1. **Ne pas confondre paramètres d'envoi et clés de réponse** : Les noms utilisés dans `params` (ex. `"q"`, `"response_fields"`) servent à poser la question ; la structure du JSON reçu (ex. `data["data"]["objects"]`) peut porter des noms totalement différents.
2. **Toujours inspecter la réponse brute** : Utiliser `json.dumps(data, indent=4)` ou enregistrer un aperçu `.json` pour repérer les crochets `[` (listes) et les accolades `{` (dictionnaires).
3. **Lire la colonne `Required` de la documentation** : Seuls les paramètres obligatoires (`Yes`) sont indispensables ; les autres sont des filtres optionnels.
4. **Protéger sa clé API** : Ne jamais publier une clé privée (`Authorization: Bearer ...`) sur GitHub.

---

## 5. Sauvegarde propre en JSON (avec historique)
Pour ajouter plusieurs résultats dans un fichier `.json` sans le corrompre (éviter le bug `}{`), il faut **lire la liste existante, ajouter le nouvel élément avec `.append()`, puis réécrire le fichier en mode `"w"`** :

```python
import json

fiche = {"pays": "Republic of Benin", "capitale": "Porto-Novo"}

# 1. Charger l'historique existant (ou créer une liste vide)
try:
    with open("pays.json", "r", encoding="utf-8") as fichier:
        historique = json.load(fichier)
except (FileNotFoundError, json.JSONDecodeError):
    historique = []

# 2. Ajouter le nouvel élément
historique.append(fiche)

# 3. Sauvegarder toute la liste proprement
with open("pays.json", "w", encoding="utf-8") as fichier:
    json.dump(historique, fichier, indent=4, ensure_ascii=False)
```

---

## 6. Projet final S13 : Chaînage REST Countries + Open-Meteo
Ce script demande un pays, récupère ses informations et les coordonnées GPS de sa capitale via **REST Countries v5**, interroge **Open-Meteo** pour la météo actuelle, puis sauvegarde le résultat combiné dans `pays.json` :

```python
import json
import requests

url_pays = "https://api.restcountries.com/countries/v5"
entetes = {"Authorization": "Bearer VOTRE_CLE_API"}

nom_pays = input("Entrez le nom du pays : ").strip()
params_pays = {
    "q": nom_pays,
    "response_fields": "names,capitals,languages,currencies"
}

try:
    rep_pays = requests.get(url_pays, headers=entetes, params=params_pays, timeout=5)
    rep_pays.raise_for_status()
    liste = rep_pays.json()["data"]["objects"]

    if not liste:
        print(f"Aucun pays trouvé pour '{nom_pays}'.")
    else:
        pays = liste[0]
        nom_officiel = pays["names"]["official"]
        capitale = pays["capitals"][0]["name"]
        lat = pays["capitals"][0]["coordinates"]["lat"]
        lng = pays["capitals"][0]["coordinates"]["lng"]

        # Appel de la seconde API avec les coordonnées GPS trouvées
        url_meteo = "https://api.open-meteo.com/v1/forecast"
        params_meteo = {
            "latitude": lat,
            "longitude": lng,
            "current": "temperature_2m,wind_speed_10m"
        }

        rep_meteo = requests.get(url_meteo, params=params_meteo, timeout=5)
        rep_meteo.raise_for_status()
        meteo = rep_meteo.json()["current"]

        fiche = {
            "pays": nom_officiel,
            "capitale": capitale,
            "coordonnees": {"lat": lat, "lng": lng},
            "langue": pays["languages"][0]["name"],
            "devise": pays["currencies"][0]["name"],
            "temperature_c": meteo["temperature_2m"],
            "vent_kmh": meteo["wind_speed_10m"]
        }

        try:
            with open("pays.json", "r", encoding="utf-8") as fichier:
                historique = json.load(fichier)
        except (FileNotFoundError, json.JSONDecodeError):
            historique = []

        historique.append(fiche)

        with open("pays.json", "w", encoding="utf-8") as fichier:
            json.dump(historique, fichier, indent=4, ensure_ascii=False)

        print(f"Sauvegardé : {nom_officiel} ({capitale}) -> {fiche['temperature_c']} °C")

except requests.exceptions.RequestException as err:
    print("Erreur lors de l'appel à l'API :", err)
```
