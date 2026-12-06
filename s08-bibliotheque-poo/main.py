from dataclasses import dataclass
from datetime import date


class Livre:
    def __init__(self, titre, auteur):
        self.titre = titre
        self.auteur = auteur
        self.disponible = True

    def __repr__(self):
        if self.disponible:
            return f"Le livre {self.titre} de l'auteur {self.auteur} est disponible"
        else:
            return f"Le livre {self.titre} de l'auteur {self.auteur} est indisponible"


class Membre:
    def __init__(self, nom):
        self.nom = nom
        self.livres_empruntes = []

    def __repr__(self):
        return f"Membre({self.nom}, {len(self.livres_empruntes)} livre(s) emprunté(s))"


class LivreNumerique(Livre):
    def __init__(self, titre, auteur, format, taille_mo):
        super().__init__(titre, auteur)
        self.format = format
        self.taille_mo = taille_mo

    def __repr__(self):
        etat = "disponible" if self.disponible else "indisponible"
        return (f"Le livre numérique {self.titre} de l'auteur {self.auteur} "
                f"en format {self.format} pèse {self.taille_mo} Mo et est {etat}")


@dataclass
class Emprunt:
    membre: str
    livre: str
    action: str
    date: str


class Bibliotheque:
    def __init__(self):
        self.livres = []
        self.membres = []
        self.historique = []

    def ajouter_livre(self, livre):
        self.livres.append(livre)

    def ajouter_membre(self, membre):
        self.membres.append(membre)

    def emprunter(self, membre, livre):
        if livre.disponible:
            livre.disponible = False
            membre.livres_empruntes.append(livre)
            self.historique.append(Emprunt(membre.nom, livre.titre, "emprunt", str(date.today())))
            return True
        else:
            print(f"'{livre.titre}' n'est pas disponible.")
            return False

    def rendre(self, membre, livre):
        if livre in membre.livres_empruntes:
            membre.livres_empruntes.remove(livre)
            livre.disponible = True
            self.historique.append(Emprunt(membre.nom, livre.titre, "retour", str(date.today())))
            return True
        else:
            print(f"{membre.nom} n'a pas emprunté '{livre.titre}'.")
            return False

    def afficher_historique(self):
        if not self.historique:
            print("Historique vide.")
            return
        for e in self.historique:
            print(f"{e.date} | {e.membre} | {e.action} | {e.livre}")


def main():
    biblio = Bibliotheque()

    l1 = Livre("La marmite de Koka Mbala", "Guillaume Oyônô-Mbia")
    l2 = LivreNumerique("Une vie de boy", "Ferdinand Oyono", "pdf", 13.4)
    biblio.ajouter_livre(l1)
    biblio.ajouter_livre(l2)

    roussel = Membre("Roussel")
    awa = Membre("Awa")
    biblio.ajouter_membre(roussel)
    biblio.ajouter_membre(awa)

    print("--- Livres ---")
    for livre in biblio.livres:
        print(livre)

    print("\n--- Emprunts ---")
    biblio.emprunter(roussel, l1)   # réussit
    biblio.emprunter(awa, l1)       # échoue : déjà emprunté
    biblio.emprunter(awa, l2)       # réussit
    print(roussel)
    print(awa)

    print("\n--- Retours ---")
    biblio.rendre(roussel, l1)      # réussit
    biblio.rendre(roussel, l1)      # échoue : déjà rendu
    print(roussel)
    print(l1)

    print("\n--- Historique ---")
    biblio.afficher_historique()


if __name__ == "__main__":
    main()