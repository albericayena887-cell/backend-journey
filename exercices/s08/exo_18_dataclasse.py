from dataclasses import dataclass

@dataclass
class Etudiant:
    name: str
    year: int
    matc: str


@dataclass
class Livre(Etudiant):
    format_fichier: float 





Eta = Etudiant("KINGSLEY", 2026, "MAT-12")
Etb = Etudiant("SYntiche", 2014, "MATC-13")


L1 = Livre("AYENA", 2020, "LI-14", 14.5)
L2 = Livre("ROUSSEL", 2023, "LI-11", 23.8)

print(Eta) #Etudiant(name='KINGSLEY', year=2026, matc='MAT-12')
print(Etb) #Etudiant(name='SYntiche', year=2014, matc='MATC-13')
print(Eta == Etb )  # False

"""
Avec dataclass , plus besoin de preciser " STR " ou " REPR " comme dans les classes normales
En héritage , c'est encore plus simple

"""