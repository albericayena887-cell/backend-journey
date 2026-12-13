import os
import random
import time
from outils import Timer, cache, chrono, lire_gros_fichier, retry


# --- 1. Exemple @chrono ---
@chrono
def traitement_long() -> str:
    time.sleep(0.3)
    return "Traitement terminé"

print("=== 1. Test @chrono ===")
print(traitement_long())


# --- 2. Exemple @retry(n) ---
@retry(3)
def requete_reseau() -> str:
    if random.random() < 0.7:
        raise ConnectionError("Serveur indisponible")
    return "✅ Données reçues !"

print("\n=== 2. Test @retry(3) ===")
try:
    print(requete_reseau())
except ConnectionError:
    print("❌ Échec définitif après 3 tentatives.")


# --- 3. Exemple @cache ---
@cache
def fibonacci(n: int) -> int:
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("\n=== 3. Test @cache ===")
with Timer():
    print("Fibonacci(35) =", fibonacci(35))


# --- 4. Exemple Générateur de gros fichier ---
print("\n=== 4. Test Générateur ===")
nom_fichier = "exemple_gros_fichier.txt"
with open(nom_fichier, "w", encoding="utf-8") as f:
    f.write("Ligne 1 : Initialisation\nLigne 2 : Chargement\nLigne 3 : Succès\n")

for ligne in lire_gros_fichier(nom_fichier):
    print("->", ligne)

os.remove(nom_fichier)  # Nettoyage du fichier de test


# --- 5. Exemple Context Manager Timer ---
print("\n=== 5. Test Timer ===")
with Timer():
    somme = sum(range(3_000_000))
    print("Somme calculée :", somme)
