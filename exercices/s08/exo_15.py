# --- Objet composant (pièce détachée) ---
class Produit:
    def __init__(self, nom, prix):
        self.nom = nom
        self.prix = prix

# --- Objet composé (l'assemblage) ---
class Commande:
    def __init__(self, numero):
        self.numero = numero
        self.panier = []  # Contiendra des objets de type Produit

    def ajouter_produit(self, produit):
        self.panier.append(produit)

    def calculer_total(self):
        # On accède à l'attribut .prix de chaque objet Produit dans le panier
        return sum(item.prix for item in self.panier)

    def afficher_recu(self):
        print(f"--- Commande N°{self.numero} ---")
        for item in self.panier:
            print(f"- {item.nom} : {item.prix} FCFA")
        print(f"Total à payer : {self.calculer_total()} FCFA")

# --- Utilisation ---
p1 = Produit("Clavier mécanique", 25000)
p2 = Produit("Souris sans fil", 10000)

ma_commande = Commande("CMD-104")
ma_commande.ajouter_produit(p1)
ma_commande.ajouter_produit(p2)

ma_commande.afficher_recu()
