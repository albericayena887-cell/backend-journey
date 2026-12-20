import json
import math


def formater_montant(montant):
    """Renvoie un montant lisible : 134567.0 -> '134 567 FCFA'."""
    if montant == int(montant):
        texte = f"{montant:,.0f}"
    else:
        texte = f"{montant:,.2f}"
    return texte.replace(",", " ") + " FCFA"


class Depense:
    def __init__(self, titre, montant, categorie):
        if not isinstance(titre, str) or not titre.strip():
            raise ValueError("Le titre ne peut pas être vide.")

        try:
            montant_valide = float(montant)
        except (TypeError, ValueError):
            raise ValueError("Le montant doit être un nombre.") from None
        if not math.isfinite(montant_valide) or montant_valide <= 0:
            raise ValueError("Le montant doit être un nombre strictement supérieur à 0.")

        categorie = "" if categorie is None else str(categorie).strip()

        self.titre = titre.strip()
        self.montant = montant_valide
        self.categorie = categorie if categorie else "Général"

    def vers_dict(self):
        return {
            "titre": self.titre,
            "montant": self.montant,
            "categorie": self.categorie,
        }

    @classmethod
    def depuis_dict(cls, data):
        return cls(data["titre"], data["montant"], data.get("categorie"))

    def __repr__(self):
        return f"Depense('{self.titre}', {self.montant}, '{self.categorie}')"

    def __str__(self):
        return f"{self.titre} - {formater_montant(self.montant)} [{self.categorie}]"


class GestionnaireDepenses:
    def __init__(self):
        self.depenses = []

    def ajouter(self, depense):
        self.depenses.append(depense)

    def lister(self):
        return self.depenses

    def supprimer(self, position):
        """Supprime la dépense à la position donnée (la première a la position 1)."""
        if not 1 <= position <= len(self.depenses):
            raise IndexError("Cette position n'existe pas.")
        return self.depenses.pop(position - 1)

    def filtrer_par_categorie(self, categorie):
        resultat = []
        for d in self.depenses:
            if d.categorie.lower() == categorie.strip().lower():
                resultat.append(d)
        return resultat


    def total(self):
        return sum(d.montant for d in self.depenses)

    def total_par_categorie(self, categorie):
        depenses_filtrees = self.filtrer_par_categorie(categorie)
        return sum(d.montant for d in depenses_filtrees)

    def resume_par_categorie(self):
        """Renvoie un dictionnaire {catégorie en minuscules: total}."""
        resume = {}
        for d in self.depenses:
            cle = d.categorie.lower()
            resume[cle] = resume.get(cle, 0) + d.montant
        return resume

    def sauvegarder(self, fichier="depenses.json"):
        donnees = [d.vers_dict() for d in self.depenses]
        with open(fichier, "w", encoding="utf-8") as f:
            json.dump(donnees, f, indent=4, ensure_ascii=False)

    def charger(self, fichier="depenses.json"):
        """Charge le fichier JSON.

        Renvoie le nombre d'entrées ignorées parce qu'invalides.
        Lève ValueError si le fichier est illisible ou n'a pas le bon format.
        """
        try:
            with open(fichier, "r", encoding="utf-8") as f:
                donnees = json.load(f)
        except FileNotFoundError:
            self.depenses = []
            return 0
        except json.JSONDecodeError as erreur:
            raise ValueError(f"fichier JSON illisible ({erreur})") from erreur

        if not isinstance(donnees, list):
            raise ValueError("le fichier doit contenir une liste de dépenses")

        self.depenses = []
        ignorees = 0
        for item in donnees:
            try:
                self.depenses.append(Depense.depuis_dict(item))
            except (KeyError, TypeError, ValueError):
                ignorees += 1
        return ignorees