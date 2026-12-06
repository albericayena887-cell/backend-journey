class Etudiant:
    def __init__(self, name, id, year):
        self.name = name
        self.id = id
        self.year = year

    def __eq__(self, value):
        if isinstance(value, Etudiant):
            return self.id == value.id and self.name == value.name
        elif isinstance(value, (int, float)):
            return self.year == value 
        else:
            return "Erreur de comparaison"

        
    # Pour l'UTILISATEUR (lisible, joli)
    def __str__(self):
        return f"{self.name} ({self.id}) - Année : {self.year}"

    # Pour le DÉVELOPPEUR (technique, précis, recréable)
    def __repr__(self):
        return f"Etudiant('{self.name}', '{self.id}', {self.year})"    

    def __add__(self, other):
        if isinstance(other, Etudiant):
            return self.year + other.year
        elif isinstance(other, (int, float)):
            return self.year + other
        else:
            return "Erreur de syntaxe"
         




Et1 = Etudiant("AYENA", "MDK-45", 2006)
Et2 = Etudiant("Roussel", "JKL-45", 2022)
Et3 = Etudiant("SENA", "rty-45", 2004)


print(Et1)
print(Et2)
print(Et3)

print(repr(Et1))
print(repr(Et2))
print(repr(Et3))

print([Et1, Et2, Et3])

print(Et1 == Et2)
print(Et2 == 2022)


print(Et1 + Et2)
print(Et1 + Et3)
print(Et1 + 5)
