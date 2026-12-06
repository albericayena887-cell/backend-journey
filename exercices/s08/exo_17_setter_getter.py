class Etudiant:
    def __init__(self, nom, note):
        self.nom = nom
        self._note = note  # Attribut interne protégé

    # 1. GETTER : déclenché lors de print(etudiant.note)
    @property
    def note(self):
        return f"{self._note}/20"

    # 2. SETTER : déclenché lors de etudiant.note = ...
    @note.setter
    def note(self, nouvelle_note):
        if 0 <= nouvelle_note <= 20:
            self._note = nouvelle_note
        else:
            print("❌ Erreur : La note doit être comprise entre 0 et 20.")

etudiant = Etudiant("AYENA", 15)
print(etudiant.note)   # Appelle le getter -> 15/20

etudiant.note = 25     # Appelle le setter -> Bloque et affiche l'erreur !
etudiant.note = 18     # Appelle le setter -> Valide et enregistre
print(etudiant.note)   # 18/20
