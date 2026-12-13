import time
from functools import wraps

def chronometre(fonction):
    @wraps(fonction)
    def enveloppe(*args, **kwargs):
        debut = time.time()                  # Top départ
        resultat = fonction(*args, **kwargs) # Exécution
        fin = time.time()                    # Top fin
        duree = round(fin - debut, 4)
        print(f"⏱️ {fonction.__name__} exécutée en {duree} secondes")
        return resultat
    return enveloppe

@chronometre
def traitement_lourd():
    time.sleep(1.2)  # Simule une attente réseau de 1.2s
    return "Données récupérées !"

print(traitement_lourd())
