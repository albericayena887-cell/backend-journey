import time

class Chronometrer:
    def __init__(self, fonction):
        # 1. À la création (@Chronometrer), on mémorise la fonction
        self.fonction = fonction

    def __call__(self, *args, **kwargs):
        # 2. Quand on appelle la fonction, Python exécute __call__
        debut = time.time()
        resultat = self.fonction(*args, **kwargs)
        fin = time.time()
        
        print(f"⏱️ '{self.fonction.__name__}' a mis {fin - debut:.4f} secondes.")
        return resultat

# --- Utilisation ---
@Chronometrer
def attendre():
    time.sleep(1)

attendre()
