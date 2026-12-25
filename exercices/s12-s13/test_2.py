import json
import csv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# 1. Configuration
options = Options()
options.add_argument("--incognito")
service = Service(r"C:\chromedriver-win64\chromedriver.exe")

# 2. Ouverture du site d'entraînement
browser = webdriver.Chrome(service=service, options=options)
browser.get("https://books.toscrape.com/")

# 3. Extraction des titres et liens des livres (balise <h3> puis lien <a>)
livres = browser.find_elements(By.XPATH, "//article[@class='product_pod']/h3/a")

catalogue = {}
for livre in livres:
    titre = livre.get_attribute("title")
    lien = livre.get_attribute("href")
    catalogue[titre] = lien

print(catalogue)

# 4. Fermeture
browser.quit()

# Enregistre le dictionnaire dans un fichier "catalogue.json"
with open("catalogue.json", "w", encoding="utf-8") as fichier:
    json.dump(catalogue, fichier, indent=4, ensure_ascii=False)

print("Sauvegardé dans catalogue.json !")


# Enregistre le dictionnaire dans un fichier "catalogue.csv"
with open("catalogue.csv", "w", newline="", encoding="utf-8") as fichier:
    ecriveur = csv.writer(fichier, delimiter=";")
    ecriveur.writerow(["Titre", "Lien"])  # En-têtes des colonnes

    for titre, lien in catalogue.items():
        ecriveur.writerow([titre, lien])

print("Sauvegardé dans catalogue.csv !")
