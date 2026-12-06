# --- Classe Mère 1 ---
class ServiceMobileMoney:
    def __init__(self, numero_tel):
        self.numero_tel = numero_tel

    def transfert_mobile(self, montant):
        print(f"📱 Transfert de {montant} FCFA envoyé vers le {self.numero_tel}")

# --- Classe Mère 2 ---
class ServiceCarteBancaire:
    def __init__(self, numero_carte):
        self.numero_carte = numero_carte

    def paiement_en_ligne(self, montant):
        print(f"💳 Paiement de {montant} FCFA débité sur la carte {self.numero_carte}")

# --- Classe Enfant (Héritage Multiple) ---
class CompteHybride(ServiceMobileMoney, ServiceCarteBancaire):
    def __init__(self, titulaire, numero_tel, numero_carte):
        self.titulaire = titulaire
        # On initialise explicitement chaque classe mère
        ServiceMobileMoney.__init__(self, numero_tel)
        ServiceCarteBancaire.__init__(self, numero_carte)

# --- Utilisation ---
mon_compte = CompteHybride("AYENA Roussel", "+229 01 97 00 00 00", "4532-XXXX-8899")

# L'objet a accès aux méthodes des DEUX classes mères !
mon_compte.transfert_mobile(5000)     # Vient de ServiceMobileMoney
mon_compte.paiement_en_ligne(15000)   # Vient de ServiceCarteBancaire
